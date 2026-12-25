"""Paints the loose layers of the scrolling worlds, with the skill's own drawing code.
Run in a folder that has the skill's node_modules: python layers.py SKILL_SCRIPTS_FOLDER OUTPUT_FOLDER [wash wood warli]"""
import sys, re, random
sys.path.insert(0, sys.argv[1])
import hand, examples_hand as ex
from hand import *
from playwright.sync_api import sync_playwright
OUT = sys.argv[2]; H = 1240; _wash = hand.wash


def solid(pts, c): S.append(f'<path d="{hand._d(pts, True)}" fill="{c}"/>')
def backed(pts, *a, **k): solid(pts, T['paper']); _wash(pts, *a, **k)  # cream under the paint, so layers behind do not show through
ex.wash = backed


def at(fn, x, y, s):
    """Draw something at the origin, then move and scale it."""
    n = len(S); fn(); part = ''.join(S[n:]); del S[n:]; S.append(f'<g transform="translate({x} {y}) scale({s})">{part}</g>')


def band(w, y, c, amp=8, step=210):
    """A stretch of water or ground from y to the bottom of the sheet."""
    top = smooth([(x, y + random.uniform(-amp, amp)) for x in range(-60, w + step + 60, step)]); solid(top + [(w + 90, H + 60), (-90, H + 60)], c); return top


def out(name, w, bg=False):
    hand._size[:] = [w, H]; hand.save(name); svg = open(name + '.svg').read()
    if not bg: svg = re.sub(r'</defs><rect [^>]*/><rect [^>]*/>', '</defs>', svg, count=1)
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': w, 'height': H}); g.set_content('<style>body{margin:0;background:transparent}</style>' + svg); g.evaluate('document.fonts.ready'); g.screenshot(path=f'{OUT}/{name}.png', omit_background=True); b.close()


def gate():
    q = [(-62, 0), (-62, -88), (62, -88), (62, 0), (24, 0), (24, -44), (12, -61), (0, -66), (-12, -61), (-24, -44), (-24, 0)]; backed(q, 'orange', .62, 3); outline(q, 'ink', 1.8, False)
    for d in (-54, -22, 22, 54): t = [(d - 8, -88), (d - 7, -114), (d, -128), (d + 7, -114), (d + 8, -88)]; backed(t, 'orange', .6, 2); pen(t, 'ink', 1.5, .5)
    line(-62, -74, 62, -75, 'ink', 1.2)


def spire(): q = [(-13, 0), (-8, -64), (-4, -110), (0, -160), (4, -110), (8, -64), (13, 0)]; backed(q, 'violet', .6, 2); pen(q, 'ink', 1.5, .8)


def asha(): pen(oval(0, -62, 9), 'ink', 1.7); pen([(0, -52), (-2, -24), (-9, 0)], 'ink', 1.8, .5); pen([(-2, -24), (8, 0)], 'ink', 1.8, .5); pen([(0, -44), (15, -46)], 'ink', 1.8, .4); r = rect(15, -58, 9, 16, 2); backed(r, 'blue', .9, 1); outline(r, 'ink', 1.4)


def wash_world():
    page('wash', 2600, H, seed=5)
    _wash([(-40, 330), (700, 380), (1500, 320), (2660, 370), (2660, 900), (-40, 900)], 'orange', .18, 40, 4, False); _wash([(-40, 590), (900, 550), (1800, 610), (2660, 560), (2660, 900), (-40, 900)], 'red', .14, 34, 4, False)
    _wash(oval(1290, 470, 118), 'orange', .8, 9); pen(oval(1290, 470, 122, None, 1.05), 'ink', 1.8)
    for x, y in ((420, 420), (490, 390), (548, 436), (1720, 420), (1790, 452), (2200, 380)): pen(smooth([(x - 22, y - 10), (x - 8, y - 14), (x, y), (x + 10, y - 14), (x + 24, y - 8)]), 'ink', 2, .3)
    out('wash-1', 2600)
    page('wash', 3000, H, seed=8); Y = 830; band(3000, Y, '#a9c1d1', 4); _wash([(-60, Y + 2), (1500, Y - 2), (3060, Y + 4), (3060, H), (-60, H)], 'blue', .4, 12, 4, False)
    for _ in range(70): x, y = random.uniform(20, 2960), random.uniform(Y + 18, Y + 120); pen(smooth([(x, y), (x + 14, y - 4), (x + 28, y), (x + 42, y - 4)]), '#ffffff', 2, .3, .8)
    for x, w in ((620, 300), (1180, 330), (1820, 400), (2560, 520)): at(lambda: ex.isle(0, 0, w / 1.7), x, Y, 1.7)
    at(spire, 620, Y - 26, 1.9); at(lambda: ex.tower(-34, 0, 18, 52, 'blue', 3), 620, Y - 20, 1.8); at(lambda: ex.tower(34, 0, 18, 64, 'orange', 4), 620, Y - 20, 1.8)
    for q in (-36, 0, 36): at(lambda: ex.tower(q, 0, 20, 78, 'red', 5), 1180, Y - 22, 1.8)
    q = [(1072, Y - 166), (1290, Y - 172), (1266, Y - 188), (1094, Y - 184)]; backed(q, 'violet', .8, 2); outline(q, 'ink', 1.8, False)
    for d, tw, th, c, r, cap in ((-48, 28, 74, 'orange', 3, 26), (-6, 30, 132, 'blue', 7, 22), (36, 26, 100, 'violet', 5, None)): at(lambda: ex.tower(d, 0, tw, th, c, r, cap), 1820, Y - 22, 1.8)
    at(lambda: ex.bush(0, 0, 30), 1960, Y - 18, 1.8); r = rect(2430, Y - 130, 260, 110, 3); backed(r, 'grey', .7, 3); outline(r, 'ink', 2.2, False)
    for i in range(6): line(2456 + i * 41, Y - 112, 2456 + i * 41, Y - 46, 'ink', 1.9)
    at(lambda: ex.bush(0, 0, 44), 2400, Y - 18, 1.8); at(lambda: ex.bush(0, 0, 50), 2740, Y - 16, 1.8); out('wash-2', 3000)
    page('wash', 3600, H, seed=11); Y = 990; band(3600, Y, '#7fa6bd', 9); _wash([(-60, Y), (900, Y + 10), (2100, Y - 8), (3660, Y + 6), (3660, H + 20), (-60, H + 20)], 'blue', .5, 14, 4, False)
    shore = smooth([(-80, Y - 90), (240, Y - 118), (560, Y - 76), (760, Y + 18), (640, Y + 70), (-80, Y + 100)]); backed(shore, 'yellow', .85, 8); pen(shore[:len(shore) * 3 // 5], 'ink', 2.4)
    at(gate, 250, Y - 104, 2.5); at(lambda: ex.bush(0, 0, 46), 40, Y - 92, 2.4); at(lambda: ex.bush(0, 0, 36), 480, Y - 84, 2.3); at(asha, 640, Y - 38, 2.4)
    for x, s, c in ((1420, 3.2, 'red'), (2150, 2.5, 'violet'), (2900, 3.6, 'orange')): at(lambda: ex.ship(0, 0, 1, c), x, Y + 12, s)
    out('wash-3', 3600)
    page('wash', 4200, H, seed=14); Y = 1110; band(4200, Y, '#3f678f', 14, 260); _wash([(-60, Y + 4), (1300, Y - 10), (2600, Y + 12), (4260, Y - 6), (4260, H + 40), (-60, H + 40)], '#2f5f8e', .7, 20, 4, False)
    for x, y, s in ((700, 1186, 2), (820, 1160, 1.5), (1900, 1180, 2.2), (2700, 1170, 1.6), (2820, 1196, 2), (3600, 1180, 2.1)): at(lambda: (pen(smooth([(-18, 0), (-4, -9), (12, 0), (-4, 9), (-18, 0)]), '#cfe2ee', 1.4, .3), pen([(11, 0), (22, -8), (21, 8), (11, 0)], '#cfe2ee', 1.4, .3)), x, y, s)
    out('wash-4', 4200)


def ripples(w, y0, rows, n, gap=18):
    for r in range(rows):
        x = random.uniform(0, 200)
        while x < w: L = random.uniform(70, 190); y = y0 + r * gap; pen(smooth([(x, y), (x + L * .3, y - 5), (x + L * .7, y + 4), (x + L, y)]), random.choice(n), 2.2, .3); x += L + random.uniform(60, 200)


def wood_world():
    si = 'node_modules/simple-icons/icons/'
    page('woodblock', 2600, H, seed=4); press(oval(1880, 440, 150), 'red', (0, 0)); ex.fuji(980, 850, 1240, 520); bokashi(0, 640, 2600, 230, '#e9c98f', True, .75); out('wood-1', 2600)
    page('woodblock', 3000, H, seed=6); Y = 850; band(3000, Y, '#5b8aa8', 3); pen([(0, Y), (1000, Y + 3), (2000, Y - 2), (3000, Y)], 'ink', 2.6); ripples(3000, Y + 28, 5, ('#a9c8d6', 'blue'))
    n = len(hand._LOGO)
    ex.store(280, Y, 330, 150, 'Storage', 'one file per quality', 'red')
    for x, nm, f, c in ((1000, 'Akamai', si + 'akamai.svg', '#0096D6'), (1330, 'AWS', 'node_modules/devicon/icons/amazonwebservices/amazonwebservices-original.svg', None), (1660, 'Fastly', si + 'fastly.svg', '#FF282D')): ex.store(x, Y, 230, 150, nm, mark=(f, c, 76))
    ex.store(2380, Y, 330, 150, 'Backend', 'knows every song', 'green'); out('wood-2', 3000)
    page('woodblock', 3600, H, seed=7); Y = 985; band(3600, Y, '#3f7194', 8); ripples(3600, Y + 30, 6, ('#8fb3c4', 'blue'), 26)
    for i in range(9): at(lambda: ex.cargo(0, 0, i + 1, 'red' if i < 2 else 'yellow', .46), 420 + i * 350, Y + 26 + (i % 3) * 12, 2.7)
    out('wood-3', 3600)
    page('woodblock', 4200, H, seed=9); band(4200, 1190, '#1f4a78', 10)
    for x, h, w in ((-60, 250, 560), (560, 170, 420), (1080, 330, 700), (1900, 200, 480), (2480, 290, 620), (3200, 180, 430), (3680, 320, 700)): hand.breaker(x, H + 6, h, w)
    out('wood-4', 4200)


def warli_world():
    page('warli', 2600, H, seed=3); sun(1980, 430, 92); spiral(700, 520, 34, 60, 44, 34)
    for x, h in ((180, 210), (1180, 180), (1480, 230), (2380, 200)): tree(x, 880, h)
    pen([(0, 880), (900, 872), (1800, 884), (2600, 876)], 'soft', 2.4); out('warli-1', 2600, True)
    page('warli', 3000, H, seed=5); g = band(3000, 910, '#7a3018', 10); pen(g, 'ink', 3)
    for x, s in ((170, 1), (560, 1.25), (1330, 1.05), (1660, 1.35), (2420, 1.15)): hut(x, 905, 210 * s, 122 * s)
    for x, h in ((1000, 250), (1180, 190), (2130, 270), (2840, 240)): tree(x, 912, h)
    for i in range(5): person(2220 + i * 40, 912, 76, 'dance')
    out('warli-2', 3000)
    page('warli', 3600, H, seed=6); g = band(3600, 1090, '#682612', 6); pen(g, 'ink', 3.4)
    for i, x in enumerate((520, 800, 1080, 1420, 1700, 1980)):
        if i == 2: person(x - 60, 1094, 200, 'fallen', 'red'); at(lambda: badge(0, 0, 3, 'red', 15), x + 110, 1062, 2.4); continue
        person(x, 1092, 190, 'walk'); at(lambda: badge(0, 0, i + 1, 'ink', 15), x, 1092 - 190 * 1.27, 2.4)
    for x in (2500, 2660, 2820, 2980, 3140, 3300): person(x, 1092, 180, 'dance')
    hut(140, 1086, 250, 150); out('warli-3', 3600)
    page('warli', 4200, H, seed=7); band(4200, 1180, '#54200f', 3); pen([(0, 1180), (4200, 1180)], 'ink', 3)
    S.extend(f'<path d="M{x} 1228l17 -36l17 36z" fill="{hand.col("ink")}"/>' for x in range(6, 4200, 44))
    out('warli-4', 4200)


for k in sys.argv[3:] or ('wash', 'wood', 'warli'): {'wash': wash_world, 'wood': wood_world, 'warli': warli_world}[k]()
