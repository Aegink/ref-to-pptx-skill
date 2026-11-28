"""Validate the reports and keep page observations tied to current renders."""
import re

from project_state import read, save, sha


DENSITY_EVIDENCE_KEY = 'density_intent_digest'
DENSITY_STATUSES = ('passed', 'failed', 'pending')
POSTER_EVIDENCE_KEY = 'poster_intent_digest'
POSTER_CHECKS = ('composition', 'detail', 'roles')


def check_page_order(rows, expected, label):
    actual = [row.get('page') for row in rows]
    if actual != expected or any(type(page) is not int for page in actual):
        raise ValueError(f'{label} page order mismatch. Expected {expected}, found {actual}.')


def screenshot_hash(path, page, label):
    actual = sha(path)
    if actual != page.get('screenshot_sha256'):
        raise ValueError(f'{label} page {page["page"]} screenshot changed since rendering')
    return actual


def page_evidence(root, build, stage):
    sources = build['pages']
    if not sources:
        raise ValueError('The build has no pages')
    expected = list(range(1, len(sources) + 1))
    check_page_order(sources, expected, 'Build')
    rows = {}
    if stage == 'html':
        report = read(root / 'preview-report.json')
        if report.get('status') != 'passed' or report.get('build_digest') != build['build_digest']:
            raise ValueError('HTML geometry/font check is failed or stale')
        check_page_order(report['pages'], expected, 'HTML report')
        for source, page in zip(sources, report['pages']):
            number = source['page']
            if page['visual_digest'] != source['visual_digest']:
                raise ValueError(f'HTML page {number} has a stale source fingerprint')
            rows[str(number)] = {
                'visual_digest': page['visual_digest'],
                'measurement_digest': page['measurement_digest'],
                'screenshot_sha256': screenshot_hash(root / f'screenshots/{number:02}.png', page, 'HTML'),
                'environment': report['environment'],
            }
        return rows

    exported = read(root / 'export-manifest.json')
    report = read(root / 'ppt-render-report.json')
    if exported.get('build_digest') != build['build_digest']:
        raise ValueError('PPT export is stale relative to the build')
    pptx_hash = sha(exported['pptx'])
    if exported.get('pptx_sha256') != pptx_hash or report.get('pptx_sha256') != pptx_hash:
        raise ValueError('PPT render/export is stale relative to the actual PPTX')
    if report.get('status') != 'passed':
        raise ValueError('PPT render failed')
    check_page_order(exported['pages'], expected, 'PPT export')
    check_page_order(report['pages'], expected, 'PPT render report')
    for source, exported_page, page in zip(sources, exported['pages'], report['pages']):
        number = source['page']
        if page['visual_fingerprint'] != exported_page['visual_fingerprint']:
            raise ValueError(f'PPT page {number} render does not match the exported slide')
        rows[str(number)] = {
            'visual_fingerprint': page['visual_fingerprint'],
            'screenshot_sha256': screenshot_hash(root / f'ppt-render/{number:02}.png', page, 'PPT'),
            'renderer': report['renderer'],
            'source_visual_digest': source['visual_digest'],
        }
    return rows


_PAGE_PREFIX = re.compile(
    r'^\s*(?:第\s*\d+\s*页\s*[:：.、–-]?\s*|(?:page|p)\s*\d+(?:\s*[:：.、–-]\s*|\s+|$))',
    re.IGNORECASE,
)


def note_key(note):
    if not isinstance(note, str):
        return ''
    return ' '.join(_PAGE_PREFIX.sub('', note, count=1).casefold().split())


def valid_density_note(note, allowed=DENSITY_STATUSES):
    return (isinstance(note, dict) and note.get('status') in allowed
            and len(note_key(note.get('observation'))) >= 12)


def valid_poster_notes(notes, allowed=DENSITY_STATUSES):
    return (isinstance(notes, dict) and set(notes) == set(POSTER_CHECKS)
            and all(valid_density_note(notes[key], allowed) for key in POSTER_CHECKS)
            and len({note_key(notes[key]['observation']) for key in POSTER_CHECKS}) == len(POSTER_CHECKS))


def current_observations(rows, saved):
    return {
        page: entry['observation']
        for page, entry in saved.items()
        if isinstance(entry, dict) and page in rows and entry.get('evidence') == rows[page]
        and len(note_key(entry.get('observation'))) >= 12
        and (DENSITY_EVIDENCE_KEY not in rows[page] or valid_density_note(entry.get('density'), ('passed',)))
        and (POSTER_EVIDENCE_KEY not in rows[page] or valid_poster_notes(entry.get('poster'), ('passed',)))
    }


def reused_notes(rows, observations):
    hashes_by_note = {}
    for page, note in observations.items():
        hashes_by_note.setdefault(note_key(note), set()).add(rows[page]['screenshot_sha256'])
    return {page for page, note in observations.items() if len(hashes_by_note[note_key(note)]) > 1}


def pending_pages(root, stage, rows):
    path = root / 'visual-review.json'
    saved = read(path).get(stage, {}) if path.exists() else {}
    current = current_observations(rows, saved)
    reused = reused_notes(rows, current)
    accepted_posters = {page: saved[page]['poster'] for page in current if POSTER_EVIDENCE_KEY in rows[page]}
    for aspect in POSTER_CHECKS:
        reused.update(reused_notes(rows, {
            page: notes[aspect]['observation'] for page, notes in accepted_posters.items()
        }))
    return [int(page) for page in rows if page not in current or page in reused]


def save_observations(root, stage, rows, observations):
    """Validate the entire batch before writing any observations."""
    if not isinstance(observations, dict) or not observations:
        raise ValueError('Provide an object mapping page numbers to visual observations')
    entries = {}
    for page, value in observations.items():
        if page not in rows:
            raise ValueError(f'Unknown page {page}')
        entry = value.copy() if isinstance(value, dict) else {'observation': value}
        note = entry.get('observation')
        if len(note_key(note)) < 12:
            raise ValueError(f'Page {page} needs a concrete visual observation')
        normalized = {'observation': note}
        if DENSITY_EVIDENCE_KEY in rows[page] or 'density' in entry:
            density = entry.get('density')
            if not valid_density_note(density):
                raise ValueError(f'Page {page} needs a density status and an observation from the current render')
            normalized['density'] = {
                'status': density['status'], 'observation': density['observation'],
            }
        if POSTER_EVIDENCE_KEY in rows[page] or 'poster' in entry:
            poster = entry.get('poster')
            if not valid_poster_notes(poster):
                raise ValueError(f'Page {page} needs separate poster observations for composition, detail and roles')
            normalized['poster'] = {
                key: {field: poster[key][field] for field in ('status', 'observation')}
                for key in POSTER_CHECKS
            }
        entries[page] = normalized

    path = root / 'visual-review.json'
    review = read(path) if path.exists() else {}
    saved = review.setdefault(stage, {})
    current = current_observations(rows, saved)
    current.update({page: entry['observation'] for page, entry in entries.items()})
    reused = reused_notes(rows, current).intersection(observations)
    if reused:
        numbers = ', '.join(sorted(reused, key=int))
        raise ValueError(f'Pages {numbers} reuse an observation across different renders. '
                         'Record an observation specific to each inspected page.')

    for page, entry in entries.items():
        saved[page] = {'evidence': rows[page], **entry}
    save(path, review)
    from review_findings import add
    for page, entry in entries.items():
        for aspect, observation in entry.get('poster', {}).items():
            if observation['status'] == 'failed':
                add(root, int(page), stage, f'Poster {aspect} — {observation["observation"]}', 'agent',
                    rows[page]['screenshot_sha256'])


def check_current_export(path, manifest, actual):
    expected = [(page['part'], page['visual_fingerprint']) for page in manifest['pages']]
    observed = [(page['part'], page['visual_fingerprint']) for page in actual['pages']]
    if observed != expected or sha(path) != manifest['pptx_sha256']:
        raise ValueError('Actual PPTX changed since the recorded export')
