#!/usr/bin/env python3
"""Stress in world financial markets, daily since 2000, from the US Treasury's Office of Financial Research.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.financialresearch.gov/financial-stress-index/data/fsi.csv'
RAW = ROOT / 'archive' / 'fsi.csv.gz'
COLS = {'Date': 'date', 'OFR FSI': 'index', 'Credit': 'credit', 'Equity valuation': 'share_prices', 'Safe assets': 'safe_assets', 'Funding': 'funding', 'Volatility': 'volatility', 'United States': 'united_states', 'Other advanced economies': 'other_advanced_economies', 'Emerging markets': 'emerging_markets'}
day = datetime.date.fromisoformat; live = '--offline' not in sys.argv
if live:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: raw = urllib.request.urlopen(req, timeout=120).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(10 * (i + 1))
    RAW.write_bytes(gzip.compress(raw, 9, mtime=0))
R = csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode('utf-8-sig'))); assert R.fieldnames == list(COLS), R.fieldnames
rows = [{COLS[k]: v.strip() for k, v in r.items()} for r in R]
for r in rows:
    v = {k: float(x) for k, x in r.items() if k != 'date'}; assert -15 < v['index'] < 60, r
    kinds = v['credit'] + v['share_prices'] + v['safe_assets'] + v['funding'] + v['volatility']; places = v['united_states'] + v['other_advanced_economies'] + v['emerging_markets']
    assert abs(kinds - v['index']) < .01 and (abs(places - v['index']) < .01 or r['date'] == '2018-11-01'), ('parts do not add up', r)
ds = [r['date'] for r in rows]
assert len(rows) >= 6830 and ds[0] == '2000-01-03' and all(0 < (day(b) - day(a)).days <= 7 for a, b in zip(ds, ds[1:])), ('short file or hole', len(rows))
assert all(abs(float(b['index']) - float(a['index'])) < 8 for a, b in zip(rows, rows[1:])), 'jump'
if live: assert (datetime.date.today() - day(ds[-1])).days <= 10, ('source has stopped', ds[-1])
f = ROOT / 'data' / 'daily.csv'
old = {r['date']: r for r in csv.DictReader(open(f))} if f.exists() else {}
assert not set(old) - set(ds), 'published days gone'
moved = [abs(float(r['index']) - float(old[r['date']]['index'])) for r in rows if r['date'] in old]
assert sum(any(abs(float(r[c]) - float(old[r['date']][c])) > .3 for c in COLS.values() if c != 'date') for r in rows if r['date'] in old) <= 15, 'the parts of the index have been rewritten'
assert max(moved, default=0) < 1.5 and sum(m > .3 for m in moved) <= 15, ('history rewritten', max(moved), sum(m > .3 for m in moved))
with open(f, 'w', newline='') as h:
    w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), rows[-1], 'changed days', sum(m > 0 for m in moved))
