#!/usr/bin/env python3 -I
"""Ingest three classical Sanskrit commentaries on the Bhagavad Gita from GRETIL.

Source ids (one per commentary):
  gita-shankara-bhashya-sa   GRETIL sa_bhagavadgItA-comm.txt            (Adhyayas 1-17 only)
  gita-ramanuja-bhashya-sa   GRETIL sa_rAmAnuja-bhagavadgItAbhASya.txt
  gita-sridhara-subodhini-sa GRETIL sa_bhagavadgItA-4comm.txt           (only the Sridhara parts are taken)

Usage: python3 -I scripts/sources/gita_sanskrit_commentaries_gretil.py [download|parse|all]
Text is copied verbatim from the GRETIL plain-text files (IAST transliteration).
Only structural markers are removed (see strip rules in each parser).
Verse numbering of all three files is the 34-verse numbering of chapter 13; gold uses the
35-verse numbering (Arjuna's question = 13.1), so for chapter 13 source verse n maps to gold verse n+1.
"""
import hashlib, json, os, re, sys, time, unicodedata, urllib.request, datetime, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOOK = 'bhagavad-gita'
BASE = 'https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/'
UA = 'vishwa-vani-ingest/0.1'
SOURCES = {
    'gita-shankara-bhashya-sa': dict(file='sa_bhagavadgItA-comm.txt', author='shankara',
        author_name='Adi Shankaracharya (commentary ascribed to Samkara)', period='c. 8th century CE',
        work='Bhagavadgita-bhashya (Sankara-bhashya), Adhyayas 1-17',
        edition='GRETIL e-text, input by Gaudiya Grantha Mandira (from bhgsbh_u.htm), TEI 2020-07-31; IAST'),
    'gita-ramanuja-bhashya-sa': dict(file='sa_rAmAnuja-bhagavadgItAbhASya.txt', author='ramanuja',
        author_name='Ramanujacharya', period='c. 11th-12th century CE',
        work='Bhagavadgita-bhashya (Ramanuja)',
        edition='GRETIL e-text, input by Sadanori Ishitobi (from ramgbhau.htm), TEI 2020-07-31; IAST'),
    'gita-sridhara-subodhini-sa': dict(file='sa_bhagavadgItA-4comm.txt', author='sridhara',
        author_name='Sridhara Swami (Subodhini)', period='c. 14th century CE',
        work='Subodhini tika on the Bhagavadgita (Sridhara part of the 4-commentary e-text)',
        edition='GRETIL e-text, input by Gaudiya Grantha Mandira (from bhg4c__u.htm), TEI 2020-07-31; IAST'),
}
SPEAKER = re.compile(r"^\S+( \S+)?\s+uvāca\s*$")

def bronze(sid): return os.path.join(ROOT, 'data/1-bronze', BOOK, sid)

def download():
    for sid, s in SOURCES.items():
        d = bronze(sid); os.makedirs(d, exist_ok=True)
        url = BASE + s['file']
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(os.path.join(d, s['file']), 'wb').write(data)
        ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        open(os.path.join(d, 'SOURCE_FILES.txt'), 'w').write(
            f"url\tretrieved_at\tsha256\tbytes\n{url}\t{ts}\t{hashlib.sha256(data).hexdigest()}\t{len(data)}\n")
        print('downloaded', url, len(data)); time.sleep(2)

def gold_ids():
    ids = []
    for f in glob.glob(os.path.join(ROOT, 'data/3-gold', BOOK, f'{BOOK}-chapter-*.json')):
        ids += [v['id'] for v in json.load(open(f, encoding='utf8'))]
    return ids

class Mapper:
    def __init__(self):
        self.ids = set(gold_ids()); self.start = {}
        for i in self.ids:
            c, v = i.split('_')[1:]
            self.start[(int(c), int(v.split('-')[0]))] = i
    def gid(self, c, n):
        g = n + 1 if c == 13 else n   # chapter 13: source 34-verse numbering -> gold 35-verse numbering
        return self.start.get((c, g))

def text_of(path):
    t = unicodedata.normalize('NFC', open(path, encoding='utf8').read())
    return t[t.index('\n# Text') + 7:]

def paras(t): return [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]

def read_chapter_verse_markers(): pass

# ---------- Shankara ----------
def parse_shankara(path):
    parse_shankara.long = []
    raw = re.sub(r'(\|\|\s*bhgs_[\d\.\-]+\s*\|\|)', r'\1\n\n', text_of(path))
    raw = re.sub(r'={10,}', '\n\n', raw)
    ps = paras(raw); segs = []; cur = {'v': [], 't': []}
    VM = re.compile(r'\|\|\s*bhg_(\d+)\.(\d+)\s*\|\|')
    for p in ps:
        if re.fullmatch(r'bhg \d+', p) or re.fullmatch(r'=+', p) or p.startswith('[*note:'): continue
        ms = list(VM.finditer(p))
        if ms:
            assert len(ms) == 1, p[:80]
            ls = p.split('\n')
            k = len(p[:ms[0].start()].split('\n')) - 1      # index of the line holding the marker
            while k > 0 and len(ls[k - 1]) < 110: k -= 1
            if k > 0:      # long lines before the stanza are commentary glued to the verse paragraph
                cur['t'].append('\n'.join(ls[:k])); parse_shankara.long.append(ms[0].group(0))
            m = ms[0]; cur['v'].append((int(m.group(1)), int(m.group(2))))
            p = p[m.end():].strip()      # commentary text that follows the verse in the same paragraph
            if not p: continue
        if SPEAKER.match(p) or re.fullmatch(r"[^|]{0,80}dhyāyaḥ\s*\|?", p) or re.fullmatch(r'.{0,80}nāma .{0,40}dhyāyaḥ \|', p): continue
        m = re.search(r'\s*\|\|\s*bhgs_(\d+)\.(\d+)(?:-\d+)?\s*\|\|\s*$', p)
        if m:
            p = p[:m.start()].rstrip(); cur['t'].append(p); segs.append(cur); cur = {'v': [], 't': []}; continue
        cur['t'].append(p)
    if cur['t'] or cur['v']:
        if not cur['v'] and segs: segs[-1]['t'] += cur['t']      # trailing colophon after the last marker
        else: segs.append(cur)
    out = []
    for s in segs:
        if s['t']: out.append((s['v'], '\n\n'.join(s['t'])))
    return out

# ---------- Ramanuja ----------
def parse_ramanuja(path):
    ps = paras(text_of(path)); units = []; pend = []; byv = {}; cur = None; i = 0
    def kind(p):
        if re.search(r'BhG_\d+\.\d+\S*\s*$', p): return 'V'
        if re.search(r'\(BhGR_p[^)]*\)\s*$', p): return 'P'
        return 'C'
    ks = [kind(p) for p in ps]
    ks[0] = 'P'  # opening invocation (carries a page tag without parentheses)
    def clean(p):
        p = re.sub(r'\s*\(BhGR_[^)]*\)', '', p); p = re.sub(r'\s*BhGR_p\d+\s*$', '', p); return p.strip()
    for idx, p in enumerate(ps):
        k = ks[idx]
        if k == 'V':
            m = re.search(r'BhG_(\d+)\.(\d+)\S*\s*$', p); key = (int(m.group(1)), int(m.group(2)))
            if key not in byv:
                byv[key] = {'key': key, 't': []}; units.append(byv[key])
            cur = byv[key]; cur['t'] += pend; pend = []
        elif k == 'P':
            # intro paragraph: belongs to the next verse if the run of P ends at a verse marker
            j = idx
            while j < len(ps) and ks[j] == 'P': j += 1
            if j < len(ps) and ks[j] == 'V': pend.append(clean(p))
            elif cur is not None: cur['t'].append(clean(p))
            else: pend.append(clean(p))
        else:
            (cur['t'] if cur is not None else pend).append(clean(p))
    runs = []; acc = []
    for u in units:
        acc.append(u['key'])
        if u['t']:
            runs.append((acc, '\n\n'.join(u['t']))); acc = []
    return runs, acc

# ---------- Sridhara ----------
# The 4-commentary e-text has one "bhg c.v" header per block, but a block can hold several verses
# (each verse = multi-line paragraph ending ||N|| followed by labelled commentary paragraphs).
def parse_sridhara(path):
    t = text_of(path); blocks = re.split(r'(?m)^bhg ([\d\.\-]+)\n', t)
    units = {}; order = []; rejected = []
    def unit(k):
        if k not in units: units[k] = []; order.append(k)
        return k
    last = None
    for i in range(1, len(blocks), 2):
        ref, body = blocks[i], blocks[i + 1]
        m = re.match(r'(\d+)\.(\d+)(?:-(\d+))?$', ref); c, a = int(m.group(1)), int(m.group(2)); b = int(m.group(3) or a)
        cur = None; auth = None; lastn = a - 1; seen_verse = False
        def split_merged(plist):
            # a verse stanza glued (no blank line) to the end of the previous paragraph
            for p in plist:
                if '\n' in p:
                    ls = p.split('\n')
                    for k in range(len(ls) - 1):
                        if re.search(r'\|\|\s*\d+(?:-\d+)?\s*\|\|\s*$', ls[k]) and re.search(r'\|+\s*\d+\s*\|+\s*$', ls[-1]) and '|' in ls[k + 1] and not re.match(r'(śrīdhara|madhusūdana|viśvanātha|baladeva)', ls[k + 1]):
                            yield '\n'.join(ls[:k + 1]); yield '\n'.join(ls[k + 1:]); break
                    else: yield p
                else: yield p
        for p in split_merged(paras(body)):
            ml = re.match(r'(śrīdhara|madhusūdana|viśvanātha|baladeva)ḥ?\s*(?::|-+|—)?[ \t]*', p)
            if ml and p.startswith(ml.group(1)) and (ml.end() > len(ml.group(1)) or len(p) == len(ml.group(1))):
                auth = ml.group(1); p = p[ml.end():].strip()
                if cur is None: cur = [unit((c, n)) for n in range(a, b + 1)][-1]; lastn = b
                if auth == 'śrīdhara' and p: units[cur].append(p)
                continue
            mv = re.search(r"\|+\s*(\d+)(?:-(\d+))?\s*\|+\s*$", p)
            if mv:
                n0 = int(mv.group(1)); n1 = int(mv.group(2) or n0)
                if n0 == lastn + 1 or (not seen_verse and n0 == a):
                    ks = [unit((c, n)) for n in range(n0, n1 + 1)]; cur = ks[-1]; lastn = n1; seen_verse = True; auth = None
                    continue
                rejected.append((ref, p[-30:]))
            if auth == 'śrīdhara' and cur is not None: units[cur].append(p)
    parse_sridhara.rejected = rejected
    runs = []; acc = []
    for k in order:
        acc.append(k)
        if units[k]: runs.append((acc, '\n\n'.join(units[k]))); acc = []
    return runs, acc

def write_all():
    M = Mapper(); ids = set(M.ids); report = {}
    for sid, s in SOURCES.items():
        path = os.path.join(bronze(sid), s['file']); recs = []; unmapped = []
        url = BASE + s['file']
        def add(units, text, ref):
            g = [M.gid(c, n) for c, n in units]
            for (c, n), x in zip(units, g):
                if x is None: unmapped.append(f'{c}.{n}')
            g = [x for x in dict.fromkeys(g) if x]
            if not g: return
            r = dict(verse_id=g[0], source_id=sid, kind='commentary', lang='sa', script='iast', author=s['author'],
                     author_name=s['author_name'], work=s['work'], edition=s['edition'], year=None, period=s['period'],
                     licence='public-domain-work-digital-edition-terms-checked',
                     source_ref=f'{url} ; ref bhg {ref}', text=text, review='sampled')
            if len(g) > 1: r['covers'] = g
            recs.append(r)
        if sid == 'gita-shankara-bhashya-sa':
            for vs, tx in parse_shankara(path):
                # this e-text numbers Gita 13.34/13.35 where the standard numbering has 13.33/13.34 (no 13.33 in the file)
                vs = [(c, n - 1 if (c == 13 and n >= 34) else n) for c, n in vs]
                if not vs: unmapped.append('(text without verse) ' + tx[:40]); continue
                add(vs, tx, f"{vs[0][0]}.{vs[0][1]}" + (f"-{vs[-1][0]}.{vs[-1][1]}" if len(vs) > 1 else ''))
            print('  shankara long verse-prefix paragraphs:', parse_shankara.long)
        elif sid == 'gita-ramanuja-bhashya-sa':
            runs, left = parse_ramanuja(path)
            for vs, tx in runs: add(vs, tx, f"{vs[0][0]}.{vs[0][1]}" + (f"-{vs[-1][0]}.{vs[-1][1]}" if len(vs) > 1 else ''))
            if left: unmapped.append('trailing verses without commentary: ' + str(left))
        else:
            runs, left = parse_sridhara(path)
            for vs, tx in runs: add(vs, tx, f"{vs[0][0]}.{vs[0][1]}" + (f"-{vs[-1][0]}.{vs[-1][1]}" if len(vs) > 1 else ''))
            if left: unmapped.append('verses without Sridhara text: ' + ', '.join(f'{c}.{n}' for c, n in left))
            print('  sridhara verse-like paragraphs rejected:', len(parse_sridhara.rejected), parse_sridhara.rejected[:5])
        # dedupe (verse_id, source_id): merge by keeping first, report
        seen = {}
        for r in recs:
            if r['verse_id'] in seen: unmapped.append('duplicate ' + r['verse_id'])
            else: seen[r['verse_id']] = r
        recs = list(seen.values())
        d = os.path.join(ROOT, 'data/2-silver', BOOK, 'sourced'); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, sid + '.jsonl'), 'w', encoding='utf8') as f:
            for r in recs: f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print(sid, len(recs), 'records; unmapped/notes:', unmapped[:12], len(unmapped))

LICENCE_EVIDENCE = ("GRETIL file header (read 2026-12-10), Licence: 'This e-text was provided to GRETIL in good faith that no copyright "
  "rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management at "
  "gretil(at)sub(dot)uni-goettingen(dot)de. The file will be immediately removed pending resolution of the claim. Distributed under a "
  "Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.' The commentary is a pre-modern work (author d. before 1400 CE); "
  "the digital edition is CC BY-NC-SA 4.0 (NonCommercial, ShareAlike): OWNER DECISION needed if the app is or becomes commercial. "
  "gretil.sub.uni-goettingen.de/robots.txt returns 404 (no restrictions). Gita Supersite / Heritage IITK (HCAL-1.2 forbids systematic harvesting; "
  "robots.txt disallows ClaudeBot/anthropic-ai) and sanskritdocuments.org (robots.txt disallows ClaudeBot; volunteer-text terms) were NOT used.")

def write_meta():
    import random
    M = Mapper(); gold = M.ids; chap = {}
    for i in gold: chap[i.split('_')[1]] = chap.get(i.split('_')[1], 0) + 1
    for sid, s in SOURCES.items():
        recs = [json.loads(l) for l in open(os.path.join(ROOT, 'data/2-silver', BOOK, 'sourced', sid + '.jsonl'), encoding='utf8')]
        cov = set()
        for r in recs: cov.add(r['verse_id']); cov.update(r.get('covers', []))
        gaps = sorted((i for i in gold if i not in cov), key=lambda x: (int(x.split('_')[1]), int(x.split('_')[2].split('-')[0])))
        sf = open(os.path.join(bronze(sid), 'SOURCE_FILES.txt')).read().strip().split('\n')[1].split('\t')
        meta = dict(source_id=sid, book=BOOK, kind='commentary', lang='sa', script='iast', author=s['author_name'], work=s['work'],
            edition=s['edition'], translator_or_editor='GRETIL (Gottingen Register of Electronic Texts in Indian Languages)',
            year=None, period=s['period'], licence='public-domain-work-digital-edition-terms-checked', licence_evidence=LICENCE_EVIDENCE,
            urls=[BASE + s['file']], retrieved_at=sf[1], parser='scripts/sources/gita_sanskrit_commentaries_gretil.py',
            coverage=dict(expected=700, records=len(recs), gold_ids_covered=len(cov), gaps=gaps))
        json.dump(meta, open(os.path.join(ROOT, 'data/sources', sid + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        per = {}
        for i in cov: per[i.split('_')[1]] = per.get(i.split('_')[1], 0) + 1
        rnd = random.Random(20261210).sample(recs, 10)
        L = [f'# {sid}', '', f'Source: {BASE + s["file"]} (sha256 {sf[2]}, {sf[3]} bytes, retrieved {sf[1]})', '',
             f'Records: {len(recs)} (one per commentary unit; grouped units carry `covers`). Gold verse ids covered: {len(cov)} / 700.', '',
             'Text is IAST (Roman) exactly as in the GRETIL file; only structural markers (verse/commentary reference tags, page tags, separator lines, speaker lines, chapter-title lines) were removed.', '',
             '## Counts per chapter (gold ids covered / expected)', '', '| ch | covered | expected |', '|---|---|---|']
        L += [f'| {c} | {per.get(c, 0)} | {chap[c]} |' for c in sorted(chap, key=int)]
        L += ['', '## Gaps (gold ids with no commentary text in this source)', '', ', '.join(g.replace(BOOK + '_', '') for g in gaps) or 'none', '',
              '## Verse-number mapping', '',
              '- Gold chapter 13 uses the 35-verse numbering (13.1 = Arjuna question; gold id 13_2 = "idam sariram"). GRETIL uses 34-verse numbering, so source 13.n maps to gold 13_(n+1). Source 13.34 ("ksetraksetrajnayor evam") has no gold id (gold ends at 13_34) and is dropped. Gold 13_1-2 (question + first verse) gets no record; the commentary on "idam sariram" is attached to 13_2.',
              '- Gold group ids (e.g. 1_16-18) replace the first verse of the group; a source commentary on verse n is attached to the gold id that starts at n.',
              '- A commentary spanning several verses is attached to the first verse and lists all gold ids in `covers` (including the first).']
        if sid == 'gita-shankara-bhashya-sa':
            L += ['- The GRETIL file covers Adhyayas 1-17 only (chapter 18 is absent in the source: gap).', '- Shankara comments on 1.1-2.10 together (upodghata + introduction): one record on 1_1 with covers for 1_1 .. 2_10.',
                  '- The file numbers 13.34/13.35 where the standard numbering has 13.33/13.34 (no 13.33); the parser subtracts 1 for n>=34 in chapter 13.']
        if sid == 'gita-sridhara-subodhini-sa':
            L += ['- Taken from the GRETIL 4-commentary file; only paragraphs labelled sridhara (all label variants) are kept; Madhusudana, Visvanatha and Baladeva are not ingested. Verse 1.47 is absent in the file.']
        if sid == 'gita-ramanuja-bhashya-sa':
            L += ['- Verse markers BhG_c.vab / cd / * are treated as the same verse; (BhGR_..) tags removed; paragraphs tagged with a page tag that directly precede a verse are attached to that verse (heuristic). Gaps are verses with no marker in the file (6.20, 14.15, 18.36, 18.44, 18.47).']
        L += ['', '## Licence evidence', '', LICENCE_EVIDENCE, '', '## 10 random records (seed 20261210)', '', 'verse_id | first 200 chars | source_ref', '']
        L += [f"{r['verse_id']} | {r['text'][:200].replace(chr(10), ' ')} | {r['source_ref']}" for r in rnd]
        open(os.path.join(ROOT, 'data/sources/reports', sid + '.md'), 'w', encoding='utf8').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if a in ('download', 'all'): download()
    if a in ('parse', 'all'): write_all(); write_meta()
