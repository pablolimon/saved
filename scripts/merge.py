"""Merge every CSV in inbox/ into data/saved.csv (the master spreadsheet).

- Duplicates (same post link) are merged: likes/views/caption are refreshed.
- Posts not seen before go to the top, in the export's own save order.
- Old posts are never removed, even if a new export only covers recent saves.
- Processed files are moved to inbox/processed/.
"""
import csv, datetime, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
INBOX, DONE, MASTER = ROOT / 'inbox', ROOT / 'inbox' / 'processed', ROOT / 'data' / 'saved.csv'
COLS = ['Year', 'Month', 'Day', 'Date posted', 'Creator', 'Creator name', 'Caption', 'Link', 'Type',
        'Length (sec)', 'Views', 'Likes', 'Save order (1 = most recent save)']
OUT = ['Rank', 'Added', 'Category'] + COLS
ORDER = 'Save order (1 = most recent save)'


def key(link):
    m = re.search(r'instagram\.com/(?:p|reel|reels|tv)/([^/?#]+)', link or '')
    return m.group(1) if m else None


def read_export(path):
    rows = list(csv.reader(open(path, encoding='utf-8-sig', newline='')))
    if not rows:
        return []
    hdr, body, out, i = rows[0], rows[1:], [], 0
    n = len(hdr)
    while i < len(body):
        r = body[i]
        # a caption that broke across two records: glue it back together
        while len(r) < n and i + 1 < len(body) and not any('instagram.com/' in x for x in r):
            nxt = body[i + 1]
            r = r[:-1] + [r[-1] + ' ' + nxt[0]] + nxt[1:]
            i += 1
        out.append({k: (v or '').replace('�', '') for k, v in zip(hdr, r)})
        i += 1
    return [d for d in out if key(d.get('Link'))]


def num(v):
    v = (v or '').strip()
    return int(v) if v.isdigit() else None


def main():
    master = list(csv.DictReader(open(MASTER, encoding='utf-8', newline=''))) if MASTER.exists() else []
    by = {key(d['Link']): d for d in master}
    files = sorted(p for p in INBOX.glob('*.csv'))
    if not files:
        print('inbox is empty, nothing to merge')
    today = datetime.date.today().isoformat()
    added = 0
    for f in files:
        rows = read_export(f)
        rows.sort(key=lambda d: num(d.get(ORDER)) or 10 ** 9)
        fresh = []
        for d in rows:
            k = key(d['Link'])
            if k in by:
                old = by[k]
                for c in COLS + ['Category']:
                    if c != ORDER and (d.get(c) or '').strip():
                        old[c] = d[c]
            else:
                rec = {c: d.get(c, '') for c in COLS + ['Category']}
                rec['Added'] = today
                by[k] = rec
                fresh.append(rec)
        fk = {key(x['Link']) for x in fresh}
        master = fresh + [d for d in master if key(d['Link']) not in fk]
        added += len(fresh)
        print(f'{f.name}: {len(rows)} rows, {len(fresh)} new')
        DONE.mkdir(exist_ok=True)
        shutil.move(str(f), DONE / f'{today}-{f.name}')
    for i, d in enumerate(master, 1):
        d['Rank'] = i
    MASTER.parent.mkdir(exist_ok=True)
    with open(MASTER, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, OUT, extrasaction='ignore')
        w.writeheader()
        w.writerows(master)
    print(f'master: {len(master)} posts ({added} new)')


if __name__ == '__main__':
    sys.exit(main())
