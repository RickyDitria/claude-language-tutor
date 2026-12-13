import json, sys, re, collections
import os
HERE = os.path.dirname(os.path.abspath(__file__))
for name in ('glosses.py', 'supplement.py', 't2s.py'):
    exec(open(os.path.join(HERE, name), encoding='utf8').read())
freq = json.load(open(sys.argv[1], encoding='utf8'))
out_path = sys.argv[2]
TOTAL = freq['total_tokens']; NFILES = 58
# corpus spelling/reading -> card key
MAP = {
 ('哩個','ni1go3'):('呢個','ni1go3'), ('哩啲','ni1di1'):('呢啲','ni1di1'), ('哩度','ni1dou6'):('呢度','ni1dou6'),
 ('哩','ni1'):('呢','ni1'), ('哩樣','ni1joeng6'):('呢樣','ni1joeng6'),
 ('𡃉','gaa3'):('㗎','gaa3'), ('𠺢','gaa1'):('㗎','gaa3'), ('㗎','gaa4'):('㗎','gaa3'), ('㗎','gaa3'):('㗎','gaa3'),
 ('揾','wan2'):('搵','wan2'), ('𡁵','gan2'):('緊','gan2'), ('𠻹','tim1'):('添','tim1'),
 ('嚹','laa3'):('喇','laa3'), ('喇','laa1'):('喇','laa3'), ('囖','lo1'):('囉','lo1'),
 ('吓','haa5'):('下','haa5'), ('到','dou2'):('到','dou3'),
 ('啱','aam1'):('啱','ngaam1'), ('返來','faan1lei4'):('返來','faan1lai4'),
}
VARIANTS = {('㗎','gaa3'):['𡃉','𠺢'], ('喇','laa3'):['嚹'], ('囉','lo1'):['囖'], ('搵','wan2'):['揾'], ('緊','gan2'):['𡁵'],
 ('添','tim1'):['𠻹'], ('呢','ni1'):['哩'], ('呢個','ni1go3'):['哩個'], ('呢啲','ni1di1'):['哩啲'], ('呢度','ni1dou6'):['哩度'],
 ('呢樣','ni1joeng6'):['哩樣'], ('下','haa5'):['吓'], ('來','lai4'):['嚟'], ('出來','ceot1lai4'):['出嚟'], ('返來','faan1lai4'):['返嚟'],
 ('俾','bei2'):['畀'], ('鍾意','zung1ji3'):['中意'], ('重','zung6'):['仲'], ('琴日','kam4jat6'):['尋日']}
ALT_JP = {('㗎','gaa3'):['gaa1','gaa4'], ('喇','laa3'):['laa1'], ('到','dou3'):['dou2'], ('來','lai4'):['lei4'],
 ('返來','faan1lai4'):['faan1lei4'], ('出來','ceot1lai4'):['ceot1lei4'], ('阿爸','aa3baa4'):['aa3baa1'], ('嚟','lai4'):['lei4']}
FORMALITY = {('鬼','gwai2'):'casual', ('死','sei2'):'casual', ('衰','seoi1'):'casual', ('犀利','sai1lei6'):'casual',
 ('正','zeng3'):'casual', ('掂','dim6'):'casual', ('你好','nei5hou2'):'polite', ('多謝','do1ze6'):'polite', ('唔該','m4goi1'):'polite'}
cnt = collections.Counter(); files = collections.Counter(); merged_from = collections.defaultdict(set)
for it in freq['items']:
    k = (it['word'], it['jyutping']); k2 = MAP.get(k, k)
    cnt[k2] += it['count']; files[k2] = max(files[k2], it['files'])
    if k2 != k: merged_from[k2].add(k)
SYL = re.compile(r'[a-z]+[1-6]')
def syllables(chars, jp):
    parts = SYL.findall(jp)
    if len(parts) != len(chars) or ''.join(parts) != jp: raise SystemExit(f'syllable mismatch {chars} {jp}')
    return [{"char": c, "jyutping": p, "tone": int(p[-1]), "checked": p[-2] in 'ptk'} for c, p in zip(chars, parts)]
def written(s):
    if not s: return None
    m = re.match(r'^(\S+)(?: (.+))?$', s); ch, rest = m.group(1), m.group(2)
    alts = [x.strip() for x in s.split(' / ')]
    res = []
    for a in alts:
        bits = a.split(' ')
        res.append({"traditional": bits[0], "simplified": t2s(bits[0]), "jyutping": bits[1] if len(bits) > 1 else None})
    return res
cards = []
def card(key, val, lst):
    w, jp = key; pos, gloss, reg, weq, note, review = val
    syl = syllables(w, jp)
    review = list(review)
    weqv = written(weq)
    if weqv and any(x['jyutping'] is None for x in weqv) and 'written_equivalent' not in review: review.append('written_equivalent')
    c = {"id": f"yue-{jp}-{w}", "language": "Cantonese", "list": lst,
         "traditional": w, "simplified": t2s(w), "variants": VARIANTS.get(key, []),
         "jyutping": jp, "alt_jyutping": ALT_JP.get(key, []),
         "syllables": syl, "tones": [s['tone'] for s in syl], "tone_pattern": '-'.join(str(s['tone']) for s in syl),
         "pos": pos, "meaning_english": gloss, "register": reg, "formality": FORMALITY.get(key, 'neutral'),
         "written_equivalent": weqv, "notes": note or None}
    n = cnt.get(key, 0)
    c["frequency"] = {"source": "HKCanCor", "count": n, "per_10k_words": round(n / TOTAL * 10000, 2), "files": files.get(key, 0), "files_total": NFILES,
                      "merged_spellings": sorted(f"{a} {b}" for a, b in merged_from.get(key, []))}
    c["needs_review"] = review
    return c
core = [card(k, v, 'core') for k, v in G.items()]
missing = [c['traditional'] + ' ' + c['jyutping'] for c in core if c['frequency']['count'] == 0]
if missing: raise SystemExit(f'no corpus count: {missing}')
core.sort(key=lambda c: -c['frequency']['count'])
for i, c in enumerate(core): c['frequency']['rank'] = i + 1
surv = [card(k, v, 'survival') for k, v in S.items()]
for c in surv: c['frequency']['rank'] = None
ids = [c['id'] for c in core + surv]; assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
doc = {"schema": "cantonese-vocab-card/1", "language": "Cantonese", "variety": "Hong Kong",
       "source": {"corpus": "Hong Kong Cantonese Corpus (HKCanCor), as distributed in PyCantonese 5.0.0", "license": "CC BY 4.0",
                  "attribution": "Luke, Kang Kwong and May L.Y. Wong (2015). The Hong Kong Cantonese Corpus: Design and Uses. Journal of Chinese Linguistics.",
                  "tokens_counted": TOTAL, "files": NFILES,
                  "method": "Counted Chinese-character word tokens by (word, Jyutping) from the corpus %mor tiers. Kept words that appear in at least 10 of 58 files, dropped interjections, personal names and a few topic-bound words, merged spelling variants. Survival words are added by hand and have no rank."},
       "generated_by": "Claude (first version, 2026-12-10)",
       "caveats": ["English glosses, notes, register labels, written equivalents and simplified forms are first-pass work by Claude, not copied from a dictionary. Fields listed in needs_review are the least certain.",
                   "Jyutping comes from the corpus annotation except where needs_review lists jyutping.",
                   "HKCanCor is late-1990s radio and conversation (about 123k word tokens), so modern and everyday-errand words are under-represented; the survival list covers some of that."],
       "cards": core + surv}
with open(out_path, 'w', encoding='utf8') as f:
    f.write('{\n')
    for k in ["schema", "language", "variety", "source", "generated_by", "caveats"]:
        f.write(f'"{k}": ' + json.dumps(doc[k], ensure_ascii=False) + ',\n')
    f.write('"cards": [\n' + ',\n'.join(json.dumps(c, ensure_ascii=False) for c in doc['cards']) + '\n]\n}\n')
print(len(core), len(surv))
