# Automatic dark theme (2026-12-15, John approved [pt424u] "Ok, go ahead but im going to bed so I'll review it tomorrow morning").
# Turns on by itself when the phone / OS / Chrome prefers dark: every rule sits inside @media (prefers-color-scheme: dark), and
# <meta name="color-scheme" content="light dark"> plus CSS "color-scheme: light dark" tell Chrome (incl. Chrome on Android) that the page
# has its own dark theme, so its forced darkening (Auto Dark Mode) leaves the site alone. No toggle, so the header stays clean.
# Staging only while DARK_THEME_LIVE = False in tools/build_preview.py (TTS_NO_DARK_THEME=1 builds staging without it).
#
# How: at build time the page's own <style> blocks are read and, for every colour declaration, a dark counterpart is written:
#   backgrounds: light surfaces -> warm dark surfaces, light tinted panels (badges, canon colours) -> dark tints of the same hue;
#                saturated accent fills (the orange buttons) stay as they are
#   text:        dark text -> light text of the same hue (neutral text becomes warm light grey)
#   borders:     light borders -> dark borders; saturated accent borders stay
#   focus outlines: dark outlines -> amber
# The generated rules keep the original selectors and media queries and use !important, so inline-free content classes, custom CSS and
# runtime-rendered markup (reader, search, quizzes, dialogs) are all covered. Light mode is untouched because nothing applies outside the
# dark media query. The same is done for the standalone creator page (preview/creator/index.html on staging).

import re, colorsys

def hex2rgb(h):
    h = h.lstrip('#')
    if len(h) in (3, 4): h = ''.join(c*2 for c in h)
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)), (int(h[6:8], 16)/255 if len(h) == 8 else 1.0)

def parse_color(tok):
    tok = tok.strip()
    if tok.lower() == 'white': return (255, 255, 255), 1.0
    if tok.lower() == 'black': return (0, 0, 0), 1.0
    if tok.startswith('#'):
        try: return hex2rgb(tok)
        except Exception: return None
    m = re.fullmatch(r'rgba?\((.*)\)', tok, re.S)
    if m:
        inner = re.sub(r'/\s*var\([^)]*\)', '', m.group(1).strip())
        parts = re.split(r'[\s,/]+', inner)
        try:
            rgb = tuple(int(round(float(p.rstrip('%')) * (2.55 if p.endswith('%') else 1))) for p in parts[:3])
            a = 1.0
            if len(parts) > 3:
                a = float(parts[3].rstrip('%')) / (100 if parts[3].endswith('%') else 1)
            return rgb, a
        except Exception: return None
    m = re.fullmatch(r'hsla?\((.*)\)', tok, re.S)
    if m:
        parts = re.split(r'[\s,/]+', m.group(1).strip())
        try:
            h = float(parts[0]); s_ = float(parts[1].rstrip('%'))/100; l = float(parts[2].rstrip('%'))/100
            rr, gg, bb = colorsys.hls_to_rgb(h/360, l, s_)
            a = 1.0
            if len(parts) > 3: a = float(parts[3].rstrip('%')) / (100 if parts[3].endswith('%') else 1)
            return (round(rr*255), round(gg*255), round(bb*255)), a
        except Exception: return None
    return None

COLOR_RE = re.compile(r'#[0-9a-fA-F]{3,8}\b|rgba?\((?:[^()]|\([^()]*\))*\)|hsla?\((?:[^()]|\([^()]*\))*\)|\bwhite\b|\bblack\b')

def lum(rgb):
    def f(c):
        c /= 255
        return c/12.92 if c <= 0.03928 else ((c+0.055)/1.055)**2.4
    r, g, b = rgb
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)

def hsl(rgb):
    r, g, b = [c/255 for c in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h, s, l

def from_hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return tuple(int(round(c*255)) for c in (r, g, b))

def fmt(rgb, a, var=None):
    if var: return 'rgb(%d %d %d / %s)' % (rgb + (var,))
    if a >= 0.999: return '#%02x%02x%02x' % rgb
    return 'rgba(%d,%d,%d,%s)' % (rgb + (('%g' % round(a, 3)),))

def chroma(rgb):
    return (max(rgb) - min(rgb)) / 255

def map_bg(rgb, a):
    L = lum(rgb); c = chroma(rgb)
    h, s, l = hsl(rgb)
    if c >= 0.25:
        if l < 0.70: return None        # saturated accent fills (orange buttons, amber) stay as they are
    elif L < 0.42: return None
    if c < 0.035:
        nl = 0.115 + (1 - l) * 0.55
        return from_hsl(0.08, 0.08, min(nl, 0.26)), a
    ns = min(0.45, max(0.22, s * 0.55))
    nl = 0.15 + (1 - l) * 0.35
    return from_hsl(h, ns, min(nl, 0.24)), a

def map_fg(rgb, a):
    L = lum(rgb); c = chroma(rgb)
    if L > 0.42: return None
    h, s, l = hsl(rgb)
    if c < 0.10:
        nl = 0.90 - l * 0.55
        return from_hsl(0.09, 0.10, max(0.66, min(nl, 0.93))), a
    ns = min(0.85, max(0.45, s * 0.9))
    nl = 0.76 - l * 0.18
    return from_hsl(h, ns, max(0.66, min(nl, 0.82))), a

def map_bd(rgb, a):
    L = lum(rgb); c = chroma(rgb)
    h, s, l = hsl(rgb)
    if c >= 0.25:
        if l < 0.62: return None        # saturated accent borders stay
    elif L < 0.30: return None
    if c < 0.035:
        return from_hsl(0.08, 0.06, 0.27 + (1 - l) * 0.3), a
    return from_hsl(h, min(0.5, s * 0.6), 0.36), a

def role_of(prop):
    p = prop.strip().lower()
    if p in ('background', 'background-color', 'background-image'): return 'bg'
    if p == 'color': return 'fg'
    if p.startswith('outline'): return 'ol'
    if p.startswith('border') or p in ('text-decoration-color', 'stroke'): return 'bd'
    if p == 'fill': return 'fg'
    if p.startswith('--'): return 'var'
    return None

def map_decl(prop, val):
    role = role_of(prop)
    if role is None: return None
    changed = False
    def rep(m):
        nonlocal changed
        pc = parse_color(m.group(0))
        if not pc: return m.group(0)
        vm = re.search(r'/\s*(var\([^)]*\))', m.group(0))
        var = vm.group(1) if vm else None
        rgb, a = pc
        out = None
        if role == 'bg':
            if 'url(' in val: return m.group(0)
            out = map_bg(rgb, a)
        elif role == 'fg': out = map_fg(rgb, a)
        elif role == 'bd': out = map_bd(rgb, a)
        elif role == 'ol':
            if lum(rgb) < 0.05 and chroma(rgb) < 0.1: out = ((247, 147, 26), a)
        elif role == 'var':
            n = prop.strip()
            if n in ('--bg-parchment', '--card-surface'): out = map_bg(rgb, a)
            elif n in ('--ink-primary', '--ink-muted'): out = map_fg(rgb, a)
            elif n == '--border-warm': out = map_bd(rgb, a)
            elif n == '--accent-amber': out = map_fg(rgb, a)
        if out is None: return m.group(0)
        changed = True
        return fmt(out[0], out[1], var)
    nv = COLOR_RE.sub(rep, val)
    return nv if changed else None

def split_decls(body):
    out, depth, cur = [], 0, ''
    for ch in body:
        if ch == '(': depth += 1
        if ch == ')': depth -= 1
        if ch == ';' and depth == 0:
            out.append(cur); cur = ''
        else: cur += ch
    if cur.strip(): out.append(cur)
    return out

def parse_blocks(css):
    n = len(css)
    def block(i, media):
        items = []
        buf = ''
        while i < n:
            ch = css[i]
            if ch == '}':
                return items, i + 1
            if ch == '{':
                head = buf.strip(); buf = ''
                if head.startswith('@'):
                    if head.startswith('@media') or head.startswith('@supports'):
                        inner, i = block(i + 1, media + [head])
                        items.extend(inner); continue
                    depth = 1; j = i + 1
                    while j < n and depth:
                        if css[j] == '{': depth += 1
                        elif css[j] == '}': depth -= 1
                        j += 1
                    items.append(('raw', media, head + css[i:j])); i = j; continue
                j = css.index('}', i)
                items.append(('rule', media, head, css[i+1:j])); i = j + 1; continue
            buf += ch; i += 1
        return items, i
    items, _ = block(0, [])
    return items

def generate(css_list):
    out = []
    for css in css_list:
        css = re.sub(r'</?style[^>]*>', '', css)
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
        for it in parse_blocks(css):
            if it[0] != 'rule': continue
            _, media, sel, body = it
            new = []
            for d in split_decls(body):
                if ':' not in d: continue
                prop, val = d.split(':', 1)
                v = val.replace('!important', '').strip()
                nv = map_decl(prop, v)
                if nv is not None:
                    new.append('%s: %s !important' % (prop.strip(), nv))
            if new:
                rule = '%s { %s; }' % (' '.join(sel.split()), '; '.join(new))
                out.append((tuple(media), rule))
    groups = {}; order = []
    for media, rule in out:
        if media not in groups: groups[media] = []; order.append(media)
        if rule not in groups[media]: groups[media].append(rule)
    lines = []
    for media in order:
        ind = ''
        for m in media:
            lines.append(ind + m + ' {'); ind += '  '
        for r in groups[media]: lines.append(ind + r)
        for m in media: ind = ind[:-2]; lines.append(ind + '}')
    return '\n'.join(lines)


OVERRIDES = """/* Dark text kept on the orange / gold accent fills */
.tts-cta-btn, .tts-cta-btn:hover, a.tts-cta-btn, a.tts-cta-btn:visited,
.fn-un-primary, .fn-upnext .fn-un-primary,
.tts-au-v[aria-pressed="true"], .tts-au-play,
.rdr-open, .rdr-open:hover, .era-nav-next, .era-nav-next .era-nav-kicker, .era-nav-next .era-nav-name,
.scr-go, .scr-open, .scr-btn-primary,
.rdr-done, .rdr-next, .rdr-book[aria-current="true"], .rdr-book.is-done[aria-current="true"]::before,
.csw-next, .lp-copy, .sai-btn-gold, .sai-t, .sai-model, .sai-jump,

.era-nav-next *, .tts-cta-btn *, .rdr-open *, .fn-un-primary * { color: #1c1917 !important; }
/* Welcome card: its very dark green text becomes a soft pale green instead of a bright mint */
.sw-welcome, .sw-welcome * { color: #d5e8de !important; }
.sw-welcome a { color: #a7d8c3 !important; }
/* Status buttons: "Reading now" keeps its dark label on amber (as in light mode) */
.status-btn.a11y-st-reading { color: #1c1917 !important; }
/* Search results: the orange "Read here" / "Show more" buttons keep their orange fill (the plain .scr-btn rule comes later) */
.scr-btn.scr-btn-primary, .scr-btn.scr-btn-primary:hover { background: #F7931A !important; color: #1c1917 !important; border-color: #c26a08 !important; }
.scr-btn.scr-btn-primary:hover { background: #e8850f !important; }
/* QR codes keep a white background so they stay scannable */
#ccQrDialog .cc-qr-img, #ccQrFull .qf-panel, #ccQrFull .qf-qr { background: #fff !important; }
#ccQrFull .qf-close { background: rgba(255,255,255,0.12) !important; }
img.cn-photo, .photo, .qf-photo { filter: brightness(0.88); }
"""

CREATOR_OVERRIDES = """.btn-start, .btn-start:hover { color: #1c1917 !important; }
img.photo { filter: brightness(0.88); }
"""

THEME_LIGHT = '#4A4A4A'   # the header colour, used by the creator page today
THEME_DARK = '#161311'

def _styles(s):
    return re.findall(r'<style[^>]*>(.*?)</style>', s, re.S)

def _block(css, overrides):
    body = generate([css])
    return ('<style id="ttsDarkTheme">\n/* Automatic dark theme (tools/dark_theme.py): only when the device prefers dark */\n'
            ':root { color-scheme: light dark; }\n@media (prefers-color-scheme: dark) {\n' + body + '\n' + overrides + '}\n</style>\n')

def _metas(theme_light):
    return ('<meta name="color-scheme" content="light dark" />\n'
            '  <meta name="theme-color" content="%s" media="(prefers-color-scheme: light)" />\n'
            '  <meta name="theme-color" content="%s" media="(prefers-color-scheme: dark)" />\n' % (theme_light, THEME_DARK))

def apply(s):
    assert 'ttsDarkTheme' not in s and 'name="color-scheme"' not in s
    css = '\n'.join(_styles(s))
    vp = '  <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
    assert s.count(vp) == 1
    s = s.replace(vp, vp + '  ' + _metas(THEME_LIGHT), 1)
    assert s.count('</head>') == 1
    s = s.replace('</head>', _block(css, OVERRIDES) + '</head>', 1)
    return s

def apply_creator(path):
    import os
    if not os.path.exists(path):
        return
    c = open(path, encoding='utf-8').read()
    if 'ttsDarkTheme' in c:
        return
    css = '\n'.join(_styles(c))
    old = '  <meta name="theme-color" content="#4A4A4A" />\n'
    assert c.count(old) == 1, 'creator theme-color meta not found'
    c = c.replace(old, '  ' + _metas(THEME_LIGHT), 1)
    assert c.count('</head>') == 1
    c = c.replace('</head>', _block(css, CREATOR_OVERRIDES) + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(c)
