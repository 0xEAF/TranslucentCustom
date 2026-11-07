#!/usr/bin/env python3
"""Rewrite hashed Discord class selectors in src/_classes.scss so they survive hash changes.

Usage: python3 tools/migrate_classes.py [--new-classes dump.json]

Reads tools/classes.legacy.scss (original, hashed) and writes src/_classes.scss.
 - Optional dump.json: list of every class name currently used by Discord
   (see README snippet). Used to map old module hashes -> new ones exactly.
 - Stems that are unique are matched as  :is([class^='stem_'],[class*=' stem_'])
 - Generic/ambiguous stems with no known mapping are left untouched (dead but harmless).
"""
import re, sys, json, collections, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
legacy = open(os.path.join(root, 'tools/classes.legacy.scss')).read()
TOK = re.compile(r'\.([A-Za-z][\w\-/\\]*?)(_{1,2})([A-Za-z0-9-]{5,6})(?![\w-])')
GENERIC = set('''alt auto border compact cozy hover inset key lg md sm xs none primary secondary red white thin
side more select menu file game gif member members disabled selected active container header content wrapper icon
title button divider footer row inner root list image separator card avatar scroller text label name input item
focused hidden visible small large medium open closed checked brand danger warning info success link lineClamp1
lineClamp2 lineClamp3 clickable interactive loading'''.split())
vars_ = re.findall(r'^\$(\w+):\s*"(.*)";$', legacy, re.M)

def norm(stem):  # old stem -> current stem naming
    s = stem.replace('\\\\/', '/').replace('\\/', '/')
    s = re.sub(r'^text-(xxs|xs|sm|md|lg|xl|xxl)/', r'body-\1/', s)
    return s

stems = collections.defaultdict(set)
for n, v in vars_:
    for m in TOK.finditer(v):
        stems[norm(m.group(1))].add(m.group(3))

hashmap = {}
if '--new-classes' in sys.argv:
    new = json.load(open(sys.argv[sys.argv.index('--new-classes') + 1]))
    bymod = collections.defaultdict(set)   # new hash -> stems
    for c in new:
        m = re.match(r'^(.*?)_([A-Za-z0-9-]{6})$', c)
        if m: bymod[m.group(2)].add(m.group(1))
    oldmod = collections.defaultdict(set)
    for s, hs in stems.items():
        for h in hs: oldmod[h].add(s)
    for h, ss in oldmod.items():
        best = max(bymod.items(), key=lambda kv: len(kv[1] & ss) / len(kv[1] | ss), default=None)
        if best and len(best[1] & ss) / len(best[1] | ss) >= 0.5 and len(best[1] & ss) >= 1:
            hashmap[h] = best[0]

stats = collections.Counter()
def sel(m):
    raw, h = m.group(1), m.group(3)
    s = norm(raw)
    if h in hashmap:
        stats['exact'] += 1
        return f'.{s}_{hashmap[h]}'.replace('/', '\\\\/')
    if len(stems[s]) == 1 and s not in GENERIC and len(s) > 3:
        stats['stem'] += 1
        return f":is([class^='{s}_'],[class*=' {s}_'])"
    stats['left'] += 1
    return m.group(0)

ov = json.load(open(os.path.join(root, 'tools/overrides.json')))
out = []
for line in legacy.split('\n'):
    m = re.match(r'^(\$\w+:\s*")(.*)(";)$', line)
    if m:
        name = m.group(1)[1:].split(':')[0]
        if name in ov:
            stats['override'] += 1
            out.append(m.group(1) + ov[name] + m.group(3)); continue
        line = m.group(1) + TOK.sub(sel, m.group(2)) + m.group(3)
    out.append(line)
open(os.path.join(root, 'src/_classes.scss'), 'w').write('\n'.join(out))
print(dict(stats))
