"""check_submission.py: structural check of a submitted row (or rows) against constants.csv.
usage: python3 scripts/check_submission.py submissions/<file>.csv     (prints OK or FAIL with reasons; exit 0/1)
Checks: same header as constants.csv; required fields non-empty; bound is lower/upper; holder_source and checker
non-empty; quantavane_best is 'no' unless the holder is Quantavane; a row with an existing id must change best_known
(a resubmission of the listed value is a tie, refused). The mathematical check of the bound itself is done by
running the submitted checker command or reading the cited theorem; this script does not replace it."""
import csv, sys, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQ = ('id', 'constant', 'field', 'bound', 'best_known', 'holder', 'holder_source', 'checker')
def check(path):
    base = list(csv.DictReader(open(os.path.join(HERE, 'constants.csv'), newline='')))
    hdr = list(base[0].keys()); old = {r['id']: r for r in base}
    rd = csv.DictReader(open(path, newline='')); rows = list(rd); bad = []
    if rd.fieldnames != hdr: bad.append('header differs from constants.csv')
    if not rows: bad.append('no rows')
    for i, r in enumerate(rows, 2):
        for k in REQ:
            if not (r.get(k) or '').strip(): bad.append(f'line {i}: empty {k}')
        if not (r.get('bound') or '').startswith(('lower', 'upper')): bad.append(f'line {i}: bound must be lower or upper')
        if (r.get('quantavane_best') or 'no').startswith('yes') and 'Quantavane' not in (r.get('holder') or ''):
            bad.append(f'line {i}: quantavane_best=yes only for rows held by Quantavane')
        o = old.get(r.get('id'))
        if o and o['best_known'].strip() == (r.get('best_known') or '').strip():
            bad.append(f'line {i}: {r["id"]} best_known equals the listed value (a tie is not a record)')
        if o and o['bound'] != r.get('bound'): bad.append(f'line {i}: {r["id"]} bound direction differs from the table')
    return bad
if __name__ == '__main__':
    b = check(sys.argv[1])
    print('OK' if not b else 'FAIL\n' + '\n'.join(b)); sys.exit(1 if b else 0)
