#!/usr/bin/env python3
"""Builds the Cold Window webinar episodes from Jeff's master package (markdown).

  python3 _tools/build-episodes-from-package.py _data_src/cold-window-master-package.md

For every "## SESSION PACKAGE: YYYY-MM-DD-slug" section it writes
  webinar/episodes/YYYY-MM-DD/script.json   scenes for the player, narration verbatim, one voice per scene
  webinar/episodes/YYYY-MM-DD/plan.html     the attendee action plan (printable; emailed at the end)
  webinar/episodes/YYYY-MM-DD/sources.html  the session's source list
Voices: the woman's teaching voice (af_heart) and the male voice alongside (am_michael), switched on the
script's own speaker cues ([WOMAN], **MAN:**, [Male voice], LEAD/SECOND, VOICE 1/2 ...). Narration with no
cue is the teaching voice. On-screen text drives the slide graphic; source lines are shown on the slide.
"""
import datetime, html, json, os, re, sys
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPS = os.path.join(ROOT, 'webinar', 'episodes')
MAXW = 190
WOMAN, MAN = 'af_heart', 'am_michael'

SLIDE = re.compile(r'^#{1,4}\s*(?:\[[^\]]*\]\s*)?(?:\*\*)?Slide\s+(\d+)\s*(?:[\u2014\u2013:-]\s*(.+?))?\s*(?:\*\*)?\s*$', re.I)
QA_HEAD = re.compile(r'^#{1,4}\s*(?:\[[^\]]*\]\s*)?(.*\b(Q&A|Q & A|[Qq]uestions|[Aa]nswers|[Pp]rompts)\b.*)$')
EXP_HEAD = re.compile(r'^#{1,4}\s*Deep-dive expansions', re.I)
EXP_ITEM = re.compile(r'^\*\*After Slide (\d+)\s*[\u2014\u2013-]\s*(.+?)\.?\*\*\s*(.*)$')

LAB = r"(WOMAN'S VOICE|WOMAN/MAN|WOMAN|MALE VOICE|MALE|MAN|LEAD|SECOND|VOICE\s*[12]|Woman's voice|Woman narrator|Woman|Male voice|Male narrator|Male|Man)"
CUE_BR = re.compile(r"\**\[\s*" + LAB + r"\b[^\]]*\]\**\s*:?\s*", re.I)
CUE_CO = re.compile(r"^\s*(?:[-*]\s+)?\**_?" + LAB + r"(?:\s*\([^)]*\))?\s*\**\s*:\s*\**_?\s*", re.I)
META = re.compile(r"^\s*(?:[-*]\s+)?[*_]*(production notes?|host notes?|timing|word count|narration word count|format|voices?|voice key|voice cues|slides|running time|session|registration|register|how to use this script|note|presenter note|delivery note|stage direction|pause|music|cue|total narration|length)\b[^:]{0,40}:", re.I)
SRC = re.compile(r"^\s*(?:[-*]\s+)?[*_]*(sources?(?: line| on slide| on screen)?)\s*[*_]*\s*:\s*[*_]*\s*(.*)$", re.I)
SCREEN = re.compile(r"^\s*(?:[-*]\s+)?[*_]*(on[ -]screen(?: text)?|on slide|slide text|screen|visual|graphic)\s*[*_]*\s*:\s*[*_]*\s*(.*)$", re.I)
NARR_LABEL = re.compile(r"^\s*[*_]*(narration|script|say)(?:\s*\([^)]*\))?\s*[*_]*\s*:\s*[*_]*\s*", re.I)
DD = re.compile(r"^\s*\*\*\s*([^*]*(?:deep[- ]dive|segment)[^*]*?)\s*[.:]?\s*\*\*\s*[.:]?\s*", re.I)
QLAB = re.compile(r"^\s*(?:[-*]\s+)?[*_]*(?:Q\d*|Question|Prompt|Moderator prompt\s*\d*)(?:\s*\([^)]*\))?\s*[*_]*\s*[:.]\s*[*_]*\s*", re.I)
ALAB = re.compile(r"^\s*(?:[-*]\s+)?[*_]*(?:A|Answer|Ready answer)(?:\s*\(([^)]*)\))?\s*[*_]*\s*[:.]\s*[*_]*\s*", re.I)


def vmap(label):
    l = label.lower().replace(' ', '')
    if l.startswith('woman') or l in ('lead', 'voice1'): return WOMAN
    if l.startswith('man') or l.startswith('male') or l in ('second', 'voice2'): return MAN
    return None


def strip_timing(title):
    title = re.sub(r'\s*[\[(][^\])]*\d+:\d\d[^\])]*[\])].*$', '', title or '').strip()
    return re.sub(r'^(Title)\s*:\s*', '', title, flags=re.I).strip(' *') or 'Title'


JUNK = re.compile(r"sources\.md|slides\.pdf|\bEnd of script\b|word count|fill the hour|Composite story on Slide|^[*_]*Ready answers?[*_]*:?[*_]*$|session report|End of session|follow the narration|^\[[^\]]*$", re.I)
TIMEPFX = re.compile(r"^[*_\s]*\[?\(?\s*\d{1,2}:\d\d(?:\s*[\u2013\u2014-]\s*\d{1,2}:\d\d)?\s*\]?\)?[*_]*\s*(?:[\u00b7\u2022|-]\s*)?")


def tidy(text):
    t = re.sub(r'\[\s*\d{1,2}:\d\d[^\]]*\]', '', text)
    t = re.sub(r'\*?\[(?=[^\]]*[A-Za-z])[^\]]*\]\*?', '', t)
    t = re.sub(r'^\s*(?:[-*\u2022]|\d+[.)])\s+', '', t)
    t = t.replace('**', '').replace('__', '')
    t = re.sub(r'(?<![\w*])\*(?!\s)([^*\n]+?)\*(?!\w)', r'\1', t)
    t = re.sub(r'(?<![\w_])_(?!\s)([^_\n]+?)_(?!\w)', r'\1', t)
    t = re.sub(r'`([^`]*)`', r'\1', t)
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) > 2 and t[0] in '"\u201c' and t[-1] in '"\u201d' and t.count('"') + t.count('\u201c') + t.count('\u201d') == 2:
        t = t[1:-1].strip()
    return t


def parse_block(raw, voice):
    """Returns (segments [(voice, [paragraphs])], screen_items, source_lines, voice_after)."""
    segs, screen, srcs = [], [], []
    para, mode = [], None
    cur = [voice]

    def flush_para():
        nonlocal para
        if para:
            txt = tidy(' '.join(para))
            if txt and re.search(r'[A-Za-z]', txt):
                if segs and segs[-1][0] == cur[0]: segs[-1][1].append(txt)
                else: segs.append((cur[0], [txt]))
        para = []

    for line in raw.split('\n'):
        s = line.strip()
        s = re.sub(r'^>\s?', '', s)
        if not s or re.fullmatch(r'-{3,}|\*{3,}', s):
            flush_para()
            if mode == 'screen' and screen: mode = None
            continue
        if s.startswith('#'): flush_para(); mode = None; cur[0] = WOMAN; continue
        dd = DD.match(s)
        if dd:
            flush_para(); lab = dd.group(1).lower(); s = s[dd.end():]
            cur[0] = MAN if re.search(r'\bmale\b|\bman\b|second voice', lab) else WOMAN
        if META.match(s) and not CUE_CO.match(s): flush_para(); mode = None; continue
        if JUNK.search(s): flush_para(); continue
        s2 = TIMEPFX.sub('', s)
        if s2 != s:
            s = s2
            if not s: continue
        lone = re.fullmatch(r"[*_\[]*" + LAB + r"(?:\s*[\u2014(-][^\]\n]*)?[\]*_]*\s*:?[*_]*", s, re.I)
        if lone:
            flush_para(); cur[0] = vmap(lone.group(1)) or cur[0]; continue
        m = SRC.match(s)
        if m:
            flush_para(); mode = 'src'
            if m.group(2).strip(): srcs.append(tidy(m.group(2)))
            continue
        m = SCREEN.match(s)
        if m:
            flush_para(); mode = 'screen'
            if m.group(2).strip(): screen.append(tidy(m.group(2)))
            continue
        if mode == 'src' and re.match(r'^\s*[-*\u2022]\s+', s): srcs.append(tidy(s)); continue
        if mode == 'screen' and (re.match(r'^\s*(?:[-*\u2022]|\d+[.)])\s+', s) or not para):
            if not CUE_CO.match(s) and not CUE_BR.match(s):
                screen.append(tidy(s)); continue
        mode = None
        if re.fullmatch(r'[*_]*\(?\s*(pause|beat|silence)[^)]*\)?[*_]*', s, re.I): continue
        s = NARR_LABEL.sub('', s)
        q = QLAB.match(s)
        if q: flush_para(); s = s[q.end():]
        a = ALAB.match(s)
        if a:
            flush_para(); s = s[a.end():]
            if a.group(1):
                vv = vmap(a.group(1).split()[0])
                if vv: cur[0] = vv
        c = CUE_CO.match(s)
        if c:
            flush_para(); cur[0] = vmap(c.group(1)) or cur[0]; s = s[c.end():]
        pieces = CUE_BR.split(s)
        if len(pieces) > 1:
            if pieces[0].strip(): para.append(pieces[0])
            for i in range(1, len(pieces), 2):
                flush_para(); cur[0] = vmap(pieces[i]) or cur[0]
                if pieces[i + 1].strip(): para.append(pieces[i + 1])
            continue
        if s.strip(): para.append(s)
    flush_para()
    return segs, screen, srcs, cur[0]


def sentences(p):
    return [s.strip() for s in re.split(r'(?<=[.?!])\s+(?=[A-Z"\u201c])', p) if s.strip()]


def short(s, n=120):
    s = re.sub(r'\s+', ' ', s or '').strip()
    return s if len(s) <= n else s[:n - 1].rsplit(' ', 1)[0].rstrip(',;:') + '\u2026'


NUM = re.compile(r'(\$)?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*(%|percent|\u00d7| times)?')


def stat_from(b, cap=None):
    m = NUM.search(b)
    if not m: return None
    if re.search(r'(Status|Slide|Policy|Part|Section|Table|Form|Grade|Tier|Region|CFR|\u00a7|Rule|Stage|Type|Phase|Level)\s*$', b[:m.start()], re.I): return None
    raw = m.group(2).replace(',', '')
    try: n = float(raw)
    except ValueError: return None
    if 1900 <= n <= 2100 and not m.group(3): return None
    suf = {'%': '%', 'percent': '%', '\u00d7': '\u00d7', ' times': '\u00d7'}.get(m.group(3) or '', '')
    v = {'t': 'stat', 'n': n, 'suf': suf, 'cap': short(cap or b, 130)}
    if '.' in raw: v['dec'] = len(raw.split('.')[1])
    if m.group(1): v['pre'] = '$'
    return v


def pull_line(paras, avoid=()):
    cands = [s for p in paras for s in sentences(p) if 6 <= len(s.split()) <= 22 and not s.endswith('?') and s not in avoid]
    good = [s for s in cands if not re.match(r'^(That|This|It|They|These|Those|He|She|And|But|So|Now|Here|There)\b', s)]
    pick = sorted(good or cands, key=lambda s: (abs(len(s.split()) - 12), cands.index(s)))
    return short(pick[0], 160) if pick else short(paras[0], 160)


def visual(n, title, screen, raw, session_title, date_label, agenda):
    items = [x for x in screen if x and not re.match(r'^(the cold window|cold ischemia foundation)\b', x, re.I)]
    if n == 1:
        st = session_title.split(':')
        return {'t': 'title', 'h': st[0], 'sub': (st[1].strip() + ' \u00b7 ' if len(st) > 1 else '') + date_label}
    if len(items) >= 2:
        if len(items) == 2 and any(re.search(r'\d', i) for i in items):
            for i in items:
                v = stat_from(i, ' \u00b7 '.join(items))
                if v: return v
        return {'t': 'checklist', 'items': [short(i, 95) for i in items[:7]]}
    if len(items) == 1:
        parts = [p.strip() for p in re.split(r'\s+[\u00b7|/]\s+|;\s+', items[0]) if p.strip()]
        if len(parts) >= 3: return {'t': 'checklist', 'items': [short(p, 95) for p in parts[:7]]}
        v = stat_from(items[0]) if re.search(r'\d', items[0]) else None
        if v: return v
        return {'t': 'quote', 'q': short(items[0], 160), 'by': 'The Cold Window \u00b7 Cold Ischemia Foundation'}
    if re.search(r'agenda|tonight|road|how tonight works|map of', title, re.I) and n <= 3 and agenda:
        return {'t': 'checklist', 'items': agenda[:6]}
    bs = [re.sub(r'\s+', ' ', b).strip(' .:;,') for b in re.findall(r'\*\*(.+?)\*\*', raw, flags=re.S)]
    bs = [b for b in bs if 2 <= len(b.split()) <= 18 and not CUE_CO.match(b + ':') and not re.match(LAB + r'\b', b, re.I)]
    for b in bs:
        if re.search(r'\d', b):
            v = stat_from(b)
            if v: return v
    if len(bs) >= 3: return {'t': 'checklist', 'items': [short(b, 95) for b in bs[:6]]}
    return None


STOP = {'The', 'And', 'For', 'With', 'From', 'United', 'States', 'National', 'American', 'Journal', 'Policy', 'Policies', 'Kidney', 'Transplant', 'Transplantation',
        'Patient', 'Patients', 'Health', 'Medical', 'Center', 'Centers', 'Program', 'Programs', 'Services', 'Medicare', 'Medicaid', 'Organ', 'Federal', 'Report', 'Annual',
        'Their', 'There', 'These', 'Those', 'Which', 'Where', 'Every', 'About', 'Under', 'After', 'Before', 'Public', 'Final', 'Study', 'Review', 'Rules', 'Section'}
COMMON = {'100', '2024', '2025', '2026', '2027', '1000'}
FALLBACK = 'Full source list for this session: Sources link on the closing screen'


class Sources:
    def __init__(self, md):
        self.items = []
        entries, cur = [], None
        for line in md.split('\n'):
            if re.match(r'^\s*\d+\.\s+\S', line) or re.match(r'^\s*[-*]\s+\S', line):
                cur = [line]; entries.append(cur)
            elif line.startswith('#') or not line.strip():
                if line.startswith('#'): cur = None
            elif cur is not None:
                cur.append(line)
        for e in entries:
            txt = re.sub(r'^\s*(?:\d+\.|[-*])\s+(?:(?:Source|Sources|Study|Report)\s*:\s*)?', '', '\n'.join(e)).strip()
            bm = re.match(r'\*\*(.+?)\*\*', txt)
            title = bm.group(1) if bm else re.split(r'(?<=[a-z0-9)\]])\.\s', re.sub(r'\*', '', txt), maxsplit=1)[0]
            title = re.sub(r'https?://\S+', '', title).strip(' .\u2014-')
            if len(title) < 8: continue
            keys = set(re.findall(r'\b([A-Z][a-zA-Z\'\-]{2,})(?:,?\s+[A-Z]\.?\s?[A-Z]?\.?(?=[\s,(])|\s+et al)', txt[:300]))
            keys |= set(re.findall(r'\*([^*]{4,60})\*', txt))
            keys |= set(re.findall(r'Policy\s+\d+(?:\.\d+)*(?:\.[A-Z])?', txt))
            keys |= set(re.findall(r'\b\d+ CFR [\d.]+\b', txt))
            keys = {k for k in keys if k not in STOP}
            nums = {n for n in re.findall(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])', txt) if (len(n.replace(',', '')) >= 3 or '.' in n) and n not in COMMON}
            names = {w for w in re.findall(r'\b[A-Z][a-z]{4,}\b', txt) if w not in STOP}
            self.items.append((title, keys, nums, names))

    def match(self, text, limit=2):
        scored = []
        tn = set(re.findall(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])', text))
        tw = set(re.findall(r'\b[A-Z][a-z]{4,}\b', text))
        for i, (title, keys, nums, names) in enumerate(self.items):
            sc = 3 * sum(1 for k in keys if re.search(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', text))
            sc += 2 * len(nums & tn) + len(names & tw)
            if sc >= 3: scored.append((-sc, i, short(re.sub(r'\s+', ' ', title), 90)))
        return '; '.join(t for _, _, t in sorted(scored)[:limit])


def cut(block, start_prefix, end_prefixes):
    lines = block.split('\n'); i = next((k for k, l in enumerate(lines) if l.startswith(start_prefix)), None)
    if i is None: return ''
    j = next((k for k in range(i + 1, len(lines)) if any(lines[k].startswith(e) for e in end_prefixes)), len(lines))
    return '\n'.join(lines[i + 1:j])


def build(pkg_name, block, schedule):
    date = pkg_name[:10]
    script_md = cut(block, '### PRESENTER SCRIPT', ['### ATTENDEE ACTION PLAN'])
    plan_md = cut(block, '### ATTENDEE ACTION PLAN', ['### SOURCES'])
    src_md = cut(block, '### SOURCES', ['## SESSION PACKAGE'])
    meta = schedule.get(date, {})
    title = meta.get('title') or pkg_name
    d = datetime.date.fromisoformat(date)
    date_label = d.strftime('%A, %B ') + str(d.day) + d.strftime(', %Y') + ' \u00b7 8 PM Eastern'
    srcs = Sources(src_md)

    slides, qa_raw, exp, cur, mode = [], '', {}, None, 'pre'
    for line in script_md.split('\n'):
        m = SLIDE.match(line.strip())
        if m:
            cur = {'n': int(m.group(1)), 'title': strip_timing(m.group(2)), 'raw': ''}; slides.append(cur); mode = 'slide'; continue
        if EXP_HEAD.match(line): mode = 'exp'; continue
        if line.startswith('#') and mode in ('slide', 'qa', 'exp') and QA_HEAD.match(line) and not re.search(r'\bslide\b', line, re.I):
            mode = 'qa'; continue
        if mode == 'slide': cur['raw'] += line + '\n'
        elif mode == 'qa': qa_raw += line + '\n'
        elif mode == 'exp':
            em = EXP_ITEM.match(line.strip())
            if em: exp[int(em.group(1))] = exp.get(int(em.group(1)), '') + '\n\n' + em.group(3)
            elif line.strip() and exp: exp[max(exp)] += '\n' + line
    for s in slides:
        if s['n'] in exp: s['raw'] += '\n\n' + exp[s['n']]

    agenda = [s['title'] for s in slides if s['n'] >= 3 and not re.search(r'action plan|closing|close|questions|agenda|q&a', s['title'], re.I)]
    if len(agenda) > 6:
        step = len(agenda) / 6; agenda = [agenda[int(i * step)] for i in range(6)]

    chapters, voice = [], WOMAN

    def scenes_for(prefix, kicker, stitle, segs, v0, srcline, raw, first_title=None):
        out, chunks = [], []
        for vv, paras in segs:
            buf = []
            for p in paras:
                if buf and sum(len(x.split()) for x in buf) + len(p.split()) > MAXW:
                    chunks.append((vv, buf)); buf = []
                buf.append(p)
            if buf: chunks.append((vv, buf))
        for i, (vv, ch) in enumerate(chunks):
            say = ' '.join(ch)
            if i == 0 and v0: v = v0
            elif i == 0: v = {'t': 'quote', 'q': pull_line(ch), 'by': 'The Cold Window \u00b7 Cold Ischemia Foundation'}
            else: v = {'t': 'title', 'h': first_title or stitle, 'sub': pull_line(ch)}
            out.append({'id': '%s%s' % (prefix, chr(97 + i) if i < 26 else 'z%d' % i), 'kicker': kicker + (' \u00b7 continued' if i else ''),
                        'title': stitle, 'v': v, 'voice': vv,
                        'src': srcline or srcs.match(say + ' ' + raw) or FALLBACK, 'say': say})
        return out

    for s in slides:
        segs, screen, sl, voice = parse_block(s['raw'], WOMAN)
        if not segs: continue
        v0 = visual(s['n'], s['title'], screen, s['raw'], title, date_label, agenda)
        srcline = short('; '.join(dict.fromkeys(x for x in sl if x and not re.match(r'^cold ischemia foundation', x, re.I))), 220)
        sc = scenes_for('s%02d' % s['n'], 'Slide %d' % s['n'], s['title'], segs, v0, srcline, s['raw'], title.split(':')[0] if s['n'] == 1 else None)
        if sc: chapters.append({'id': 'c%02d' % s['n'], 'title': s['title'], 'scenes': sc})

    if qa_raw.strip():
        segs, screen, sl, voice = parse_block(qa_raw, voice)
        if segs:
            intro = ('Now, your questions. Use the Ask a question button on your screen at any time; every question goes to the Foundation, '
                     'and you will get an answer by email. While you type, here are the questions people ask most often about tonight\u2019s topic.')
            segs = [(WOMAN, [intro])] + segs
            qv = {'t': 'checklist', 'items': [short(x, 95) for x in screen[:5]]} if len(screen) >= 2 else {'t': 'title', 'h': 'Your questions, answered', 'sub': 'Use the Ask a question button at any time'}
            sc = scenes_for('qa', 'Questions', 'Your questions, answered', segs, qv, '', qa_raw)
            chapters.append({'id': 'cqa', 'title': 'Your questions, answered', 'scenes': sc})
    if not chapters:
        raise SystemExit('No narration found for ' + pkg_name)
    chapters[-1]['scenes'][-1]['offer'] = True

    plan_txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(l.rstrip() for l in re.sub(r'\*\*|__', '', plan_md).replace('- [ ]', '\u2610').split('\n'))).strip()
    plan_txt = re.sub(r'^#+\s*', '', plan_txt, flags=re.M)
    out = {'title': title, 'subtitle': meta.get('desc', ''), 'voice': WOMAN, 'date': date, 'package': pkg_name,
           'learn': [[sl['title'], ''] for sl in slides if 3 <= sl['n'] and not re.search(r'action plan|closing|close|q&a', sl['title'], re.I)][:6],
           'actionPlan': plan_txt, 'planUrl': 'webinar/episodes/%s/plan.html' % date, 'sourcesUrl': 'webinar/episodes/%s/sources.html' % date,
           'chapters': chapters, 'offer': {'enabled': True, 'href': 'https://payhip.com/b/c3HCL'}}
    od = os.path.join(EPS, date); os.makedirs(od, exist_ok=True)
    json.dump(out, open(os.path.join(od, 'script.json'), 'w'), ensure_ascii=False, indent=1)
    for name, md, label in (('plan.html', plan_md, 'Action plan'), ('sources.html', src_md, 'Sources')):
        body = markdown.markdown(md.replace('- [ ]', '- \u2610'), extensions=['sane_lists'])
        body = re.sub(r'<a href="[^"]*">([^<]*)</a>', r'\1', body)
        body = re.sub(r'(?<![">])(https?://[^\s<"]+?)([.,;)]?)(?=[\s<])', r'<a href="\1" target="_blank" rel="noopener">\1</a>\2', body)
        body = body.replace('href="https://www.coldischemia.foundation/webinar"', 'href="https://www.coldischemia.foundation/webinar.html"')
        open(os.path.join(od, name), 'w').write(PAGE.format(title=html.escape(label + ' \u00b7 ' + title), body=body))
    sc_all = [x for c in chapters for x in c['scenes']]
    words = sum(len(x['say'].split()) for x in sc_all)
    wv = sum(len(x['say'].split()) for x in sc_all if x['voice'] == WOMAN)
    return date, len(slides), len(sc_all), words, '%d%%w' % (100 * wv / max(1, words))


PAGE = '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex">
<style>body{{font:17px/1.6 Georgia,serif;color:#1a1f2b;max-width:760px;margin:0 auto;padding:28px 20px 60px}}h1{{font-size:28px;line-height:1.2}}h2{{font-size:20px;margin-top:28px;border-bottom:1px solid #ddd;padding-bottom:4px}}
a{{color:#1d6f66;word-break:break-word}}li{{margin:4px 0}}.bar{{display:flex;gap:10px;margin-bottom:18px;font:14px system-ui,sans-serif}}.bar a,.bar button{{border:1px solid #1d6f66;padding:6px 12px;border-radius:6px;background:#fff;color:#1d6f66;text-decoration:none;cursor:pointer}}
@media print{{.bar{{display:none}}}}</style></head><body><div class="bar"><a href="/webinar.html">\u2190 The Cold Window</a><button onclick="print()">Print</button></div>{body}</body></html>'''


def schedule_from(md):
    out = {}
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
