"""Three finished pictures, one per medium. Run: python examples_hand.py marker notebook wash
Every number here was measured or worked out; the source is written at the foot of each picture."""
import sys
from hand import *


def marker():
    """Measured: the same lookup with and without an index. Two pictures of the work, then what it costs."""
    page('marker', 1600, 1240, seed=5)
    write(60, 98, 'How an index finds one order', 62, head=True); under(60, 98, 'How an index finds one order', 62, 'yellow', head=True)
    write(62, 150, 'A shop has 1,000,000 orders. Meera wants hers. Same table, same question, two ways to look.', 23, 'soft')

    # left: every page gets read
    write(60, 222, 'Without an index', 32, 'red', bold=True); write(382, 222, 'read all of it', 23, 'soft')
    found = (17, 6); grid(60, 248, 26, 11, 26, lambda c, r: 'green' if (c, r) == found else 'red')
    X, Y = 60 + 17.5 * 26, 248 + 6.5 * 26; ring(X, Y, 24, 23, 'green', 3.4)
    write(60, 574, 'Each square is about 83 pages of the file.', 19, 'soft')
    arrow([(X + 6, Y + 26), (X + 26, 500), (X + 60, 556)], 'green', 2.4); write(X + 68, 574, "Meera's order", 21, 'green', bold=True)
    write(60, 622, 'It is found here, but the search goes on to the end:', 21); write(60, 652, 'nobody promised there is only one match.', 21)
    write(60, 726, '23,863 pages', 46, 'red', bold=True); write(410, 726, 'to answer one question', 22, 'soft')

    # right: a short walk down two trees
    x0 = 818; write(x0, 222, 'With an index', 32, 'blue', bold=True); write(x0 + 250, 222, 'follow the signs', 23, 'soft')
    def level(y, n, w, pick, size, label=None):
        g = 14; a = x0 + (420 - (n * w + (n - 1) * g)) / 2
        for i in range(n): box(a + i * (w + g), y, w, size, shade='blue' if i == pick else None)
        return a + pick * (w + g) + w / 2
    a = level(256, 1, 92, 0, 40); b = level(338, 4, 74, 1, 40); c = level(420, 7, 46, 3, 40)
    arrow([(a - 6, 298), (b + 6, 336)], 'blue', 2.8, curve=False); arrow([(b + 6, 380), (c, 418)], 'blue', 2.8, curve=False)
    badge(a + 72, 276, 1); badge(x0 + 418, 358, 2); badge(x0 + 446, 440, 3)
    lines(x0 + 478, 272, ['The index: emails in', 'order, like a phone book.'], 19); lines(x0 + 478, 424, ['It ends in a row number:', '"she is order 684,201"'], 19)
    d = level(520, 1, 92, 0, 40); e = level(602, 4, 74, 2, 40); f = level(684, 7, 46, 4, 40)
    arrow([(c + 4, 462), (c + 34, 490), (d + 10, 517)], 'blue', 2.8); arrow([(d + 6, 562), (e - 4, 600)], 'blue', 2.8, curve=False); arrow([(e, 644), (f, 682)], 'blue', 2.8, curve=False)
    badge(d + 72, 540, 4); badge(x0 + 418, 622, 5); badge(x0 + 446, 704, 6, 'green'); ring(f, 704, 36, 31, 'green', 3.2)
    lines(x0 + 478, 542, ['The table is kept in', 'row-number order, so', 'three more steps land', 'on the order itself.'], 19)
    write(x0 + 478, 726, '6 pages', 46, 'blue', bold=True)

    # the difference
    pen([(60, 772), (1540, 776)], 'grey', 1.4)
    write(60, 822, 'The wait, to scale', 28, bold=True)
    bars(60, 846, 1010, [('no index', 43.1, '42 to 45 ms', 'red')], 43.1, h=40); write(196, 932, 'index', 20, anchor='end')
    line(212, 908, 212, 944, 'blue', 2); write(230, 934, '0.006 to 0.007 ms', 20, 'blue', bold=True); arrow([(700, 962), (480, 978), (270, 972), (216, 950)], 'soft', 1.8); write(710, 968, 'Its true width is a sixth of a pixel. The line is drawn so you can find it.', 18, 'soft')

    # the price
    write(60, 1022, 'What you get, and what you pay', 28, bold=True)
    stat(60, 1044, 345, 142, '6,000×', 'quicker to find an order', '0.007 ms instead of 42 ms', 'blue', 50)
    stat(438, 1044, 345, 142, '6×', 'slower to load the table', '0.6 to 0.8 s became 4.2 to 4.5 s', 'red', 50)
    stat(816, 1044, 345, 142, '+35%', 'more disk', '98 MB became 132 MB', 'orange', 50)
    lines(1200, 1078, ['So index what you search by,', 'not every column. Each one', 'is paid for on every write.'], 21, 'ink', 1.42)
    write(60, 1222, 'Measured with SQLite 3.49 on an Apple M3, table already in memory, middle value of each run, 3 to 4 runs. Meera and her row number are invented.', 15.5, 'soft', tilt=0)
    return save('example-hand-marker')


def notebook():
    """Worked out: why a rare delay is not rare. A sum in the margin, a curve, a unit chart, the fix."""
    page('notebook', 1600, 1180, seed=12)
    pen([(112, 0), (112, 1180)], '#e58c8c', 1.6, .5)
    for y in (150, 590, 1030): S.append(f'<circle cx="52" cy="{y}" r="17" fill="#e4e0d4"/><path d="M36 {y - 5}a17 17 0 0 1 32 -2" stroke="#aaa492" stroke-width="2" fill="none"/>')
    t = 'Why "only 1% are slow" is bad news'; mark(150, 104, t, 66, head=True); write(150, 104, t, 66, head=True)
    write(152, 164, 'One page asks 100 small services for its parts. It is ready when the last part arrives.', 25, 'soft')

    # the picture of the problem
    write(150, 224, 'the page', 25, bold=True); box(150, 240, 128, 150)
    for i in range(3): hatch(rect(166, 258 + i * 42, 96, 28, 2), 'grey', 5, w=1)
    for i in range(9):
        y = 222 + i * 23; slow = i == 6; pen(smooth([(282, 314), (360, (314 + y) / 2 + rnd(5)), (440, y)]), 'red' if slow else 'blue', 1.9 if slow else 1.2)
        box(446, y - 8, 17, 16, 'red' if slow else 'blue', 'red' if slow else None, r=2)
    write(474, 366, 'this one is having a bad day', 25, 'red'); write(474, 400, '(1 in 100 of them do)', 21, 'soft'); lines(474, 238, ['99 answer quickly', 'and nobody notices'], 25, 'blue', 1.15)
    arrow([(566, 416), (430, 462), (270, 440), (220, 398)], 'red', 1.9); write(312, 498, 'so the whole page waits for it', 26, 'red')

    # the sum
    bx = 890; box(bx, 196, 640, 300, 'soft'); write(bx + 26, 238, 'working', 23, 'soft'); under(bx + 26, 238, 'working', 23, 'soft')
    write(bx + 26, 286, 'one part is quick', 25); write(bx + 330, 286, '= 0.99', 27)
    write(bx + 26, 330, 'all 100 are quick', 25); write(bx + 330, 330, '= 0.99 × 0.99 × 0.99 ...', 27)
    write(bx + 330, 374, '= 0.366', 27); s = '= 0.01 × 100 = 100% ??'
    write(bx + 26, 418, 'at least one is slow', 25); write(bx + 330, 418, '= 1 - 0.366', 27)
    mark(bx + 330, 466, '= 63.4%', 38); write(bx + 330, 466, '= 63.4%', 38, 'red', bold=True); ring(bx + 402, 454, 100, 32, 'red'); write(bx + 26, 466, 'nearly 2 pages in 3', 25, 'red')

    # the curve
    write(150, 556, 'It creeps up on you', 38, head=True)
    p = plot(206, 622, 590, 330, (0, 200), (0, 100), (0, 50, 100, 150, 200), (0, 25, 50, 75, 100), str, lambda v: f'{v}%')
    pairs = [(n, 100 * (1 - .99 ** n)) for n in range(0, 201, 2)]; area = [p.at(*q) for q in pairs]; hatch(area + [p.at(200, 0)], 'blue', 9, w=1, op=.45); p.curve(pairs, 'blue', 3)
    X, Y = p.dot(1, 1); arrow([(X + 92, Y - 52), (X + 44, Y - 42), (X + 9, Y - 9)], 'red', 1.7); write(X + 97, Y - 46, '1 part: 1%', 22, 'red')
    X, Y = p.dot(69, 50); line(X, Y, X, p.at(0, 0)[1], 'red', 1.4, (8, 7)); write(X + 22, Y + 34, '69 parts: a coin toss', 24, 'red')
    X, Y = p.dot(100, 63.4); write(X - 12, Y - 18, '100 parts: 63.4%', 24, 'red', anchor='end')
    X, Y = p.dot(200, 86.6); write(X - 6, Y - 16, '200 parts: 86.6%', 24, 'red', anchor='end')
    write(500, 1012, 'parts on one page', 22, 'soft', anchor='middle'); write(222, 612, 'pages that feel slow', 20, 'soft')

    # the unit charts
    write(890, 562, 'Out of 100 visitors', 38, head=True)
    grid(890, 624, 10, 10, 21, lambda c, r: 'red' if r * 10 + c < 63 else None, gap=5); write(890, 610, 'today', 25); write(890, 916, '63 wait', 32, 'red', bold=True)
    grid(1270, 624, 10, 10, 21, lambda c, r: 'red' if r * 10 + c < 1 else None, gap=5); write(1270, 610, 'with a second try', 25, 'green'); write(1270, 916, '1 waits', 32, 'green', bold=True)
    arrow([(1160, 742), (1205, 722), (1258, 738)], 'green', 2.6)
    box(890, 942, 640, 156, 'green'); tick(924, 976); write(950, 984, 'the fix: ask twice', 29, 'green', bold=True)
    lines(916, 1022, ['If a part is late, ask another copy. First answer wins.', 'Both slow: 0.01 × 0.01 = 0.0001. All 100 parts: about 1%.', 'Price: roughly 1 extra request in every 100.'], 22, 'ink', 1.36)
    write(152, 1056, '! only true if slow parts are independent.', 24, 'red'); write(176, 1084, 'If they share one tired database, asking twice hurts.', 24, 'red')
    write(150, 1144, 'Worked out, not measured. Assumes each part is slow 1% of the time and the second copy fails separately.', 19, 'soft', tilt=0)
    return save('example-hand-notebook')


def tree(x, y, s, c='green'):
    wash(oval(x, y - s, s * .55, s * .75), c, .55, 7); line(x, y, x + rnd(2), y - s * 1.1, 'ink', 1.4)


def isle(x, y, w):
    wash([(x - w / 2, y + 6), (x - w * .36, y - 12), (x, y - 17), (x + w * .34, y - 11), (x + w / 2, y + 6), (x, y + 13)], 'yellow', .75, 5); pen(smooth([(x - w / 2, y + 5), (x - w * .3, y - 11), (x, y - 16), (x + w * .32, y - 10), (x + w / 2, y + 5)]), 'ink', 1.4)


def tower(x, y, w, h, c, rows=4, cap=None):
    q = [(x - w / 2, y), (x - w / 2 + 1, y - h), (x + w / 2 - 1, y - h), (x + w / 2, y)]; wash(q, c, .6, 3); pen(q, 'ink', 1.6, 1)
    for i in range(rows): line(x - w * .3, y - h + (i + .7) * h / rows, x + w * .28, y - h + (i + .7) * h / rows, 'ink', 1)
    if cap: pen([(x - w / 2, y - h), (x, y - h - cap), (x + w / 2, y - h)], 'ink', 1.5, .5)


def ship(x, y, s=1, c='red'):
    q = [(x - 30 * s, y - 9 * s), (x + 32 * s, y - 10 * s), (x + 22 * s, y + 4 * s), (x - 22 * s, y + 4 * s)]; wash(q, c, .8, 2); outline(q, 'ink', 1.3, False); line(x, y - 10 * s, x + 1, y - 44 * s, 'ink', 1.3)
    z = [(x + 3, y - 42 * s), (x + 24 * s, y - 15 * s), (x + 3, y - 14 * s)]; wash(z, 'yellow', .5, 2); outline(z, 'ink', 1.1, False)


def sea():
    """Worked out: distance as a real sea, with every island at its true distance from Mumbai."""
    page('wash', 1600, 1180, seed=21)
    km = 1100 / 12855; home = 300; at = lambda d: home + d * km; Y = 520
    wash([(0, 175), (420, 205), (900, 170), (1600, 200), (1600, 500), (0, 505)], 'orange', .16, 36, 4, False); wash([(0, 330), (700, 300), (1600, 340), (1600, 520), (0, 520)], 'red', .12, 30, 4, False)
    wash(oval(1130, 318, 52), 'orange', .75, 6); pen(oval(1130, 318, 54, None, 1.05), 'ink', 1.2)
    for a, b, d, o in ((Y + 2, 660, 'blue', .5), (640, 820, 'blue', .62), (770, 968, '#2f5f8e', .62)): wash([(-30, a), (380, a + 5), (800, a - 3), (1230, a + 6), (1630, a), (1630, b), (1100, b + 16), (640, b - 8), (-30, b + 6)], d, o, 11, 4, False)
    for _ in range(38): x, y = random.uniform(20, 1560), random.uniform(Y + 14, Y + 64); pen(smooth([(x, y), (x + 9, y - 3), (x + 19, y), (x + 28, y - 3)]), '#ffffff', 1.6, .3, .75)
    write(60, 100, 'The sea between you and the server', 50, head=True)
    write(66, 156, "Light in a glass cable covers about 204 km each millisecond. Nothing you code makes it faster.", 23, 'soft')

    # home shore
    wash([(-30, Y - 34), (120, Y - 44), (250, Y - 26), (318, Y + 2), (300, Y + 26), (-30, Y + 40)], 'yellow', .8, 7); pen(smooth([(0, Y - 36), (120, Y - 43), (248, Y - 25), (316, Y + 3)]), 'ink', 1.8)
    gx = 112; gate = [(gx - 62, Y - 40), (gx - 62, Y - 128), (gx + 62, Y - 128), (gx + 62, Y - 40), (gx + 24, Y - 40), (gx + 24, Y - 84), (gx + 12, Y - 101), (gx, Y - 106), (gx - 12, Y - 101), (gx - 24, Y - 84), (gx - 24, Y - 40)]
    wash(gate, 'orange', .62, 3); outline(gate, 'ink', 1.8, False)
    for q in (-54, -22, 22, 54): pen([(gx + q - 8, Y - 128), (gx + q - 7, Y - 154), (gx + q, Y - 168), (gx + q + 7, Y - 154), (gx + q + 8, Y - 128)], 'ink', 1.5, .5); wash([(gx + q - 8, Y - 128), (gx + q - 7, Y - 154), (gx + q, Y - 168), (gx + q + 7, Y - 154), (gx + q + 8, Y - 128)], 'orange', .6, 2)
    line(gx - 62, Y - 114, gx + 62, Y - 115, 'ink', 1.2); tree(24, Y - 38, 40); tree(204, Y - 32, 34)
    # Asha and her phone
    ax = 254; pen(oval(ax, Y - 82, 9), 'ink', 1.7); pen([(ax, Y - 72), (ax - 2, Y - 44), (ax - 9, Y - 22)], 'ink', 1.8, .5); pen([(ax - 2, Y - 44), (ax + 8, Y - 20)], 'ink', 1.8, .5); pen([(ax, Y - 64), (ax + 15, Y - 66)], 'ink', 1.8, .4); box(ax + 15, Y - 78, 9, 16, 'ink', r=2); wash(rect(ax + 15, Y - 78, 9, 16, 2), 'blue', .9, 1)
    write(58, 318, 'Mumbai', 28, bold=True); write(206, 392, 'Asha taps a link', 20, 'soft')

    # islands, each at its true distance
    x = at(1935); isle(x, Y, 118); q = [(x - 13, Y - 16), (x - 8, Y - 80), (x - 4, Y - 126), (x, Y - 176), (x + 4, Y - 126), (x + 8, Y - 80), (x + 13, Y - 16)]; wash(q, 'violet', .6, 2); pen(q, 'ink', 1.5, .8); tower(x - 34, Y - 10, 18, 52, 'blue', 3); tower(x + 34, Y - 10, 18, 64, 'orange', 4)
    x = at(3904); isle(x, Y, 132)
    for q in (-36, 0, 36): tower(x + q, Y - 12, 20, 78, 'red', 5)
    q = [(x - 60, Y - 92), (x + 62, Y - 95), (x + 48, Y - 104), (x - 48, Y - 102)]; wash(q, 'violet', .8, 2); outline(q, 'ink', 1.5, False)
    x = at(6564); isle(x, Y, 160); tower(x - 48, Y - 12, 28, 74, 'orange', 3, 26); tower(x - 8, Y - 15, 30, 132, 'blue', 7, 22); tower(x + 34, Y - 13, 26, 100, 'violet', 5); tree(x + 64, Y - 10, 26)
    x = at(12855); isle(x, Y, 250); q = [(x - 76, Y - 14), (x - 76, Y - 70), (x + 62, Y - 72), (x + 62, Y - 12)]; wash(q, 'grey', .7, 3); outline(q, 'ink', 1.8, False)
    for i in range(6): line(x - 62 + i * 21, Y - 60, x - 62 + i * 21, Y - 26, 'ink', 1.5)
    tree(x - 100, Y - 8, 42); tree(x + 88, Y - 8, 50); tree(x + 112, Y - 4, 34); write(x - 6, Y - 84, 'the server', 20, 'soft', anchor='middle')
    for d, n, c, h in ((1935, 'Dubai', '1,935 km', 292), (3904, 'Singapore', '3,904 km', 360), (6564, 'Frankfurt', '6,564 km', 312), (12855, 'Virginia', '12,855 km', 362)): write(at(d), h, n, 26, bold=True, anchor='middle'); write(at(d), h + 25, c, 18, 'soft', anchor='middle')
    ship(1040, Y + 10, 1.1); ship(1210, Y + 4, .7, 'violet')
    for x, y in ((960, 262), (992, 246), (1014, 268), (1262, 262)): pen(smooth([(x - 11, y - 5), (x - 4, y - 7), (x, y), (x + 5, y - 7), (x + 12, y - 4)]), 'ink', 1.5, .3)

    # cables under the water
    for d, low, ms, c in ((1935, 606, '19 ms', '#fff3c4'), (3904, 684, '38 ms', '#fff3c4'), (6564, 768, '64 ms', '#ffd9a0'), (12855, 884, '126 ms', '#ffb28f')):
        a, b = home - 8, at(d); mid = (a + b) / 2; pts = smooth([(a, Y + 20), (a + (b - a) * .16, Y + (low - Y) * .74), (mid, low), (b - (b - a) * .16, Y + (low - Y) * .74), (b, Y + 16)]); arrow(pts, c, 3, 12, curve=False)
        write(mid, low - 12, ms, 28 if d > 9000 else 24, '#ffffff', anchor='middle', bold=True)
    write(850, 918, 'there and back, once', 21, '#ffffff', anchor='middle')
    for x, y in ((1330, 760), (1372, 782), (560, 872)): q = smooth([(x - 18, y), (x - 4, y - 9), (x + 12, y), (x - 4, y + 9), (x - 18, y)]); pen(q, '#cfe2ee', 1.6, .3); pen([(x + 11, y), (x + 22, y - 8), (x + 21, y + 8), (x + 11, y)], '#cfe2ee', 1.6, .3)

    # what it means
    write(60, 1026, 'A first visit makes the trip 3 times', 27, bold=True); write(60, 1060, 'open the line, agree a secret, ask for the page', 20, 'soft')
    for i, (n, v, c) in enumerate((('Dubai', 57, 'green'), ('Singapore', 115, 'yellow'), ('Frankfurt', 193, 'orange'), ('Virginia', 378, 'red'))):
        xx, yy, L = 762, 1002 + i * 30, v * .82; r = rect(xx, yy, L, 20, 3); wash(r, c, .85, 2); outline(r, 'ink', 1.3, False); write(xx - 12, yy + 17, n, 19, anchor='end'); write(xx + L + 12, yy + 17, f'{v} ms', 19, bold=True)
    box(1186, 1000, 354, 108, 'green'); lines(1206, 1036, ['Keep a copy in Mumbai and', 'the sea is gone. That is why', 'content networks exist.'], 21, 'ink', 1.38)
    write(60, 1154, 'Straight-line distances, so these are the best possible times. Real cables are longer. First visit: TCP, TLS 1.3, then the request.', 17.5, 'soft', tilt=0)
    return save('example-hand-wash')


if __name__ == '__main__':
    for n in sys.argv[1:] or ['marker', 'notebook', 'wash']: {'marker': marker, 'notebook': notebook, 'wash': sea}[n]()
