"""Audit saved decisions without importing or modifying the working release gate."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'data'


def audit(data=ROOT):
    prior = json.loads((data / 'history.json').read_text())
    original = json.loads((data / 'build-8421.json').read_text())
    required = json.loads((data / 'policy.json').read_text())['required']
    if not required or len(set(required)) != len(required):
        raise ValueError('Ambiguous required profile')
    if len(original['results']) != len({r['id'] for r in original['results']}):
        raise ValueError('Ambiguous source report')
    prior.append(dict(build=original['build'], run=original['run'], completed=original['completed'],
                      lab=original['lab'], statuses={r['id']:r['status'] for r in original['results']},
                      decision='READY', note=next(r['note'] for r in original['results'] if r['id']=='PM-010')))
    seen = set()
    for row in prior:
        if row['run'] in seen or row['decision'] not in ('READY','BLOCKED'):
            raise ValueError('Check the run history')
        seen.add(row['run'])
        gaps = [{'id': k, 'status': row['statuses'].get(k, 'MISSING')} for k in required
                if row['statuses'].get(k) != 'PASS']
        expected = 'BLOCKED' if gaps else 'READY'
        yield dict(row, gaps=gaps, expected=expected,
                   flagged=row['decision']=='READY' and expected=='BLOCKED')


if __name__ == '__main__':
    records = list(audit())
    suspects = [r for r in records if r['flagged']]
    print(f"{len(records)} reports checked · {len(suspects)} incomplete reports marked ready")
    for row in suspects:
        print(row['run'], row['lab'], ', '.join(g['id']+' '+g['status'] for g in row['gaps']))
    print('Historical decisions only. Confirm release disposition with each lab.')
