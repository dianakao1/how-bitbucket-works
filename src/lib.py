import math, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
SH = 4; S = 1 << SH

BG = (13, 22, 38); PANEL = (22, 34, 56); PANEL2 = (30, 46, 74); LINE = (44, 62, 94)
TERMBG = (7, 11, 19)
BLUE = (38, 132, 255); TEAL = (54, 210, 180); ORANGE = (255, 153, 51); PINK = (240, 96, 140)
PURPLE = (150, 118, 255); YELLOW = (255, 205, 80); GREEN = (80, 215, 120); RED = (240, 78, 88)
TEXT = (236, 241, 249); MUTED = (140, 156, 184); DARK = (10, 16, 28); WHITE = (255, 255, 255)

FONTS = {
    'r': '/usr/share/fonts/opentype/inter/Inter-Regular.otf',
    'm': '/usr/share/fonts/opentype/inter/Inter-Medium.otf',
    'sb': '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',
    'b': '/usr/share/fonts/opentype/inter/Inter-Bold.otf',
    'xb': '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',
    'mono': '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
    'monob': '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',
    'sym': '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
}

@functools.lru_cache(None)
def F(name, size):
    return ImageFont.truetype(FONTS[name], size)

def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def lerp(a, b, p): return a + (b - a) * p
def mix(c1, c2, t):
    t = clamp(t)
    return (int(c1[0] + (c2[0] - c1[0]) * t), int(c1[1] + (c2[1] - c1[1]) * t), int(c1[2] + (c2[2] - c1[2]) * t))

def make_base():
    a = np.zeros((H, W, 3), np.uint8); a[:] = BG
    for y in range(30, H, 40):
        for x in range(30, W, 40):
            a[y, x] = (24, 36, 58)
    return a
BASE = make_base()

class Cv:
    def __init__(s, base=None):
        s.a = (BASE if base is None else base).copy(); s.im = None; s.d = None
    def A(s):
        if s.im is not None:
            s.a = np.array(s.im); s.im = None; s.d = None
        return s.a
    def D(s):
        if s.im is None:
            s.im = Image.fromarray(s.a); s.d = ImageDraw.Draw(s.im)
        return s.d

def P(v): return int(round(v * S))

def circle(c, x, y, r, col, th=-1):
    if r <= 0: return
    cv2.circle(c.A(), (P(x), P(y)), P(r), col, int(th), cv2.LINE_AA, SH)

def line(c, x0, y0, x1, y1, col, w=3):
    cv2.line(c.A(), (P(x0), P(y0)), (P(x1), P(y1)), col, int(w), cv2.LINE_AA, SH)

def poly(c, pts, col):
    cv2.fillPoly(c.A(), [np.array([[P(x), P(y)] for x, y in pts], np.int32)], col, cv2.LINE_AA, SH)

def polyline(c, pts, col, w=3, closed=False):
    if len(pts) < 2: return
    cv2.polylines(c.A(), [np.array([[P(x), P(y)] for x, y in pts], np.int32)], closed, col, int(w), cv2.LINE_AA, SH)

def rr_pts(x0, y0, x1, y1, r):
    r = max(0.5, min(r, (x1 - x0) / 2, (y1 - y0) / 2)); pts = []
    for cx, cy, a0 in [(x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)]:
        for k in range(9):
            a = math.radians(a0 + k * 90 / 8); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def rrect(c, x0, y0, x1, y1, r, fill=None, outline=None, w=2):
    if x1 - x0 < 1 or y1 - y0 < 1: return
    p = rr_pts(x0, y0, x1, y1, r)
    if fill is not None: poly(c, p, fill)
    if outline is not None: polyline(c, p, outline, w, True)

def text(c, x, y, s, font, col, anchor='la'):
    c.D().text((x, y), s, font=font, fill=col, anchor=anchor)

def tw(s, font): return font.getlength(s)

def bez(p0, p1, p2, p3, n=40, upto=1.0):
    pts = []
    for i in range(n + 1):
        u = upto * i / n; v = 1 - u
        pts.append((v**3*p0[0] + 3*v*v*u*p1[0] + 3*v*u*u*p2[0] + u**3*p3[0],
                    v**3*p0[1] + 3*v*v*u*p1[1] + 3*v*u*u*p2[1] + u**3*p3[1]))
    return pts

def qpt(p0, pc, p1, u):
    v = 1 - u
    return (v*v*p0[0] + 2*v*u*pc[0] + u*u*p1[0], v*v*p0[1] + 2*v*u*pc[1] + u*u*p1[1])

def arrowhead(c, x, y, ang, col, size=16):
    ux, uy = math.cos(ang), math.sin(ang); px, py = -uy, ux
    poly(c, [(x + ux * 2, y + uy * 2), (x - ux * size + px * size * 0.55, y - uy * size + py * size * 0.55),
             (x - ux * size - px * size * 0.55, y - uy * size - py * size * 0.55)], col)

def arrow(c, x0, y0, x1, y1, col, w=4, head=16, p=1.0):
    if p <= 0.01: return
    xe, ye = lerp(x0, x1, p), lerp(y0, y1, p); ang = math.atan2(ye - y0, xe - x0)
    line(c, x0, y0, xe - math.cos(ang) * head * 0.7, ye - math.sin(ang) * head * 0.7, col, w)
    arrowhead(c, xe, ye, ang, col, head)

def curve_arrow(c, pts, col, w=4, head=16, p=1.0, dotted=False):
    n = max(2, int(len(pts) * p))
    sub = pts[:n]
    if len(sub) < 2: return
    ang = math.atan2(sub[-1][1] - sub[-2][1], sub[-1][0] - sub[-2][0])
    if dotted:
        acc = 0
        for i in range(1, len(sub)):
            d = math.dist(sub[i], sub[i - 1]); acc += d
            if acc >= 14: circle(c, sub[i][0], sub[i][1], w * 0.6, col); acc = 0
    else:
        end = (sub[-1][0] - math.cos(ang) * head * 0.7, sub[-1][1] - math.sin(ang) * head * 0.7)
        polyline(c, sub[:-1] + [end], col, w)
    arrowhead(c, sub[-1][0], sub[-1][1], ang, col, head)

# ---------- rich text ----------
@functools.lru_cache(4096)
def wrap(s, fr, fm, maxw):
    toks = []
    for i, part in enumerate(s.split('`')):
        if i % 2: toks.append((part, True))
        else:
            for wd in part.split(' '):
                if wd: toks.append((wd, False))
    sp = fr.getlength(' '); lines = []; cur = []; curw = 0
    for txt, code in toks:
        w = (fm if code else fr).getlength(txt)
        if cur and curw + sp + w > maxw:
            lines.append(tuple(cur)); cur = []; curw = 0
        curw += (sp if cur else 0) + w; cur.append((txt, code))
    if cur: lines.append(tuple(cur))
    return tuple(lines)

def draw_rich(c, x, y, ln, fr, fm, col, ccol):
    sp = fr.getlength(' ')
    for txt, code in ln:
        f = fm if code else fr
        text(c, x, y, txt, f, ccol if code else col, 'ls'); x += f.getlength(txt) + sp

def rich_block(c, x, y, s, size, maxw, col, ccol, lh=1.38):
    fr = F('r', size); fm = F('mono', size - 2)
    for ln in wrap(s, fr, fm, maxw):
        draw_rich(c, x, y, ln, fr, fm, col, ccol); y += size * lh
    return y

# ---------- components ----------
def header(c, t, num, title, sub):
    a = eo(prog(t, 0.05, 0.6)); dx = (1 - a) * -30
    rrect(c, 80 + dx, 62, 80 + dx + 66, 104, 21, fill=mix(BG, BLUE, a))
    text(c, 113 + dx, 84, num, F('b', 22), mix(BG, WHITE, a), 'mm')
    text(c, 168 + dx, 84, title, F('xb', 50), mix(BG, TEXT, a), 'lm')
    a2 = eo(prog(t, 0.3, 0.9))
    text(c, 170 + dx, 140, sub, F('r', 27), mix(BG, MUTED, a2), 'lm')

def cloud_icon(c, cx, cy, col, s=1.0):
    circle(c, cx - 14 * s, cy + 3 * s, 11 * s, col); circle(c, cx + 1 * s, cy - 5 * s, 15 * s, col)
    circle(c, cx + 15 * s, cy + 4 * s, 10 * s, col); rrect(c, cx - 25 * s, cy + 2 * s, cx + 25 * s, cy + 14 * s, 6 * s, fill=col)

def laptop_icon(c, cx, cy, col, inner, s=1.0):
    rrect(c, cx - 22 * s, cy - 15 * s, cx + 22 * s, cy + 11 * s, 4 * s, fill=col)
    rrect(c, cx - 18 * s, cy - 11 * s, cx + 18 * s, cy + 7 * s, 2 * s, fill=inner)
    poly(c, [(cx - 29 * s, cy + 13 * s), (cx + 29 * s, cy + 13 * s), (cx + 25 * s, cy + 19 * s), (cx - 25 * s, cy + 19 * s)], col)

def panel(c, box, a, title=None, sub=None, icon=None, accent=BLUE, fill=PANEL):
    if a <= 0: return
    x0, y0, x1, y1 = box
    rrect(c, x0, y0, x1, y1, 22, fill=mix(BG, fill, a), outline=mix(BG, LINE, a), w=2)
    f = mix(BG, fill, a); tx = x0 + 30
    if icon == 'cloud': cloud_icon(c, x0 + 52, y0 + 48, mix(f, accent, a), 0.9); tx = x0 + 92
    if icon == 'laptop': laptop_icon(c, x0 + 52, y0 + 48, mix(f, accent, a), f, 0.9); tx = x0 + 92
    if title:
        text(c, tx, y0 + 50, title, F('b', 30), mix(f, TEXT, a), 'lm')
        if sub: text(c, tx + tw(title, F('b', 30)) + 16, y0 + 52, sub, F('r', 22), mix(f, MUTED, a), 'lm')

def node(c, x, y, col, a=1.0, bg=PANEL, r=20, label=None, msg=None, ghost=False, sc=1.0):
    if a <= 0: return
    rr = r * sc
    if ghost:
        circle(c, x, y, rr, mix(bg, col, a), 3)
    else:
        circle(c, x, y, rr + 7, mix(bg, col, a * 0.18))
        circle(c, x, y, rr, mix(bg, col, a)); circle(c, x, y, rr * 0.42, bg)
    if label: text(c, x, y + r + 14, label, F('mono', 18), mix(bg, MUTED, a), 'ma')
    if msg: text(c, x, y + r + 40, msg, F('r', 18), mix(bg, MUTED, a * 0.85), 'ma')

def tag(c, x, y, s, col, a=1.0, bg=PANEL, tcol=WHITE, size=20):
    if a <= 0: return
    f = F('sb', size); w = tw(s, f) + 26; h = size + 14
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 9, fill=mix(bg, col, a))
    text(c, x, y + 1, s, f, mix(mix(bg, col, a), tcol, a), 'mm')
    return w

def edge(c, x0, y0, x1, y1, col, w=5, p=1.0):
    if p <= 0: return
    if abs(y0 - y1) < 1:
        line(c, x0, y0, lerp(x0, x1, p), y1, col, w)
    else:
        mx = (x0 + x1) / 2
        polyline(c, bez((x0, y0), (mx, y0), (mx, y1), (x1, y1), 40, p), col, w)

def chip(c, x, y, s, col, a=1.0, bg=PANEL, tcol=DARK, size=20, mono=True):
    if a <= 0: return
    f = F('monob' if mono else 'sb', size); w = tw(s, f) + 28; h = size + 18
    rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10, fill=mix(bg, col, a))
    text(c, x, y + 1, s, f, mix(mix(bg, col, a), tcol, a), 'mm')

def avatar(c, x, y, letter, col, a=1.0, bg=PANEL, r=22):
    if a <= 0: return
    circle(c, x, y, r, mix(bg, col, a)); text(c, x, y + 1, letter, F('b', int(r * 0.95)), mix(bg, WHITE, a), 'mm')

# ---------- terminal ----------
CPS = 26
class TS:
    def __init__(s, t0=0.8): s.t = t0; s.L = []
    def cmd(s, txt, after=0.5):
        s.L.append((s.t, 'cmd', txt, None)); end = s.t + len(txt) / CPS; s.t = end + after; return end
    def out(s, txt, after=0.22, col=None):
        s.L.append((s.t, 'out', txt, col)); s.t += after; return s.t
    def com(s, txt, after=0.5):
        s.L.append((s.t, 'com', txt, None)); s.t += after; return s.t
    def gap(s, d): s.t += d; return s.t

def terminal(c, box, t, ts, a=1.0, fs=23, title='bash — ~/projects/website'):
    if a <= 0: return
    x0, y0, x1, y1 = box
    rrect(c, x0, y0, x1, y1, 18, fill=mix(BG, TERMBG, a), outline=mix(BG, LINE, a))
    for i, col in enumerate([RED, YELLOW, GREEN]): circle(c, x0 + 28 + i * 22, y0 + 26, 7, mix(TERMBG, col, a * 0.9))
    text(c, (x0 + x1) / 2, y0 + 27, title, F('r', 17), mix(TERMBG, MUTED, a), 'mm')
    lh = fs * 1.48; maxl = int((y1 - y0 - 62) / lh)
    vis = [l for l in ts.L if t >= l[0]][-maxl:]
    fm = F('mono', fs); fb = F('monob', fs); y = y0 + 58 + fs
    pw = tw('$ ', fb); blink = (t * 2) % 2 < 1.2
    for i, (t0, kind, s, col) in enumerate(vis):
        last = i == len(vis) - 1
        if kind == 'cmd':
            n = int((t - t0) * CPS); sh = s[:n]
            text(c, x0 + 28, y, '$ ', fb, mix(TERMBG, GREEN, a), 'ls')
            text(c, x0 + 28 + pw, y, sh, fm, mix(TERMBG, TEXT, a), 'ls')
            if last and (n < len(s) or blink):
                cx = x0 + 28 + pw + tw(sh, fm)
                rrect(c, cx + 2, y - fs * 0.85, cx + fs * 0.6 + 2, y + fs * 0.2, 1, fill=mix(TERMBG, TEXT, a * 0.8))
        elif kind == 'out':
            text(c, x0 + 28, y, s, fm, mix(TERMBG, col or MUTED, a), 'ls')
        else:
            text(c, x0 + 28, y, s, fm, mix(TERMBG, (150, 140, 90), a), 'ls')
        y += lh

def note(c, box, t, t0, title, items, accent=BLUE, fs=22, stagger=0.55):
    a = eo(prog(t, t0, t0 + 0.5))
    if a <= 0: return
    x0, y0, x1, y1 = box
    rrect(c, x0, y0, x1, y1, 20, fill=mix(BG, PANEL, a), outline=mix(BG, LINE, a))
    rrect(c, x0 + 18, y0 + 26, x0 + 24, y1 - 26, 3, fill=mix(PANEL, accent, a))
    text(c, x0 + 46, y0 + 44, title, F('b', 26), mix(PANEL, accent, a), 'lm')
    y = y0 + 92
    fr = F('r', fs); fm = F('mono', fs - 2)
    for i, it in enumerate(items):
        ai = eo(prog(t, t0 + 0.4 + i * stagger, t0 + 0.9 + i * stagger)) * a
        if it.startswith('##'):
            y += 6
            text(c, x0 + 46, y, it[2:].strip(), F('sb', fs + 2), mix(PANEL, TEXT, ai), 'ls'); y += fs * 1.5; continue
        lines = wrap(it, fr, fm, x1 - x0 - 100)
        circle(c, x0 + 54, y - fs * 0.33, 4, mix(PANEL, accent, ai))
        for ln in lines:
            draw_rich(c, x0 + 70, y, ln, fr, fm, mix(PANEL, TEXT, ai), mix(PANEL, TEAL, ai)); y += fs * 1.36
        y += fs * 0.42
