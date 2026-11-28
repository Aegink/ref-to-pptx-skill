"""Require a current content and page-plan review before a new presentation is rendered."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path


def fingerprint(plan):
    cleaned = {key: value for key, value in plan.items() if key != 'content_intake'}
    cleaned['brief'] = {key: value for key, value in plan['brief'].items() if key != 'pilot_review'}
    cleaned['assets'] = [
        {key: value for key, value in asset.items() if key != 'sha256'}
        for asset in plan.get('assets', [])
    ]
    encoded = json.dumps(cleaned, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()


def need_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{field} must identify a concrete, reviewed decision')


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def independent_review(review, stage, author, base=None):
    """Check declared separation and traceable evidence, not agent identity or actual viewing."""
    need_text(author, 'content_intake.author')
    identity = lambda value: ' '.join(value.split()).casefold()
    if identity(review['reviewer']) == identity(author):
        raise ValueError(f'{stage} reviewer must differ from the declared author')
    minimum = review.get('minimum')
    if type(minimum) not in (int, float) or not math.isfinite(minimum) or not 0 < minimum <= 100:
        raise ValueError(f'{stage} needs an explicit positive minimum at most 100')

    items = review.get('items')
    if not isinstance(items, list) or not items:
        raise ValueError(f'{stage} needs scored items with weights and observed evidence')
    seen = set()
    scores, weights = [], []
    for number, item in enumerate(items, 1):
        field = f'{stage}.items[{number}]'
        if not isinstance(item, dict):
            raise ValueError(f'{field} must be an object')
        need_text(item.get('id'), field + '.id')
        ident = item['id'].strip()
        if ident in seen:
            raise ValueError(f'{stage} repeats item id: {ident}')
        seen.add(ident)
        score, weight = item.get('score'), item.get('weight')
        if type(score) not in (int, float) or not math.isfinite(score) or not 0 <= score <= 5:
            raise ValueError(f'{field}.score must be a finite number from 0 to 5')
        if type(weight) not in (int, float) or not math.isfinite(weight) or weight <= 0:
            raise ValueError(f'{field}.weight must be a finite positive number')
        need_text(item.get('evidence'), field + '.evidence')
        critical = item.get('critical', False)
        if type(critical) is not bool:
            raise ValueError(f'{field}.critical must be true or false')
        if critical and score < 4:
            raise ValueError(f'{stage} critical item {ident} needs a score of at least 4')
        scores.append(score)
        weights.append(weight)

    # Normalize first to avoid overflow for otherwise valid large weights.
    scale = max(weights)
    normalized = [weight / scale for weight in weights]
    calculated = 20 * math.fsum(score * weight for score, weight in zip(scores, normalized)) / math.fsum(normalized)
    if not math.isclose(review['score'], calculated, rel_tol=0, abs_tol=0.005000001):
        raise ValueError(f'{stage} score must match its weighted items: {calculated:.2f}/100 (round to two decimals)')

    expected = review.get('receipt_sha256')
    if not isinstance(expected, str) or not re.fullmatch(r'[0-9a-f]{64}', expected):
        raise ValueError(f'{stage} needs a lowercase receipt_sha256 for its review file')
    if base is not None:
        # Relative paths use the plan directory; an explicit absolute work-record path is also valid.
        path = Path(review['receipt'])
        if not path.is_absolute():
            path = Path(base) / path
        try:
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
        except OSError as error:
            raise ValueError(f'{stage} receipt is not a readable review file: {path}') from error
        if actual != expected:
            raise ValueError(f'{stage} receipt changed since review: {path}')


def accepted_review(review, stage, *, protocol=None, author=None, base=None):
    if not isinstance(review, dict):
        raise ValueError(f"Independent {stage} review is required")
    need_text(review.get("reviewer"), stage + ".reviewer")
    total = review.get("score")
    minimum = review.get("minimum", 85)
    if type(total) not in (int, float) or type(minimum) not in (int, float) or not 0 <= minimum <= total <= 100 or review.get("issues") != []:
        raise ValueError(f"{stage} review did not clear its threshold or has unresolved issues")
    need_text(review.get("receipt"), stage + ".receipt")
    if protocol == 'independent-v1':
        independent_review(review, stage, author, base)


RESEARCH_SELECTION_PROTOCOL = 'research-selection-v1'


def require_research_selection(slide, sections, used_sections):
    label = f"{slide['id']} research selection"
    selection = slide.get('research_selection')
    if not isinstance(selection, dict):
        raise ValueError(f'{label} must record what was selected and what was kept in reserve')
    need_text(selection.get('screen_treatment'), f'{label}.screen_treatment')
    seen = set()
    for group, allowed in (('selected', used_sections), ('reserve', sections)):
        entries = selection.get(group)
        if not isinstance(entries, list) or (group == 'selected' and not entries):
            raise ValueError(f'{label}.{group} needs a list of evidence items')
        if group == 'reserve' and not entries:
            need_text(selection.get('scope_limit'), f'{label}.scope_limit')
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get('section'), str) or entry['section'] not in allowed:
                raise ValueError(f'{label}.{group} must locate an available article section')
            detail = entry.get('detail')
            need_text(detail, f'{label}.{group}.detail')
            key = ' '.join(detail.casefold().split())
            if key in seen:
                raise ValueError(f'{label} repeats an evidence item')
            seen.add(key)
            if group == 'reserve':
                need_text(entry.get('reason'), f'{label}.reserve.reason')


def require(plan, base=None, *, for_new_build=False):
    receipt = plan.get('content_intake')
    if not isinstance(receipt, dict) or receipt.get('schema') != 1:
        raise ValueError('Complete the source and page-plan review before authoring (see content-intake.md)')
    if receipt.get('draft_sha256') != fingerprint(plan):
        raise ValueError('Content and page-plan review is stale; recheck the changed draft')
    protocol = receipt.get('review_protocol')
    if protocol not in (None, 'independent-v1'):
        raise ValueError('Unknown content review protocol: ' + str(protocol))
    review_options = {'protocol': protocol, 'author': receipt.get('author'), 'base': base}
    accepted_review(receipt.get('plan_review'), 'page-plan', **review_options)
    basis = receipt.get('basis', {})
    kind = basis.get('kind')
    if kind not in ('research', 'supplied', 'creative'):
        raise ValueError('Record the actual content basis for the presentation')
    if plan['brief']['input_mode'] == 'broad_brief' and kind == 'creative':
        if any(s.get('page_style', {}).get('family') in receipt.get('information_families', [])
               for s in plan['slides']):
            raise ValueError('A substantive information page needs researched or supplied material')
    sections = basis.get('sections', {})
    if not isinstance(sections, dict):
        raise ValueError('Content basis sections need heading and source locators')
    if kind == 'research':
        accepted_review(receipt.get('research_review'), 'research', **review_options)
        need_text(basis.get('file'), 'basis.file')
        if not sections or not re.fullmatch(r'[0-9a-f]{64}', str(basis.get('sha256', ''))):
            raise ValueError('Bind the saved research article and name its usable sections')
        if base is not None:
            article = (base / basis['file']).resolve()
            saved = article.read_bytes()
            if hashlib.sha256(saved).hexdigest() != basis['sha256']:
                raise ValueError('The research article has changed since the content review')
            headings = set(re.findall(r'^#{1,6} +(.+?)\s*$', saved.decode('utf-8-sig'), re.M))
            for key, title in sections.items():
                if title not in headings:
                    raise ValueError(f'Research section {key} does not locate an actual article heading')
    if plan.get("reference_selection"):
        study = receipt.get("reference_study", {})
        accepted_review(study.get("review"), "reference-study", **review_options)
        need_text(study.get("file"), "reference_study.file")
        if base is not None and hashlib.sha256((base / study["file"]).read_bytes()).hexdigest() != study.get("sha256"):
            raise ValueError("The reference study changed since the plan review")
    pages = receipt.get('pages')
    if not isinstance(pages, dict) or set(pages) != {s['id'] for s in plan['slides']}:
        raise ValueError('Content review needs a separate decision for each planned page')
    density_protocol = (plan['brief'].get('production') or {}).get('density_protocol')
    selection_protocol = plan['brief'].get('research_selection_protocol')
    if selection_protocol not in (None, RESEARCH_SELECTION_PROTOCOL):
        raise ValueError(f'Unknown research selection protocol: {selection_protocol}')
    seen_checks = {}
    for slide in plan['slides']:
        ident = slide['id']
        row = pages[ident]
        if row.get('issues') != []:
            raise ValueError(f'Close the content or design findings on {ident} before authoring')
        for key in ('audience_test', 'layout_trace', 'observed_result'):
            need_text(row.get(key), f'{ident}.{key}')
        normalized = ' '.join(row['observed_result'].split())
        if normalized in seen_checks:
            raise ValueError(f'{ident} repeats the review for {seen_checks[normalized]}')
        seen_checks[normalized] = ident
        roles = row.get('roles')
        if not isinstance(roles, dict) or not roles or any(not isinstance(v, list) or not v for v in roles.values()):
            raise ValueError(f'{ident} needs named roles for its actual planned text')
        indices = [i for items in roles.values() for i in items]
        if any(type(i) is not int for i in indices) or sorted(indices) != list(range(1, len(slide['content'])+1)):
            raise ValueError(f'{ident} copy roles must cover the exact planned text entries')
        if slide['visuals']:
            need_text(row.get('image_job'), f'{ident}.image_job')
        used_sections = row.get('sections', [])
        if not isinstance(used_sections, list) or any(x not in sections for x in used_sections):
            raise ValueError(f'{ident} needs usable source sections')
        density = (slide.get('design') or {}).get('density') or {}
        information_page = density_protocol == 'page-density-v1' and density.get('mode') == 'information'
        if kind == 'research' and (slide['sources'] or information_page):
            if not used_sections:
                message = 'needs an article section for its information content' if information_page else 'has factual claims without a trace into the article'
                raise ValueError(f'{ident} {message}')
            if for_new_build and selection_protocol is None:
                raise ValueError('Record the research selection before initializing a new deck (see content-intake.md)')
            if selection_protocol == RESEARCH_SELECTION_PROTOCOL:
                require_research_selection(slide, sections, used_sections)
    return {'status': 'content-and-plan-current', 'pages': len(pages)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('fingerprint','check'))
    parser.add_argument('--plan', required=True, type=Path)
    arguments = parser.parse_args()
    active = load(arguments.plan)
    if arguments.action == 'fingerprint':
        print(fingerprint(active))
    else:
        print(json.dumps(require(active, arguments.plan.parent), ensure_ascii=False))
