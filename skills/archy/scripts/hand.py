"""Human drawing engine: five media (marker, notebook, wash, warli, woodblock), pressure strokes, real hatching and data parts.

    from hand import *
    page('notebook', 1600, 1000)       # pick the medium, clear the sheet
    write(60, 90, 'Title', 60, head=True)
    box(60, 140, 300, 120, shade='blue')
    save('name')                       # name.svg, a 2x name.png, and a list of text problems

Colours are names from the medium's palette ('ink', 'soft', 'blue', 'red', 'green', 'yellow', 'violet', 'orange', 'grey')
or any hex value. Shapes are lists of points, so everything can be hatched, scribbled or washed.
"""
import base64, json, math, os, random, re
from playwright.sync_api import sync_playwright

FONTS = {  # name: (npm package, file, weight range)
    'Shantell': ('@fontsource-variable/shantell-sans', 'shantell-sans-latin-full-normal', '300 800'),
    'Nanum Pen': ('@fontsource/nanum-pen-script', 'nanum-pen-script-latin-400-normal', '400'),
    'Covered': ('@fontsource/covered-by-your-grace', 'covered-by-your-grace-latin-400-normal', '400'),
    'Architect': ('@fontsource/architects-daughter', 'architects-daughter-latin-400-normal', '400'),
    'Apple': ('@fontsource/homemade-apple', 'homemade-apple-latin-400-normal', '400'),
    'Chelsea': ('@fontsource/chelsea-market', 'chelsea-market-latin-400-normal', '400'),
    'Boku': ('@fontsource/yuji-boku', 'yuji-boku-latin-400-normal', '400'),
    'Syuku': ('@fontsource/yuji-syuku', 'yuji-syuku-latin-400-normal', '400'),
}
MEDIA = {
    # Felt-tip pens on white paper. Loud, quick to read. The default.
    'marker': dict(paper='#ffffff', body='Shantell', head='Shantell', scale=1, line=2.5, wob=1.5, press=.28,
        ink='#1d1b1a', soft='#66605b', blue='#2b6be0', red='#e0383e', green='#23994a', yellow='#f7c51e', violet='#8250df', orange='#f08c1a', grey='#c3bfba'),
    # Ballpoint, pencil and highlighter on squared paper. For working something out, with sums in the margin.
    'notebook': dict(paper='#fbfaf4', body='Nanum Pen', head='Covered', scale=1.32, line=1.7, wob=1.1, press=.35,
        ink='#21356f', soft='#6c6f7c', blue='#2a57c4', red='#cf3030', green='#2c7d4f', yellow='#ffe34d', violet='#7a4bb5', orange='#ff9d5c', grey='#8d8f98'),
    # Dip pen and watercolour on cotton paper. For a place, a journey or a cover picture.
    'wash': dict(paper='#fcf9f2', body='Architect', head='Apple', scale=.94, line=1.8, wob=1.7, press=.6,
        ink='#2b2a33', soft='#6d675f', blue='#3f7fae', red='#c8492f', green='#5c8f62', yellow='#e6b23c', violet='#75629c', orange='#d9813a', grey='#9aa0a3'),
    # White rice paste on red earth, after the wall paintings of the Warli people of western India. For many people doing something together.
    'warli': dict(paper='#8c3b22', body='Chelsea', head='Chelsea', scale=.96, line=2.6, wob=1.2, press=.45, how='hatch',
        ink='#fbf0dd', soft='#ecc9ac', blue='#fbf0dd', red='#ff9d7a', green='#fbf0dd', yellow='#f4c266', violet='#ecc9ac', orange='#f4c266', grey='#c98a66'),
    # Carved key lines and flat inks pressed on paper, after Japanese ukiyo-e prints. For force, size and danger.
    'woodblock': dict(paper='#efe3c8', body='Syuku', head='Boku', scale=1, line=2.4, wob=1, press=.55, how='ink',
        ink='#1c2438', soft='#5b5a55', blue='#1f4a7c', red='#b8352a', green='#5e7f5a', yellow='#dfb25a', violet='#6f5c7e', orange='#d9824a', grey='#a9b3ae'),
}
S, T, _W, _BOX, _LOGO = [], {}, {}, [], []
_size = [1600, 1000]


def page(medium='marker', w=1600, h=1000, seed=7, **colours):
    """Start a sheet. Extra keyword arguments replace palette entries, for brand colours: page('marker', blue='#0f8a7a')."""
    S.clear(); _BOX.clear(); _LOGO.clear(); T.clear(); T.update(MEDIA[medium], medium=medium, **colours); random.seed(seed); _size[:] = [w, h]
    _measure()
    if medium == 'notebook':
        for x in range(26, w, 26): S.append(f'<path d="M{x} 0V{h}" stroke="#bfd0e6" stroke-width=".9" opacity=".55"/>')
        for y in range(26, h, 26): S.append(f'<path d="M0 {y}H{w}" stroke="#bfd0e6" stroke-width=".9" opacity=".55"/>')


def col(c): return T.get(c, c)
def rnd(v): return random.uniform(-v, v)


# ---------------------------------------------------------------- strokes
def _noise(n, every):
    """Smooth random curve of n samples, about -1 to 1, with a new target every few samples."""
    k = [random.uniform(-1, 1) for _ in range(int(n / every) + 3)]; out = []
    for i in range(n):
        a = i / every; b = int(a); f = (1 - math.cos((a - b) * math.pi)) / 2; out.append(k[b] * (1 - f) + k[b + 1] * f)
    return out


def _even(pts, step=6):
    out = [pts[0]]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(c - a, d - b) / step)); out += [(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(1, n + 1)]
    return out


def smooth(pts, k=12):
    """A flowing curve through the given points."""
    p = [pts[0], *pts, pts[-1]]; out = []
    for i in range(1, len(p) - 2):
        for s in range(k):
            t = s / k
            out.append(tuple(.5 * (2 * p[i][q] + (p[i + 1][q] - p[i - 1][q]) * t + (2 * p[i - 1][q] - 5 * p[i][q] + 4 * p[i + 1][q] - p[i + 2][q]) * t * t + (3 * p[i][q] - p[i - 1][q] - 3 * p[i + 1][q] + p[i + 2][q]) * t ** 3) for q in (0, 1)))
    return out + [pts[-1]]


def _d(pts, close=False):
    """Path data that rounds every corner between samples."""
    m = [((a + c) / 2, (b + d) / 2) for (a, b), (c, d) in zip(pts, pts[1:])]
    s = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}' + ''.join(f'Q{p[0]:.1f} {p[1]:.1f} {q[0]:.1f} {q[1]:.1f}' for p, q in zip(pts, m)) + f'L{pts[-1][0]:.1f} {pts[-1][1]:.1f}'
    return s + ('Z' if close else '')


def pen(pts, c='ink', w=None, wob=None, op=1, dash=None):
    """One pen stroke through pts: it wanders a little, and pressure changes its width. dash=(on, off) lifts the pen."""
    w = w or T['line']; pts = _even(pts); n = len(pts)
    if dash:
        on, off, i = int(dash[0] / 6) or 1, int(dash[1] / 6) or 1, 0
        while i < n - 1: pen(pts[i:i + on + 1], c, w, 0.6, op) if len(pts[i:i + on + 1]) > 1 else None; i += on + off + random.choice((0, 0, 1))
        return
    if n < 3: pts = [pts[0], ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2), pts[-1]]; n = 3
    amp = (T['wob'] if wob is None else wob) * min(1, n / 14); slow, fast, prs = _noise(n, 17), _noise(n, 4), _noise(n, 9); L, R = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; nx, ny = -dy / m, dx / m
        o = amp * (slow[i] + .22 * fast[i]); e = min(1, .5 + min(i, n - 1 - i) / 5); hw = w / 2 * e * (1 + T['press'] * prs[i])
        L.append((x + nx * (o + hw), y + ny * (o + hw))); R.append((x + nx * (o - hw), y + ny * (o - hw)))
    S.append(f'<path d="{_d(L + R[::-1], True)}" fill="{col(c)}"' + (f' opacity="{op}"' if op < 1 else '') + (' filter="url(#grain)"' if c == 'pencil' else '') + '/>')


def line(x1, y1, x2, y2, c='ink', w=None, dash=None): pen([(x1, y1), (x2, y2)], c, w, dash=dash)


def rect(x, y, w, h, r=9):
    """Points of a rounded rectangle, clockwise from the top left."""
    r = min(r, w / 2, h / 2); out = []
    for cx, cy, a in ((x + r, y + r, 180), (x + w - r, y + r, 270), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90)):
        out += [(cx + r * math.cos(math.radians(a + q)), cy + r * math.sin(math.radians(a + q))) for q in (0, 30, 60, 90)]
    return out


def oval(cx, cy, rx, ry=None, turns=1, start=None):
    ry = ry or rx; s = random.uniform(200, 260) if start is None else start; n = max(18, int(turns * 40)); g = 1 + .05 * (turns > 1)
    return [(cx + rx * (1 + (g - 1) * i / n) * math.cos(math.radians(s + 360 * turns * i / n)), cy + ry * (1 + (g - 1) * i / n) * math.sin(math.radians(s + 360 * turns * i / n))) for i in range(n + 1)]


def outline(pts, c='ink', w=None, twice=None):
    """Close a shape the way a hand does: run past the start instead of meeting it exactly."""
    k = next((i for i in range(1, len(pts)) if sum(math.dist(pts[q], pts[q + 1]) for q in range(i)) > 16), 1)
    pen(pts + pts[:k + 1], c, w)
    if twice if twice is not None else T['medium'] == 'marker':
        a = random.randrange(len(pts)); pen((pts[a:] + pts[:a])[:max(3, int(len(pts) * .55))], c, (w or T['line']) * .6)


# ---------------------------------------------------------------- filling
def _rows(pts, gap, ang):
    """Where parallel lines at an angle cross a shape."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); q = [(x * ca + y * sa, -x * sa + y * ca) for x, y in pts]; lo, hi = min(y for _, y in q), max(y for _, y in q); y = lo + gap * .5
    while y < hi:
        xs = sorted(x1 + (y - y1) * (x2 - x1) / (y2 - y1) for (x1, y1), (x2, y2) in zip(q, q[1:] + q[:1]) if (y1 <= y) != (y2 <= y))
        for u, v in zip(xs[::2], xs[1::2]): yield [(u * ca - y * sa, u * sa + y * ca), (v * ca - y * sa, v * sa + y * ca)]
        y += gap * random.uniform(.86, 1.14)


def hatch(pts, c='yellow', gap=8, ang=-48, w=None, cross=False, op=1):
    """Loose zigzag shading. The pen only lifts between strokes too short to join. cross=True shades twice."""
    p, flip, d = None, False, ''
    for a, b in _rows(pts, gap, ang):
        if flip and math.dist(a, b) >= gap * 5: a, b = b, a
        a, b = (a[0] + rnd(2.2), a[1] + rnd(2.2)), (b[0] + rnd(2.2), b[1] + rnd(2.2)); m = ((a[0] + b[0]) / 2 + rnd(1.6), (a[1] + b[1]) / 2 + rnd(1.6))
        d += (f'M{a[0]:.1f} {a[1]:.1f}' if p is None or math.dist(p, a) > gap * 5 or math.dist(a, b) < gap * 5 else f'L{a[0]:.1f} {a[1]:.1f}') + f'Q{m[0]:.1f} {m[1]:.1f} {b[0]:.1f} {b[1]:.1f}'; p = b; flip = not flip
    S.append(f'<path d="{d}" fill="none" stroke="{col(c)}" stroke-width="{w or T["line"]}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"' + (' filter="url(#grain)"' if T['medium'] == 'notebook' else '') + '/>')
    if cross: hatch(pts, c, gap, ang + 82, w, False, op * .8)


def felt(pts, c='yellow', w=15, ang=-12, op=.62):
    """Broad marker colouring in: wide passes that show where they overlap."""
    s = ''
    for a, b in _rows(pts, w * .8, ang): s += f'<path d="M{a[0] + rnd(3):.1f} {a[1] + rnd(1.5):.1f}Q{(a[0] + b[0]) / 2:.1f} {(a[1] + b[1]) / 2 + rnd(3):.1f} {b[0] + rnd(3):.1f} {b[1] + rnd(1.5):.1f}"/>'
    S.append(f'<g fill="none" stroke="{col(c)}" stroke-width="{w}" stroke-linecap="butt" stroke-opacity="{op}" style="mix-blend-mode:multiply">{s}</g>')


def _bleed(pts, amt, depth=3):
    """Rough up an edge like water creeping into paper."""
    for _ in range(depth):
        out = []
        for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
            m = math.dist((a, b), (c, d)); out.append((a, b))
            if m > 5: k = random.gauss(0, amt * min(1, m / 60)); out.append(((a + c) / 2 - (d - b) / m * k, (b + d) / 2 + (c - a) / m * k))
        pts = out; amt *= .6
    return pts


def wash(pts, c='blue', op=.5, bleed=9, layers=5, edge=True):
    """Watercolour: thin uneven glazes, darker where the pigment dried at the edge."""
    pts = [p for i, p in enumerate(pts) if i == 0 or math.dist(p, pts[i - 1]) > 1]; base = _bleed(_even(pts, 46), bleed * .5, 2); g = ''
    for i in range(layers): g += f'<path d="{_d(_bleed(base, bleed * (.5 + .5 * i / layers), 2), True)}" fill="{col(c)}" fill-opacity="{op / layers * 1.35:.3f}"/>'
    if edge: g += f'<path d="{_d(base, True)}" fill="none" stroke="{col(c)}" stroke-width="2.4" stroke-opacity="{min(.6, op * .7):.2f}"/>'
    S.append(f'<g filter="url(#water)" style="mix-blend-mode:multiply">{g}</g>')


def fill(pts, c, how=None):
    """Colour a shape in the medium's own way, or name one: 'hatch', 'cross', 'felt', 'wash', 'ink', 'flat'."""
    how = how or T.get('how', 'wash' if T['medium'] == 'wash' else 'hatch')
    if T['medium'] == 'warli' and how in ('felt', 'wash'): how = 'cross'  # see-through paint does not show on dark earth
    if how == 'flat': S.append(f'<path d="{_d(pts, True)}" fill="{col(c)}"/>')
    elif how == 'wash': wash(pts, c)
    elif how == 'felt': felt(pts, c)
    elif how == 'ink': press(pts, c)
    else: hatch(pts, c, 8 if T['medium'] == 'marker' else 5.5, cross=how == 'cross')


# ---------------------------------------------------------------- shapes
def box(x, y, w, h, c='ink', shade=None, how=None, r=9, paper=True):
    p = rect(x, y, w, h, r); _BOX.append([x, y, w, h])
    if paper and T['medium'] != 'wash': S.append(f'<path d="{_d(p, True)}" fill="{"#fff" if T["medium"] == "marker" else T["paper"]}"/>')
    if shade: fill(p, shade, how)
    if c: outline(p, c)


def frame(x, y, w, h, c='blue', band=11):
    """A box with colour only around its border, so the words inside stay clean."""
    box(x, y, w, h, None)
    for q in ((x + 2, y + 2, w - 4, band), (x + 2, y + h - band - 2, w - 4, band), (x + 2, y + band, band, h - 2 * band), (x + w - band - 2, y + band, band, h - 2 * band)): wash(rect(*q, 2), c, .5, 3) if T['medium'] == 'wash' else fill(rect(*q, 2), c)
    outline(rect(x, y, w, h), 'ink')


def ring(cx, cy, rx, ry=None, c='red', w=None): pen(oval(cx, cy, rx, ry, 1.12), c, w or T['line'] * 1.15)


def badge(x, y, n, c='blue', r=18):
    p = oval(x, y, r, start=0); S.append(f'<path d="{_d(p, True)}" fill="{col(c)}"/>'); outline(oval(x, y, r + 1), 'ink' if T['medium'] == 'marker' else c, 1.4, False)
    write(x, y + r * .4, n, r * 1.15, T['paper'] if T['medium'] == 'warli' else '#ffffff', anchor='middle', bold=True, tilt=0)


def arrow(pts, c='ink', w=None, head=13, both=False, dash=None, curve=True):
    """Arrow through any number of points. Its head is two flicks of the pen."""
    p = smooth(pts) if curve and len(pts) > 2 else _even(pts); pen(p, c, w, dash=dash)
    for q in ([p, p[::-1]] if both else [p]):
        x, y = q[-1]; bx, by = next(((a, b) for a, b in q[::-1] if math.dist((a, b), (x, y)) > head), q[0]); a = math.atan2(y - by, x - bx)
        for s in (2.62, -2.55): k = head * random.uniform(.9, 1.15); pen([(x + math.cos(a + s) * k, y + math.sin(a + s) * k), (x + math.cos(a) * .5, y + math.sin(a) * .5)], c, w, 0)


def cross(x, y, r=14, c='red', w=None):
    line(x - r, y - r, x + r, y + r + rnd(3), c, w or 3.4); line(x + r, y - r, x - r + rnd(3), y + r, c, w or 3.4)


def tick(x, y, r=12, c='green', w=None): pen([(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r)], c, w or 3.2, .4)


# ---------------------------------------------------------------- words
def _measure():
    """Letter widths, read once from the real fonts and kept in a small cache file."""
    if _W: return
    f = '.hand-widths.json'
    if os.path.exists(f):
        _W.update(json.load(open(f)))
        if set(_W) == set(FONTS): return
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(); g.set_content(f'<style>{_faces(FONTS)}</style>')
        _W.update(g.evaluate('''async (names) => { const o = {}, x = document.createElement('canvas').getContext('2d');
            for (const n of names) { await document.fonts.load(`100px "${n}"`); x.font = `100px "${n}"`; o[n] = {}; for (let i = 32; i < 127; i++) { const c = String.fromCharCode(i); o[n][c] = x.measureText(c).width / 100; } } return o; }''', list(FONTS))); b.close()
    json.dump(_W, open(f, 'w'))


def width(s, sz=20, head=False): return sum(_W[T['head' if head else 'body']].get(ch, .55) for ch in str(s)) * sz * T['scale'] * (1.05 if T['medium'] == 'marker' else 1)


def write(x, y, s, sz=20, c='ink', head=False, bold=False, anchor='start', tilt=None, op=1):
    """Handwriting. No two copies of a letter match: each gets its own height and, in marker, its own shape."""
    s = str(s); w = width(s, sz, head); n = len(S); out = ''; z = sz * T['scale']; fam = T['head' if head else 'body']; last = 0
    esc = lambda ch: ch.replace('&', '&amp;').replace('<', '&lt;')
    if fam == 'Apple': out = esc(s)  # joined writing stays joined
    else:
        for ch in s:
            up = rnd(sz * (.028 if fam == 'Shantell' else .035)); v = f' style="font-variation-settings:\'BNCE\' {rnd(26):.0f},\'INFM\' {random.randint(20, 90)}"' if fam == 'Shantell' else ''
            out += f'<tspan dy="{up - last:.1f}"{v}>{esc(ch)}</tspan>'; last = up
    r = rnd(.45) if tilt is None else tilt; wt = (700 if head or bold else 440) if fam == 'Shantell' else 400
    st = f' stroke="{col(c)}" stroke-width="{z * .022:.1f}"' if bold and fam != 'Shantell' else ''
    S.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{z:.1f}" font-weight="{wt}" fill="{col(c)}"{st} text-anchor="{anchor}" xml:space="preserve"' + (f' transform="rotate({r:.2f} {x:.0f} {y:.0f})"' if r else '') + (f' opacity="{op}"' if op < 1 else '') + f'>{out}</text>')
    return w


def lines(x, y, rows, sz=20, c='soft', lead=1.32, **k):
    for i, r in enumerate(rows): write(x, y + i * sz * lead, r, sz, c, **k)


def _left(x, w, anchor): return x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)


def under(x, y, s, sz=20, c='red', head=False, anchor='start', twice=False):
    """Underline words already written at the same place and size."""
    w = width(s, sz, head); a = _left(x, w, anchor); pen(smooth([(a - 3, y + sz * .26), (a + w * .5, y + sz * .32), (a + w + 5, y + sz * .2)]), c, T['line'] * 1.4)
    if twice: pen([(a + w * .12, y + sz * .42), (a + w * .9, y + sz * .36)], c, T['line'])


def mark(x, y, s, sz=20, c='yellow', head=False, anchor='start'):
    """Highlighter behind words. Call it before write()."""
    w = width(s, sz, head); a = _left(x, w, anchor); S.append(f'<path d="M{a - 6:.1f} {y - sz * .3 + rnd(2):.1f}Q{a + w / 2:.1f} {y - sz * .36:.1f} {a + w + 7:.1f} {y - sz * .3 + rnd(3):.1f}" stroke="{col(c)}" stroke-width="{sz * .95:.1f}" fill="none" stroke-opacity=".6" style="mix-blend-mode:multiply"/>')
    S.append(f'<path d="M{a - 1 + rnd(4):.1f} {y - sz * .16 + rnd(2):.1f}L{a + w + rnd(5):.1f} {y - sz * .2 + rnd(3):.1f}" stroke="{col(c)}" stroke-width="{sz * .7:.1f}" fill="none" stroke-opacity=".4" style="mix-blend-mode:multiply"/>')


# ---------------------------------------------------------------- numbers
def stat(x, y, w, h, big, what, how='', c='blue', sz=58):
    """One number that matters, what it means, and how it was measured."""
    frame(x, y, w, h, c); write(x + 28, y + h * .47, big, sz, c, head=T['medium'] != 'wash', bold=True); write(x + 28, y + h * .67, what, 20); write(x + 28, y + h * .84, how, 15.5, 'soft')


def bars(x, y, w, rows, top=None, h=38, gap=22, label=150):
    """Lying-down bars. rows = (name, value, words to print, colour). Lengths are exact; only the edges wobble."""
    top = top or max(r[1] for r in rows)
    for i, (name, v, words, c) in enumerate(rows):
        yy = y + i * (h + gap); L = max(3, v / top * w); write(x + label - 14, yy + h * .66, name, 20, anchor='end'); p = rect(x + label, yy, L, h, 2); fill(p, c); outline(p, 'ink'); write(x + label + L + 16, yy + h * .66, words, 20, 'ink' if c in ('grey', 'yellow') else c, bold=True)


def grid(x, y, cols, rows, cell=26, colour=lambda c, r: None, gap=0, ink='ink'):
    """Unit chart: one square per thing. colour(column, row) names a colour or returns None."""
    for r in range(rows):
        for q in range(cols):
            c = colour(q, r); X, Y = x + q * (cell + gap), y + r * (cell + gap)
            if c: hatch(rect(X + 1, Y + 1, cell - 2, cell - 2, 2), c, 5, w=1.9)
            if gap: outline(rect(X, Y, cell, cell, 3), ink, 1.3, False)
    if not gap:
        for q in range(cols + 1): line(x + q * cell + rnd(1), y - rnd(3), x + q * cell + rnd(1), y + rows * cell + rnd(3), ink, 1.2)
        for r in range(rows + 1): line(x - rnd(3), y + r * cell + rnd(1), x + cols * cell + rnd(3), y + r * cell + rnd(1), ink, 1.2)


class plot:
    """Axes with an exact scale. p = plot(x, y, w, h, (0, 200), (0, 100)); p.curve(pairs); p.at(50, 39.5)."""
    def __init__(s, x, y, w, h, xr, yr, xt=(), yt=(), xf=str, yf=str):
        s.b = (x, y, w, h, *xr, *yr)
        for v in yt: X, Y = s.at(xr[0], v); line(X, Y, X + w, Y, 'grey', .9, (6, 10)) if v != yr[0] else None; write(x - 12, Y + 6, yf(v), 17, 'soft', anchor='end')
        for v in xt: X, Y = s.at(v, yr[0]); line(X, Y - 4, X, Y + 6, 'ink', 1.5); write(X, Y + 27, xf(v), 17, 'soft', anchor='middle')
        arrow([(x, y + h), (x, y - 14)], head=9); arrow([(x, y + h), (x + w + 18, y + h)], head=9)

    def at(s, a, b): x, y, w, h, x0, x1, y0, y1 = s.b; return x + (a - x0) / (x1 - x0) * w, y + h - (b - y0) / (y1 - y0) * h
    def curve(s, pairs, c='blue', w=None): pen([s.at(*p) for p in pairs], c, w or T['line'] * 1.5, .7)
    def dot(s, a, b, c='red', r=6): X, Y = s.at(a, b); S.append(f'<path d="{_d(oval(X, Y, r), True)}" fill="{col(c)}"/>'); return X, Y


def span(x1, x2, y, words, c='ink', sz=18):
    """Measuring arrow with its value above."""
    arrow([(x1, y), (x2, y)], c, 1.5, 9, both=True); write((x1 + x2) / 2, y - 9, words, sz, c, anchor='middle')


def key(x, y, items, sz=18):
    for name, c in items: p = rect(x, y - 16, 24, 20, 3); fill(p, c); outline(p, 'ink', 1.4, False); write(x + 34, y, name, sz, 'soft'); x += width(name, sz) + 70


def logo(file, x, y, size=34, color=None):
    """An official logo or a plain icon, shape untouched, on top of the drawing. color tints it."""
    svg = open(file).read(); svg = svg.replace('currentColor', color) if color and 'currentColor' in svg else svg.replace('<svg ', f'<svg fill="{color}" ', 1) if color else svg
    _LOGO.append(f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"/>')


# ---------------------------------------------------------------- warli: figures from triangles, circles and lines
def turned(pts, x, y, deg, flip=False):
    a = math.radians(deg); k = -1 if flip else 1
    return [(x + p * k * math.cos(a) - q * math.sin(a), y + p * k * math.sin(a) + q * math.cos(a)) for p, q in pts]


def person(x, y, h=60, pose='stand', c='ink', turn=0, flip=False, carry=None):
    """Two triangles and a circle, feet at x, y. pose: stand, walk, dance (hands out to the next person), lift, work, fallen.
    carry: 'pot' or 'basket' on the head. turn tilts the whole figure, for people on a circle."""
    if pose == 'fallen': turn, pose = turn + 82, 'stand'
    k = random.uniform(.96, 1.04) * h; g = lambda *p: turned([(a * k, b * k) for a, b in p], x, y, turn, flip); w = max(1.5, h * .036)
    legs = {'walk': ((-.17, 0), (.2, 0)), 'dance': ((-.13, 0), (.17, -.05))}.get(pose, ((-.09, 0), (.1, 0)))
    for i, f in enumerate(legs): pen(g((0, -.36), ((f[0] * .8 + (.05 if pose != 'stand' else 0)), -.19), f, (f[0] + .06, f[1])), c, w, .3)
    arms = {'stand': ((-.24, -.5), (.24, -.5)), 'walk': ((-.22, -.52), (.25, -.6)), 'dance': ((-.36, -.5), (.36, -.5)), 'lift': ((-.13, -1.1), (.13, -1.1)), 'work': ((.36, -.6), (.38, -.52))}[pose]
    for i, a in enumerate(arms): s = -.17 if i == 0 else .17; pen(g((s, -.79), ((s + a[0]) / 2 + (.07 if a[0] > 0 else -.07), (-.79 + a[1]) / 2 + .02), a), c, w, .3)
    for tri in (((-.18, -.8), (.18, -.8), (0, -.54)), ((0, -.6), (.15, -.34), (-.15, -.34))): S.append(f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a, b in g(*tri))}Z" fill="{col(c)}" stroke="{col(c)}" stroke-width="1" stroke-linejoin="round"/>')
    hx, hy = g((0, -.92))[0]; pen(g((0, -.8), (0, -.9)), c, w, 0); S.append(f'<path d="{_d(oval(hx, hy, k * .078), True)}" fill="{col(c)}"/>'); bun = g((-.09, -.96))[0]; S.append(f'<circle cx="{bun[0]:.1f}" cy="{bun[1]:.1f}" r="{k * .035:.1f}" fill="{col(c)}"/>')
    if carry:
        p = g(*[(a, b - 1.02) for a, b in (((-.07, 0), (-.14, -.1), (-.07, -.2), (.07, -.2), (.14, -.1), (.07, 0)) if carry == 'pot' else ((-.12, 0), (-.18, -.14), (.18, -.14), (.12, 0)))]); S.append(f'<path d="{_d(p, True)}" fill="{col(c)}"/>')


def spiral(cx, cy, n, r=60, gap=62, step=34, start=0):
    """n places evenly spaced along a spiral, from the middle out: (x, y, angle of the outward direction)."""
    out, a = [], 0
    for _ in range(n): R = r + gap * a / math.tau; b = a + math.radians(start); out.append((cx + R * math.cos(b), cy + R * math.sin(b), math.degrees(b))); a += step / R
    return out


def hut(x, y, w=120, h=70, c='ink'):
    """Mud hut standing on y: thatched roof, woven wall, open door."""
    pen([(x, y), (x, y - h)], c); pen([(x + w, y), (x + w, y - h)], c); pen([(x - 8, y), (x + w + 8, y)], c); roof = [(x - 20, y - h), (x + w / 2, y - h * 1.95), (x + w + 20, y - h)]; hatch(roof, c, 6, 62, 1.7); outline(roof, c, None, False)
    d = w * .32; hatch(rect(x + 5, y - h + 5, (w - d) / 2 - 8, h - 8, 1), c, 6, 45, 1.3, True); hatch(rect(x + (w + d) / 2 + 3, y - h + 5, (w - d) / 2 - 8, h - 8, 1), c, 6, 45, 1.3, True); pen([(x + (w - d) / 2, y), (x + (w - d) / 2, y - h * .72), (x + (w + d) / 2, y - h * .72), (x + (w + d) / 2, y)], c)


def tree(x, y, h=150, c='ink', spread=.42):
    """Feathered tree: every branch carries short leaf strokes on both sides."""
    pen(smooth([(x, y), (x + rnd(3), y - h * .5), (x, y - h)]), c, 3.6)
    for i in range(11):
        s = -1 if i % 2 else 1; b = y - h * (.3 + .068 * i); L = h * spread * (1 - .06 * i); tip = (x + s * L, b - L * .62); p = _even(smooth([(x, b), (x + s * L * .5, b - L * .2), tip]), 7); pen(p, c, 1.7, .4)
        for q, (u, v) in enumerate(p[2:]): e = 9 * (1 - q / len(p) * .4); pen([(u, v), (u - s * 1, v - e)], c, 1.5, 0); pen([(u, v), (u + s * e * .8, v + e * .55)], c, 1.5, 0)


def sun(x, y, r=40, c='ink'):
    for q in (r, r * .72, r * .4): pen(oval(x, y, q, None, 1.04), c, 2)
    for i in range(28): a = math.tau * i / 28; pen([(x + r * 1.12 * math.cos(a), y + r * 1.12 * math.sin(a)), (x + r * (1.42 if i % 2 else 1.28) * math.cos(a), y + r * (1.42 if i % 2 else 1.28) * math.sin(a))], c, 2, 0)


def border(m=22, size=20, c='ink'):
    """Rows of painted triangles between two lines, round the whole sheet."""
    w, h = _size
    for q in (m, m + size + 7): outline(rect(q, q, w - 2 * q, h - 2 * q, 1), c, 1.8, False)
    def row(L, f):
        n = round(L / size); z = L / n; S.append(f'<path d="{"".join("M" + "L".join("%.1f %.1f" % f(a, b) for a, b in ((i * z + 2, 0), (i * z + z - 2 + rnd(1), 0), (i * z + z / 2 + rnd(1.5), size - 4))) + "Z" for i in range(n))}" fill="{col(c)}"/>')
    a = m + size + 7; row(w - 2 * a, lambda p, q: (a + p, a - 3 - q)); row(w - 2 * a, lambda p, q: (a + p, h - a + 3 + q)); row(h - 2 * a, lambda p, q: (a - 3 - q, a + p)); row(h - 2 * a, lambda p, q: (w - a + 3 + q, a + p))


# ---------------------------------------------------------------- woodblock: flat inks, graded skies, carved waves
def press(pts, c='blue', off=(1.6, 1.2)):
    """Flat ink that sits a hair off its line, as a second block does."""
    S.append(f'<path d="{_d([(x + off[0], y + off[1]) for x, y in pts], True)}" fill="{col(c)}"/>')


def bokashi(x, y, w, h, c='blue', up=False, op=1):
    """Ink wiped thinner across the block: strong at the top, or at the bottom with up=True."""
    i = f'g{len(S)}'; a, b = (0, 1) if up else (1, 0); S.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col(c)}" stop-opacity="{a * op}"/><stop offset=".45" stop-color="{col(c)}" stop-opacity="{.45 * op}"/><stop offset="1" stop-color="{col(c)}" stop-opacity="{b * op}"/></linearGradient><rect x="{x - 20}" y="{y}" width="{w + 40}" height="{h}" fill="url(#{i})"/>')


def breaker(x, y, h, w=None, c='blue', pale='#8fb3c4', foam='#fbf6e8', bands=9):
    """A curling wave with claws of foam. It stands on y and its crest is exactly h higher. Returns the tip of the lip."""
    w = w or h * 1.45; at = lambda P: [(x + a * w, y - b * h) for a, b in P]
    back = _even(smooth(at([(0, 0), (.16, .13), (.3, .4), (.42, .76), (.56, .965), (.7, .99), (.84, .9), (.93, .72)])), max(3, h / 60)); under = _even(smooth(at([(1.12, 0), (.86, .05), (.69, .2), (.62, .42), (.65, .62), (.74, .74), (.84, .76), (.93, .72)])), max(3, h / 60))
    pick = lambda P, s: P[min(len(P) - 1, int(s * (len(P) - 1)))]
    mid = lambda t, s: tuple(a * (1 - t) + b * t for a, b in zip(pick(back, s), pick(under, s))); n = 60; rib = lambda t: [mid(t, s / n) for s in range(n + 1)]
    if h < 40: press(back + under[::-1], c, (0, 0)); pen(back, 'ink', 1.8, .2); pen(under, 'ink', 1.4, .2); pen(back[len(back) // 2:], foam, 4, .2); return back[-1]
    S.append(f'<path d="{_d(back + under[::-1], True)}" fill="{col(c)}"/>')
    for i in range(1, bands):
        a, b = i / bands, (i + (.5 if i % 2 else .28)) / bands; S.append(f'<path d="{_d(rib(a) + rib(b)[::-1], True)}" fill="{pale if i % 2 else foam}"/>')
    pen(back, 'ink', 1.2 + h / 170, .5); pen(under, 'ink', 1.2 + h / 170, .5)
    # foam: scalloped cap along the crest, then hooked claws reaching off the lip
    cap = back[int(len(back) * .5):]; z = h * .034; blobs = [p for i, p in enumerate(_even(cap, z * 1.1))]
    for grow, k in ((z * .24, 'ink'), (0, foam)):
        for i, (a, b) in enumerate(blobs): r = z * (.75 + .5 * ((i * 7) % 5) / 5) * (.55 + .8 * i / len(blobs)) + grow; S.append(f'<circle cx="{a:.1f}" cy="{b + z * .95:.1f}" r="{r:.1f}" fill="{col(k)}"/>')
    lip = _even(under[int(len(under) * .7):] + back[::-1][:int(len(back) * .13)], z * 1.7)
    for i, (a, b) in enumerate(lip):
        L = z * random.uniform(2, 3.4); t = math.radians(random.uniform(62, 100) - i * 34 / len(lip)); q = smooth([(a, b), (a + math.cos(t) * L * .5, b + math.sin(t) * L * .45), (a + math.cos(t - .5) * L, b + math.sin(t - .25) * L), (a + math.cos(t - 1) * L * 1.05, b + math.sin(t - .85) * L * 1.0)], 6); pen(q, 'ink', z * .95, .2); pen(q, foam, z * .62, .2)
    for _ in range(int(h / 14)): a, b = random.choice(cap); u, v = a + random.uniform(-.02, .2) * w, b + random.uniform(-.1, .24) * h; r = random.uniform(1.4, 3.6); S.append(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{r:.1f}" fill="{foam}" stroke="{col("ink")}" stroke-width=".7"/>')
    return back[-1]


def seal(x, y, rows, c='red', sz=20):
    """Red title block with paper-coloured words, one per row."""
    w = max(width(r, sz) for r in rows) + 26; h = len(rows) * sz * 1.3 + 18; press(rect(x, y, w, h, 3), c); outline(rect(x, y, w, h, 3), 'ink', 1.8, False)
    for i, r in enumerate(rows): write(x + w / 2, y + 8 + sz * (1 + i * 1.3), r, sz, T['paper'], anchor='middle', tilt=0)
    return w, h


def ribbon(pts, w1, w2=None, c='blue'):
    """A band along a curve, w1 wide at the start and w2 at the end. Widths are exact, so a root, river or pipe can show how much flows."""
    p = smooth(pts, 16); n = len(p); w2 = w1 if w2 is None else w2; L, R = [], []
    for i, (x, y) in enumerate(p):
        a, b = p[max(0, i - 1)], p[min(n - 1, i + 1)]; m = math.dist(a, b) or 1; t = i / (n - 1); h = (w1 + (w2 - w1) * t) / 2; nx, ny = -(b[1] - a[1]) / m * h, (b[0] - a[0]) / m * h; L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
    q = L + R[::-1]
    fill(q, c); pen(L, 'ink'); pen(R, 'ink')


# ---------------------------------------------------------------- output
def _faces(names):
    out = ''
    for n in names: p, f, w = FONTS[n]; out += f'@font-face{{font-family:"{n}";font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f"node_modules/{p}/files/{f}.woff2", "rb").read()).decode()})}}'
    return out


def save(name):
    """Write the files, then report words that collide, spill out of a box or leave the page. Fix every line it prints."""
    w, h = _size; grainy = T['medium'] != 'marker'
    defs = '''<filter id="grain" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.6 2.05"/><feComposite in="SourceGraphic" operator="in"/></filter>
<filter id="water" x="-12%" y="-12%" width="124%" height="124%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="4" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="16" xChannelSelector="R" yChannelSelector="G" result="d"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.3 1.6" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="3" seed="2"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .32 0 0 0 .22 -.055"/></filter>
<filter id="mud" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="6" seed="5"/><feColorMatrix values="0 0 0 0 .16 0 0 0 0 .04 0 0 0 0 .01 0 0 0 1.5 -.56"/></filter>
<filter id="paste" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.4" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.6 2.6"/><feComposite in="d" operator="in"/></filter>
<filter id="block" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".004 .16" numOctaves="4" seed="3"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.5 1.68"/><feComposite in="d" operator="in"/></filter>'''
    tooth = f'<rect width="{w}" height="{h}" filter="url(#{"mud" if T["medium"] == "warli" else "paper"})"/>' if grainy else ''
    whole = {'warli': 'paste', 'woodblock': 'block'}.get(T['medium']); small = [q for q in S if whole and q.startswith('<text') and float(re.search(r'font-size="([\d.]+)', q)[1]) < 34]; art = ''.join(q for q in S if q not in set(small)); art = f'<g filter="url(#{whole})">{art}</g>' if whole else art
    art += ''.join(small)  # small words stay crisp: worn ink is for big shapes
    art += ''.join(_LOGO)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{_faces({T["head"], T["body"]})}</style><defs>{defs}</defs><rect width="{w}" height="{h}" fill="{T["paper"]}"/>{tooth}{art}</svg>'
    open(name + '.svg', 'w').write(svg)
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2); g.set_content('<style>body{margin:0}</style>' + svg); g.evaluate('document.fonts.ready'); g.screenshot(path=name + '.png')
        bad = g.evaluate('''([w, h, boxes]) => { const t = [...document.querySelectorAll('text')].map((e) => { const r = e.getBoundingClientRect(), s = r.height * .24; return { s: e.textContent, l: r.left, r: r.right, t: r.top + s, b: r.bottom - s, z: parseFloat(e.getAttribute('font-size')) }; }), out = [];
            t.forEach((a, i) => { if (a.l < 16 || a.r > w - 16 || a.t < 8 || a.b > h - 8) out.push(`off the page: "${a.s}"`); if (a.z < 13) out.push(`too small: "${a.s}"`);
                const m = (a.t + a.b) / 2; boxes.forEach(([x, y, bw, bh]) => { if (m > y && m < y + bh && a.l < x + bw - 2 && a.r > x + 2 && (a.l < x + 2 || a.r > x + bw - 4)) out.push(`crosses the edge of a box: "${a.s}"`); });
                t.slice(i + 1).forEach((c) => { if (Math.min(a.r, c.r) - Math.max(a.l, c.l) > 2 && Math.min(a.b, c.b) - Math.max(a.t, c.t) > 2) out.push(`touching: "${a.s}" and "${c.s}"`); }); }); return out; }''', [w, h, _BOX]); b.close()
    print(f'{name}: ' + ('words are clear' if not bad else '\n  '.join(['', *bad])))
    return bad
