"""Bind the agent's actual visual review to exact source, screenshots and exported PPTX."""
import argparse
import json
from pathlib import Path

from pilot_delivery import register as register_pilot, require as require_pilots
from native_data_review import native_requirements
from production_policy import (DENSITY_PROTOCOL, POSTER_REVIEW_PROTOCOL, check_review_scope,
                               density_required, poster_review_applies)
from project_state import digest, read, save, sha, verify_manifest
from review_evidence import (DENSITY_EVIDENCE_KEY, DENSITY_STATUSES, POSTER_EVIDENCE_KEY, check_current_export,
                             page_evidence, pending_pages, save_observations)
from review_findings import require as require_findings
from verify_pptx import verify, verify_authored_content


def project_plan(root):
    plan_path = root / 'project/plan.json'
    return read(plan_path) if plan_path.exists() else {}


def evidence(root, stage):
    build = verify_manifest(root)
    rows = page_evidence(root, build, stage)
    plan = project_plan(root)
    production = plan.get('brief', {}).get('production') or {}
    slides = plan.get('slides', [])
    check_density = density_required(plan)
    check_posters = build.get('poster_review_protocol') == POSTER_REVIEW_PROTOCOL
    if (check_density or check_posters) and [slide['id'] for slide in slides] != [page['id'] for page in build['pages']]:
        raise ValueError('Page review requires the current plan to match the slide order')
    for number, slide in enumerate(slides, 1):
        design = slide.get('design', {})
        if stage == 'html' and production:
            rows[str(number)]['design_intent_digest'] = digest({'production': production, 'design': design})
        if check_density:
            rows[str(number)][DENSITY_EVIDENCE_KEY] = digest({
                'protocol': DENSITY_PROTOCOL, 'page_id': slide['id'], 'density': design['density'],
            })
        if check_posters and poster_review_applies(plan, slide):
            page_trials = {
                key: plan.get('font_trials', {}).get(key)
                for key in slide.get('font_review', {})
            }
            rows[str(number)][POSTER_EVIDENCE_KEY] = digest({
                'protocol': POSTER_REVIEW_PROTOCOL, 'page': slide,
                'font_trials': page_trials,
            })
    return rows


def pending(root, stage):
    return pending_pages(root, stage, evidence(root, stage))


def require(root, stage):
    rows = evidence(root, stage)
    todo = pending_pages(root, stage, rows)
    if todo:
        density = (' Pages with a density plan also need a passing density observation.'
                   if any(DENSITY_EVIDENCE_KEY in rows[str(page)] for page in todo) else '')
        poster = (' Poster pages need passing composition, detail and roles observations via --file.'
                  if any(POSTER_EVIDENCE_KEY in rows[str(page)] for page in todo) else '')
        raise ValueError(f'Inspect and record {stage} pages {todo}. Each needs a current, page-specific observation.{density}{poster}')
    if stage == 'html':
        from style_review import require as require_style
        require_style(root)
    require_findings(root, stage)


def record_observations(root, stage, observations):
    save_observations(root, stage, evidence(root, stage), observations)


def record(root, stage, pages, note, *, density=None):
    check_review_scope(project_plan(root), pages)
    entry = note if density is None else {'observation': note, 'density': density}
    record_observations(root, stage, {str(page): entry for page in pages})


def verified_export(root):
    require(root, 'html')
    require(root, 'ppt')
    build = verify_manifest(root)
    exported = read(root / 'export-manifest.json')
    pptx = Path(exported['pptx'])
    native = native_requirements(root, build, explicit='native_data' in exported)
    check = verify(pptx, len(build['pages']), build['canvas'], native_requirements=native)
    if check['status'] != 'passed':
        raise ValueError('PPT package failed')
    check_current_export(pptx, exported, check)
    if check.get('native_data') != exported.get('native_data'):
        raise ValueError('The current PPTX native chart/table readback does not match the recorded export')
    verify_authored_content(root, build, check, pptx=pptx)
    return build, exported


def finalize(root):
    build, exported = verified_export(root)
    report_path = root / 'delivery-report.json'
    try:
        pilots = require_pilots(root, build, verified_export)
    except ValueError as error:
        if report_path.is_file() and read(report_path).get('pilot_reviews'):
            save(report_path, {'status': 'rejected', 'build_digest': build['build_digest'], 'pilot_error': str(error)})
        raise
    result = {
        'status': 'passed',
        'build_digest': build['build_digest'],
        'pptx': exported['pptx'],
        'pptx_sha256': exported['pptx_sha256'],
        'pages': len(build['pages']),
        'checks': [
            'HTML geometry, overlap, fonts', 'HTML visual review',
            'official PPT Master conversion', 'PPTX package integrity',
            'PPT text and notes readback', 'PPT rendered visual review',
        ],
        'review_digest': sha(root / 'visual-review.json'),
    }
    from delivery_scope import check as check_scope
    result['delivery_scope'] = check_scope(root, build)
    if density_required(project_plan(root)):
        result['checks'].append('Per-page density reviewed against HTML and PPT renders')
    if build.get('poster_review_protocol') == POSTER_REVIEW_PROTOCOL:
        result['checks'].append('Poster composition, close detail and type roles reviewed in HTML and PPT renders')
    if exported.get('native_data'):
        result['checks'].append('Editable PowerPoint chart and table data readback')
        result['native_data'] = exported['native_data']
    if read(root / 'project/style-profile.json').get('style_targets'):
        result['checks'].append('Reference-style target assessment')
        result['style_review_digest'] = sha(root / 'style-review.json')
    if pilots:
        result['checks'].append('Current reference-fidelity pilot for each applicable page family')
        result['pilot_reviews'] = pilots
    findings = root / 'review-findings.json'
    if findings.exists():
        result['findings_digest'] = sha(findings)
    save(report_path, result)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['pending', 'record', 'finalize', 'finalize-preview', 'register-pilot', 'check-pilots'])
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--stage', choices=['html', 'ppt'], default='html')
    p.add_argument('--pages')
    p.add_argument('--observation')
    p.add_argument('--density-observation', help='Concrete density observation from the current page render')
    p.add_argument('--density-status', choices=DENSITY_STATUSES, help='Defaults to passed with a density observation')
    p.add_argument('--file', type=Path, help='JSON object with a separate visual observation for each inspected page')
    p.add_argument('--pilot-out', type=Path, help='Verified single-slide pilot project')
    p.add_argument('--rubric', type=Path, help='Schema-2 pilot scoring rubric')
    p.add_argument('--review', type=Path, help='Schema-2 pilot review of the rendered PPT')
    a = p.parse_args()
    root = a.out.resolve()
    if a.action == 'pending':
        result = {'stage': a.stage, 'needs_visual_review': pending(root, a.stage)}
    elif a.action == 'record':
        if a.file:
            if a.pages or a.observation or a.density_observation is not None or a.density_status:
                p.error('Use either --file or --pages and --observation with optional density arguments')
            record_observations(root, a.stage, read(a.file))
        elif a.pages and a.observation:
            if a.density_status and a.density_observation is None:
                p.error('--density-status needs --density-observation')
            density = (None if a.density_observation is None else
                       {'status': a.density_status or 'passed', 'observation': a.density_observation})
            record(root, a.stage, [int(x) for x in a.pages.split(',')], a.observation, density=density)
        else:
            p.error('record needs --file or --pages and --observation after actual inspection')
        result = {'needs_visual_review': pending(root, a.stage)}
    elif a.action == 'finalize-preview':
        require(root, 'html')
        build = verify_manifest(root)
        result = {
            'status': 'preview_verified', 'build_digest': build['build_digest'],
            'pages': len(build['pages']), 'html_sha256': sha(root / 'preview.html'), 'ppt_verified': False,
        }
        save(root / 'preview-delivery-report.json', result)
    elif a.action == 'register-pilot':
        if not (a.pilot_out and a.rubric and a.review):
            p.error('register-pilot needs --pilot-out, --rubric and --review')
        result = register_pilot(root, verify_manifest(root), a.pilot_out.resolve(), a.rubric.resolve(),
                                a.review.resolve(), verified_export)
    elif a.action == 'check-pilots':
        result = {'status': 'passed', **require_pilots(root, verify_manifest(root), verified_export)}
    else:
        result = finalize(root)
    print(json.dumps(result, ensure_ascii=False))
