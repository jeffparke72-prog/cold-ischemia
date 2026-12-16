#!/usr/bin/env python3
"""Builds webinar episodes from Jeff's master package (markdown).

  python3 _tools/build-episodes-from-package.py _data_src/cold-window-master-package.md

For every "## SESSION PACKAGE: YYYY-MM-DD-slug" section it writes
  webinar/episodes/YYYY-MM-DD/script.json   scenes for the player (one or more per slide, narration verbatim)
  webinar/episodes/YYYY-MM-DD/plan.html     the attendee action plan (printable; also emailed at the end)
  webinar/episodes/YYYY-MM-DD/sources.html  the session's source list
Narration is Jeff's script text with stage directions and markdown removed. Nothing is rewritten.
"""
import html, json, os, re, sys
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPS = os.path.join(ROOT, 'webinar', 'episodes')
MAXW = 190  # words per scene before a slide is split into parts

SLIDE = re.compile(r'^#{2,3}\s*(?:\[[^\]]*\]\s*)?Slide\s+(\d+)\s*[\u2014\u2013-]\s*(.+?)\s*$')
QA_HEAD = re.compile(r'^#{2,3}\s*(.*(Q&A|[Aa]nswers|[Qq]uestions,? live|[Pp]rompts).*)$')
EXP_HEAD = re.compile(r'^#{2,3}\s*Deep-dive expansions')
EXP_ITEM = re.compile(r'^\*\*After Slide (\d+)\s*[\u2014\u2013-]\s*(.+?)\.?\*\*\s*(.*)$')


def strip_timing(title):
    return re.sub(r'\s*[\[(][^\])]*\d+:\d\d[^\])]*[\])].*$', '', title).strip()


def clean(text):
    """Markdown and stage directions out; spoken text stays word for word."""
    t = re.sub(r'\*?\[(?=[^\]]*[A-Za-z])[^\]]*\]\*?', '', text)        # [stage directions]
    t = re.sub(r'^\s*[-*]\s+\[[ x]\]\s*', '', t, flags=re.M)
    t = re.sub(r'^\s*(?:[-*\u2022]|\d+[.)])\s+', '', t, flags=re.M)    # list markers
    t = re.sub(r'^\s*#+\s*', '', t, flags=re.M)
    t = re.sub(r'^\s*>\s?', '', t, flags=re.M)
    t = t.replace('**', '').replace('__', '')
    t = re.sub(r'(?<![\w*])\*(?!\s)([^*\n]+?)\*(?!\w)', r'\1', t)
    t = re.sub(r'`([^`]*)`', r'\1', t)
    t = re.sub(r'^\s*-{3,}\s*$', '', t, flags=re.M)
    t = re.sub(r'[ \t]+', ' ', t)
    paras = [re.sub(r'\s*\n\s*', ' ', p).strip() for p in re.split(r'\n\s*\n', t)]
    return [p for p in paras if p and re.search(r'[A-Za-z]', p)]


def bolds(text):
    return [re.sub(r'\s+', ' ', b).strip(' .:;,') for b in re.findall(r'\*\*(.+?)\*\*', text, flags=re.S)]


def sentences(p):
    return [s.strip() for s in re.split(r'(?<=[.?!])\s+(?=[A-Z"\u201c])', p) if s.strip()]


def short(s, n=120):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1].rsplit(' ', 1)[0].rstrip(',;:') + '\u2026'


NUM = re.compile(r'(\$)?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*(%|percent|\u00d7| times)?')


def stat_from(b, para_text):
    m = NUM.search(b)
    if not m: return None
    if re.search(r'(Status|Slide|Policy|Part|Section|Table|Form|Grade|Tier|Region)\s*$', b[:m.start()]): return None
    raw = m.group(2).replace(',', '')
    try: n = float(raw)
    except ValueError: return None
    if 1900 <= n <= 2100 and not m.group(3): return None      # a year, not a statistic
    suf = {'%': '%', 'percent': '%', '\u00d7': '\u00d7', ' times': '\u00d7'}.get(m.group(3) or '', '')
    dec = len(raw.split('.')[1]) if '.' in raw else 0
    cap = next((s for s in sentences(re.sub(r'\*\*', '', para_text)) if b[:25] in s), b)
    v = {'t': 'stat', 'n': n, 'suf': suf, 'cap': short(re.sub(r'\*', '', cap), 130)}
    if dec: v['dec'] = dec
    if m.group(1): v['pre'] = '$'
    return v


def list_items(raw):
    items = []
    for l in raw.split('\n'):
        m = re.match(r'^\s*(?:[-*\u2022]|\d+[.)])\s+(.*)$', l) or re.match(r'^\s*(One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten)[.:]\s+(.*)$', l)
        if m: items.append(m.group(m.lastindex))
    return [short(re.sub(r'\*\*', '', i), 95) for i in items if len(i) > 3]


def visual(slide_no, title, raw, session_title, date_label, agenda):
    tl = title.lower()
    if slide_no == 1:
        return {'t': 'title', 'h': session_title.split(':')[0], 'sub': (session_title.split(':', 1)[1].strip() + ' \u00b7 ' if ':' in session_title else '') + date_label}
    if re.search(r'agenda|tonight|what we will cover|road|how tonight works', tl) and slide_no <= 3 and agenda:
        return {'t': 'checklist', 'items': agenda[:6]}
    if re.search(r'action plan|what to do this week', tl):
        items = [short(sentences(p)[0], 95) for p in clean(raw)[1:7] if sentences(p)]
        if len(items) >= 2: return {'t': 'checklist', 'items': items}
    li = list_items(raw)
    if len(li) >= 3:
        return {'t': 'checklist', 'items': li[:7]}
    bs = [b for b in bolds(raw) if 2 <= len(b.split()) <= 18]
    for b in bs:
        if re.search(r'\d', b):
            para = next((p for p in raw.split('\n\n') if b[:20] in p.replace('**', '')), raw)
            v = stat_from(b, para)
            if v: return v
    if len(bs) >= 3:
        return {'t': 'checklist', 'items': [short(b, 95) for b in bs[:6]]}
    bq = [b for b in bs if len(b.split()) >= 5 and not b.endswith(':')]
    if bq:
        return {'t': 'quote', 'q': short(bq[0], 160), 'by': 'Jeff A. Parke \u00b7 The Cold Window'}
    return None


def pull_line(paras, avoid=()):
    cands = [s for p in paras for s in sentences(p) if 6 <= len(s.split()) <= 22 and not s.endswith('?') and s not in avoid]
    good = [s for s in cands if not re.match(r'^(That|This|It|They|These|Those|He|She|And|But|So|Now|Here|There)\b', s)]
    pick = sorted(good or cands, key=lambda s: (abs(len(s.split()) - 12), cands.index(s)))
    return short(pick[0], 160) if pick else short(paras[0], 160)


STOP = {'The', 'And', 'For', 'With', 'From', 'United', 'States', 'National', 'American', 'Journal', 'Policy', 'Policies', 'Kidney', 'Transplant', 'Transplantation',
        'Patient', 'Patients', 'Health', 'Medical', 'Center', 'Centers', 'Program', 'Programs', 'Services', 'Medicare', 'Medicaid', 'Organ', 'Federal', 'Report', 'Annual',
        'Their', 'There', 'These', 'Those', 'Which', 'Where', 'Every', 'About', 'Under', 'After', 'Before', 'Public', 'Final', 'Study', 'Review', 'Rules', 'Section'}
FALLBACK = 'Full source list for this session: Sources link on the closing screen'
COMMON = {'100', '2024', '2025', '2026', '2027', '1000'}


class Sources:
    def __init__(self, md):
        self.items = []
        entries, cur = [], None
        for line in md.split('\n'):
            if re.match(r'^\s*\d+\.\s+\S', line) or re.match(r'^\s*[-*]\s+(Source|Sources|Study|Report)\s*:', line) or re.match(r'^\s*[-*]\s+\*\*', line):
                cur = [line]; entries.append(cur)
            elif line.startswith('#') or not line.strip():
                if line.startswith('#'): cur = None
            elif cur is not None:
                cur.append(line)
        for e in entries:
            txt = re.sub(r'^\s*(?:\d+\.|[-*])\s+(?:(?:Source|Sources|Study|Report)\s*:\s*)?', '', '\n'.join(e)).strip()
            bm = re.match(r'\*\*(.+?)\*\*', txt)
            title = bm.group(1) if bm else re.split(r'(?<=[a-z0-9)\]])\.\s', re.sub(r'\*', '', txt), 1)[0]
            title = re.sub(r'https?://\S+', '', title).strip(' .')
            rest = txt
            keys = set(re.findall(r'\b([A-Z][a-zA-Z\'\-]{2,})(?:,?\s+[A-Z]\.?\s?[A-Z]?\.?(?=[\s,(])|\s+et al)', txt[:300]))
            keys |= set(re.findall(r'\*([^*]{4,60})\*', txt))
            keys |= set(re.findall(r'Policy\s+\d+(?:\.\d+)*(?:\.[A-Z])?', txt))
            keys |= set(re.findall(r'\b\d+ CFR [\d.]+\b', txt))
            for k in ['ISCHEMIA-CKD', 'USPSTF', 'KDIGO', 'National Academies', 'USRDS', 'Federal Register', 'GAO', 'OIG', 'IOTA', 'MPSC', 'Part B-ID', 'Kidney Care Choices', 'Freud', 'Pavlov', 'Skinner']:
                if k in title: keys.add(k)
            keys = {k for k in keys if k not in STOP}
            nums = {n for n in re.findall(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])', title + rest) if (len(n.replace(',', '')) >= 3 or '.' in n) and n not in COMMON}
            names = {w for w in re.findall(r'\b[A-Z][a-z]{4,}\b', title + rest) if w not in STOP}
            self.items.append((title, keys, nums, names))

    def match(self, text, limit=3):
        scored = []
        tn = set(re.findall(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])', text))
        tw = set(re.findall(r'\b[A-Z][a-z]{4,}\b', text))
        for i, (title, keys, nums, names) in enumerate(self.items):
            sc = 3 * sum(1 for k in keys if re.search(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', text))
            sc += 2 * len(nums & tn) + len(names & tw)
            if sc >= 3: scored.append((-sc, i, short(re.sub(r'\s+', ' ', title), 90)))
        return '; '.join(t for _, _, t in sorted(scored)[:limit])


def section(block, start, end_markers):
    i = block.find(start)
    if i < 0: return ''
    j = len(block)
    for e in end_markers:
        k = block.find(e, i + len(start))
        if k >= 0: j = min(j, k)
    return block[i + len(start):j]


def qa_parse(md):
    """Returns (prompts, [(question, answer)])."""
    prompts, pairs = [], []
    for m in re.finditer(r'(?:^|\n)\s*(?:[-*]\s+)?\*\*(?:Q:\s*)?[\u201c"]?(.+?)[\u201d"]?\*\*\s*(?:[\u2014\u2013-]\s*)?\n?(.+?)(?=\n\s*(?:[-*]\s+)?\*\*|\n#|\Z)', md, flags=re.S):
        q, a = m.group(1).strip().strip('"\u201c\u201d'), m.group(2).strip()
        if q.endswith('?') or q.endswith('?"') or re.match(r'^(What|How|Why|Can|Do|Does|Is|Should|Will|Who|My|I|If|Are)\b', q):
            if len(a.split()) >= 8:
                pairs.append((q.rstrip('"\u201d'), a))
    for l in md.split('\n'):
        m = re.match(r'^\s*[-*]\s+[\u201c"](.+?)[\u201d"]\s*$', l)
        if m: prompts.append(m.group(1))
    return prompts, pairs


def build(pkg_name, block, schedule):
    date = pkg_name[:10]
    script_md = section(block, '### PRESENTER SCRIPT', ['### ATTENDEE ACTION PLAN'])
    plan_md = section(block, '### ATTENDEE ACTION PLAN / TAKEAWAY (emailed at end of session)', ['### SOURCES'])
    src_md = section(block, '### SOURCES (show on slides / session page)', ['\n## SESSION PACKAGE'])
    meta = schedule.get(date, {})
    title = meta.get('title') or pkg_name
    import datetime
    d = datetime.date.fromisoformat(date)
    date_label = d.strftime('%A, %B ') + str(d.day) + d.strftime(', %Y') + ' \u00b7 8 PM Eastern'
    srcs = Sources(src_md)

    # split presenter script into slides, expansions and Q&A
    slides, qa_md, exp = [], '', {}
    cur, mode = None, 'pre'
    for line in script_md.split('\n'):
        m = SLIDE.match(line)
        if m:
            cur = {'n': int(m.group(1)), 'title': strip_timing(m.group(2)), 'raw': ''}; slides.append(cur); mode = 'slide'; continue
        if EXP_HEAD.match(line): mode = 'exp'; continue
        if line.startswith('#') and mode in ('slide', 'qa', 'exp') and QA_HEAD.match(line) and 'Slide' not in line:
            mode = 'qa'; continue
        if mode == 'slide': cur['raw'] += line + '\n'
        elif mode == 'qa': qa_md += line + '\n'
        elif mode == 'exp':
            em = EXP_ITEM.match(line.strip())
            if em: exp[int(em.group(1))] = exp.get(int(em.group(1)), '') + '\n\n' + em.group(3)
            elif line.strip() and exp: exp[max(exp)] += '\n' + line
    for s in slides:
        if s['n'] in exp: s['raw'] += '\n\n' + exp[s['n']]

    agenda = [s['title'] for s in slides if s['n'] >= 3 and not re.search(r'action plan|closing|close|questions|agenda', s['title'], re.I)]
    # agenda checklist: pick up to 6 evenly spaced slide titles
    if len(agenda) > 6:
        step = len(agenda) / 6; agenda = [agenda[int(i * step)] for i in range(6)]

    chapters, last_quote = [], None
    for s in slides:
        paras = clean(s['raw'])
        if not paras: continue
        # chunk paragraphs
        chunks, buf = [], []
        for p in paras:
            if buf and sum(len(x.split()) for x in buf) + len(p.split()) > MAXW:
                chunks.append(buf); buf = []
            buf.append(p)
        if buf: chunks.append(buf)
        v0 = visual(s['n'], s['title'], s['raw'], title, date_label, agenda)
        scenes = []
        for i, ch in enumerate(chunks):
            say = ' '.join(ch)
            if i == 0 and v0: v = v0
            else: v = {'t': 'title', 'h': (title.split(':')[0] if s['n'] == 1 else s['title']), 'sub': pull_line(ch)} if i else {'t': 'quote', 'q': pull_line(ch), 'by': 'Jeff A. Parke \u00b7 The Cold Window'}
            scenes.append({'id': 's%02d%s' % (s['n'], chr(97 + i)), 'kicker': 'Slide %d' % s['n'] + (' \u00b7 continued' if i else ''),
                           'title': s['title'], 'v': v, 'src': srcs.match(say + ' ' + s['raw']) or FALLBACK, 'say': say})
        chapters.append({'id': 'c%02d' % s['n'], 'title': s['title'], 'scenes': scenes})

    prompts, pairs = qa_parse(qa_md)
    if pairs or prompts:
        qsc = []
        intro = ('Now, your questions. Use the Ask a question button on your screen at any time; every question comes to me, and I answer by email. '
                 'While you type, here are the questions people ask most often about tonight\u2019s topic, and how I answer them.')
        qsc.append({'id': 'qa00', 'kicker': 'Questions', 'title': 'Your questions, answered',
                    'v': {'t': 'checklist', 'items': [short(p, 95) for p in prompts[:5]] or [short(q, 95) for q, a in pairs[:5]]},
                    'src': '', 'say': intro})
        for i, (q, a) in enumerate(pairs[:8]):
            ans = ' '.join(clean(a))
            qsc.append({'id': 'qa%02d' % (i + 1), 'kicker': 'You asked', 'title': short(q, 110),
                        'v': {'t': 'quote', 'q': short(q, 150), 'by': 'A question from patients and care partners'},
                        'src': srcs.match(ans) or FALLBACK, 'say': q.rstrip('?') + '? ' + ans})
        chapters.append({'id': 'cqa', 'title': 'Your questions, answered', 'scenes': qsc})
    # closing screen
    chapters[-1]['scenes'][-1]['offer'] = True

    plan_txt = '\n'.join(l.rstrip() for l in re.sub(r'\*\*|__', '', plan_md).replace('- [ ]', '\u2610').split('\n')).strip()
    out = {'title': title, 'subtitle': meta.get('desc', ''), 'voice': 'am_michael', 'date': date, 'package': pkg_name,
           'learn': [[sl['title'], ''] for sl in slides if 3 <= sl['n'] and not re.search(r'action plan|closing|close', sl['title'], re.I)][:6],
           'actionPlan': plan_txt, 'planUrl': 'webinar/episodes/%s/plan.html' % date, 'sourcesUrl': 'webinar/episodes/%s/sources.html' % date,
           'chapters': chapters,
           'offer': {'enabled': True, 'href': 'https://payhip.com/b/c3HCL'}}
    od = os.path.join(EPS, date); os.makedirs(od, exist_ok=True)
    json.dump(out, open(os.path.join(od, 'script.json'), 'w'), ensure_ascii=False, indent=1)
    for name, md, label in (('plan.html', plan_md, 'Action plan'), ('sources.html', src_md, 'Sources')):
        body = markdown.markdown(md.replace('- [ ]', '- \u2610'), extensions=['sane_lists'])
        body = re.sub(r'(https?://[^\s<"]+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', re.sub(r'<a href="[^"]*">([^<]*)</a>', r'\1', body))
        open(os.path.join(od, name), 'w').write(PAGE.format(title=html.escape(label + ' \u00b7 ' + title), body=body))
    words = sum(len(sc['say'].split()) for c in chapters for sc in c['scenes'])
    return date, len(chapters), sum(len(c['scenes']) for c in chapters), words


PAGE = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex">
<style>body{{font:17px/1.6 Georgia,serif;color:#1a1f2b;max-width:760px;margin:0 auto;padding:28px 20px 60px}}h1{{font-size:28px;line-height:1.2}}h2{{font-size:20px;margin-top:28px;border-bottom:1px solid #ddd;padding-bottom:4px}}
a{{color:#1d6f66;word-break:break-word}}li{{margin:4px 0}}.bar{{display:flex;gap:10px;margin-bottom:18px;font:14px system-ui,sans-serif}}.bar a,.bar button{{border:1px solid #1d6f66;padding:6px 12px;border-radius:6px;background:#fff;color:#1d6f66;text-decoration:none;cursor:pointer}}
@media print{{.bar{{display:none}}}}</style></head><body><div class="bar"><a href="/webinar">\u2190 The Cold Window</a><button onclick="print()">Print</button></div>{body}</body></html>'''


def schedule_from(md):
    out = {}
    import datetime
    for m in re.finditer(r'^\*\*(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) (\w{3}) (\d{1,2}), (\d{4}) \u2014 (.+?)\*\*(?:\s*\*\(([^)]*)\)\*)?\s*\n(.+)$', md, flags=re.M):
        d = datetime.datetime.strptime('%s %s %s' % (m.group(1), m.group(2), m.group(3)), '%b %d %Y').date().isoformat()
        out[d] = {'title': m.group(4).strip(), 'desc': m.group(6).strip(), 'type': 'Holiday special' if m.group(5) else 'Regular'}
    return out


if __name__ == '__main__':
    md = open(sys.argv[1]).read()
    sched = schedule_from(md.split('# PART 2')[0])
    json.dump(sched, open(os.path.join(ROOT, '_data_src', 'package-schedule.json'), 'w'), indent=1, ensure_ascii=False)
    print('schedule entries', len(sched))
    for blk in re.split(r'^## SESSION PACKAGE: ', md, flags=re.M)[1:]:
        name = blk.split('\n', 1)[0].strip()
        print(*build(name, blk, sched))
