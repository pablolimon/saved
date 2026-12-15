"""Build site/index.html from data/saved.csv and scripts/template.html."""
import csv, datetime, json, pathlib, re
from categorize import categorize

ROOT = pathlib.Path(__file__).resolve().parent.parent
MASTER, TPL, SITE = ROOT / 'data' / 'saved.csv', ROOT / 'scripts' / 'template.html', ROOT / 'site'
NEW_DAYS = 7


def num(v):
    v = (v or '').strip()
    return int(v) if v.isdigit() else 0


rows = list(csv.DictReader(open(MASTER, encoding='utf-8', newline='')))
cut = (datetime.date.today() - datetime.timedelta(days=NEW_DAYS)).isoformat()
cats = categorize(rows)
data = []
for d, cat in zip(rows, cats):
    m = re.search(r'instagram\.com/(p|reel|reels|tv)/([^/?#]+)', d['Link'])
    if not m:
        continue
    cap = re.sub(r'\s+', ' ', d['Caption'] or '').strip()[:400]
    path = 'reel' if m.group(1) == 'reels' else m.group(1)
    data.append([m.group(2), path, d['Creator'], d['Creator name'], cap, d['Date posted'], d['Type'],
                 num(d['Length (sec)']), num(d['Views']), num(d['Likes']), num(d['Rank']),
                 1 if d.get('Added') and d['Added'] >= cut else 0, cat])
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
SITE.mkdir(exist_ok=True)
html = TPL.read_text(encoding='utf-8').replace('/*DATA*/[]', js).replace('__UPDATED__', datetime.date.today().isoformat())
(SITE / 'index.html').write_text(html, encoding='utf-8')
print(f'built site with {len(data)} posts, {sum(x[11] for x in data)} new this week')
