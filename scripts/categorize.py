"""Give every post a category from scripts/categories.json (keywords) or the Category column."""
import collections, json, pathlib, re

CFG = pathlib.Path(__file__).resolve().parent / 'categories.json'
OTHER = 'Other'


def load():
    cfg = json.loads(CFG.read_text(encoding='utf-8'))
    return {k: [w.lower() for w in v] for k, v in cfg.items() if not k.startswith('_')}


def _hits(words, tokens, text, handle):
    n = 0
    for w in words:
        if ' ' in w:
            n += w in text
        elif w.endswith('*'):
            n += any(t.startswith(w[:-1]) for t in tokens)
        elif '.' in w or '_' in w:
            n += 3 * (w in handle)
        else:
            n += w in tokens
    return n


def categorize(rows, creator_key='Creator', name_key='Creator name', caption_key='Caption', manual_key='Category'):
    """rows: list of dicts. Returns list of category names, same order."""
    cats = load()
    out = []
    for d in rows:
        manual = (d.get(manual_key) or '').strip()
        if manual:
            out.append(manual)
            continue
        handle = (d.get(creator_key) or '').lower()
        text = ' '.join([d.get(caption_key) or '', d.get(name_key) or '']).lower()
        tokens = set(re.findall(r'[\w.]+', text.replace('#', ' ').replace('@', ' ')))
        tokens |= set(re.findall(r'\w+', text))
        htokens = set(re.findall(r'[a-z0-9]+', handle))
        best, score = OTHER, 0
        for c, words in cats.items():
            s = _hits(words, tokens, text, handle) + 3 * _hits([w for w in words if ' ' not in w and '.' not in w and '_' not in w], htokens | {handle}, '', '')
            if s > score:
                best, score = c, s
        out.append(best)
    # posts we couldn't place inherit their creator's most common category
    by = collections.defaultdict(collections.Counter)
    for d, c in zip(rows, out):
        if c != OTHER:
            by[d.get(creator_key)][c] += 1
    return [by[d.get(creator_key)].most_common(1)[0][0] if c == OTHER and by[d.get(creator_key)] else c
            for d, c in zip(rows, out)]


if __name__ == '__main__':
    import csv, sys
    p = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'saved.csv'
    rows = list(csv.DictReader(open(p, encoding='utf-8')))
    c = collections.Counter(categorize(rows))
    for k, v in c.most_common():
        print(f'{v:5}  {k}')
