"""Five finished pictures, one per medium. Run: python examples_hand.py marker notebook wash warli woodblock
Every number here was measured, published or worked out; the source is written at the foot of each picture."""
import sys
import hand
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


def bush(x, y, s, c='green'):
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
    line(gx - 62, Y - 114, gx + 62, Y - 115, 'ink', 1.2); bush(24, Y - 38, 40); bush(204, Y - 32, 34)
    # Asha and her phone
    ax = 254; pen(oval(ax, Y - 82, 9), 'ink', 1.7); pen([(ax, Y - 72), (ax - 2, Y - 44), (ax - 9, Y - 22)], 'ink', 1.8, .5); pen([(ax - 2, Y - 44), (ax + 8, Y - 20)], 'ink', 1.8, .5); pen([(ax, Y - 64), (ax + 15, Y - 66)], 'ink', 1.8, .4); box(ax + 15, Y - 78, 9, 16, 'ink', r=2); wash(rect(ax + 15, Y - 78, 9, 16, 2), 'blue', .9, 1)
    write(58, 318, 'Mumbai', 28, bold=True); write(206, 392, 'Asha taps a link', 20, 'soft')

    # islands, each at its true distance
    x = at(1935); isle(x, Y, 118); q = [(x - 13, Y - 16), (x - 8, Y - 80), (x - 4, Y - 126), (x, Y - 176), (x + 4, Y - 126), (x + 8, Y - 80), (x + 13, Y - 16)]; wash(q, 'violet', .6, 2); pen(q, 'ink', 1.5, .8); tower(x - 34, Y - 10, 18, 52, 'blue', 3); tower(x + 34, Y - 10, 18, 64, 'orange', 4)
    x = at(3904); isle(x, Y, 132)
    for q in (-36, 0, 36): tower(x + q, Y - 12, 20, 78, 'red', 5)
    q = [(x - 60, Y - 92), (x + 62, Y - 95), (x + 48, Y - 104), (x - 48, Y - 102)]; wash(q, 'violet', .8, 2); outline(q, 'ink', 1.5, False)
    x = at(6564); isle(x, Y, 160); tower(x - 48, Y - 12, 28, 74, 'orange', 3, 26); tower(x - 8, Y - 15, 30, 132, 'blue', 7, 22); tower(x + 34, Y - 13, 26, 100, 'violet', 5); bush(x + 64, Y - 10, 26)
    x = at(12855); isle(x, Y, 250); q = [(x - 76, Y - 14), (x - 76, Y - 70), (x + 62, Y - 72), (x + 62, Y - 12)]; wash(q, 'grey', .7, 3); outline(q, 'ink', 1.8, False)
    for i in range(6): line(x - 62 + i * 21, Y - 60, x - 62 + i * 21, Y - 26, 'ink', 1.5)
    bush(x - 100, Y - 8, 42); bush(x + 88, Y - 8, 50); bush(x + 112, Y - 4, 34); write(x - 6, Y - 84, 'the server', 20, 'soft', anchor='middle')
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


def runner(x, y, n, c='ink', h=42, flip=False):
    """A carrier with a numbered pot on the head."""
    person(x, y, h, 'walk', c, flip=flip); badge(x, y - h * 1.32, n, c, 13)


def warli():
    """Worked out: six packets sent 20 ms apart over a 50 ms road, and the third one lost. Down the page is time, to scale."""
    page('warli', 1600, 2060, seed=9); border(); k, y0 = 1.9, 392; step = lambda x, y, n: badge(x, y, n, 'yellow', 15); Y = lambda t: y0 + t * k
    write(86, 118, 'TCP and UDP: one lost packet', 50, head=True)
    write(88, 158, 'A music server sends six packets to a phone. Each packet holds 20 ms of the song, and the road takes 50 ms. Packet 3 gets lost.', 19.5, 'soft')
    badge(102, 196, 1, 'ink', 13); write(126, 202, 'to', 18, 'soft'); badge(166, 196, 6, 'ink', 13); write(190, 202, 'are the packets, in order', 18.5); step(478, 196, 'A'); write(504, 202, 'to', 18, 'soft'); step(544, 196, 'H'); write(570, 202, 'are the steps, explained further down', 18.5)
    for t in range(0, 401, 100): line(150, Y(t), 806 if t > 200 else 1520, Y(t), 'grey', 1, (5, 11)); write(138, Y(t) + 6, f'{t} ms', 17, 'soft', anchor='end')
    pots = [0, 20, 40, 60, 80, 100]
    for sx, name, say, t0 in ((196, 'TCP', 'nothing lost, nothing out of order', 150), (940, 'UDP', 'send it and keep going', 50)):
        px = sx + 400; write(sx - 106 if sx < 500 else sx - 40, 262, name, 40, 'yellow', bold=True); write(sx + 4 if sx < 500 else sx + 70, 262, say, 21, 'soft')
        for x, who in ((sx, 'server'), (px, 'phone')): hut(x - 34, Y(0) - 12, 68, 40); write(x + 58, Y(0) - 26, who, 19); pen([(x, Y(0)), (x, Y(404 if sx < 500 else 210))], 'ink', 3.4)
        at = lambda t, f: (sx + 400 * f, Y(t + 50 * f)); back = lambda t, f: (px - 400 * f, Y(t + 50 * f))
        for i, d in enumerate(pots):
            t = t0 + d; f = (.47, .3, .42, .6, .76, .34)[i]
            if i == 2: arrow([at(t, .01), at(t, .3)], 'red', 1.8, 1); x, y = at(t, .42); person(x - 44, y + 6, 40, 'fallen', 'red'); badge(x, y, 3, 'red', 13); write(x + 19, y + 9, 'lost', 17, 'red', bold=True); continue
            arrow([at(t, .01), at(t, .985)], 'soft', 1.6, 10); runner(*at(t, f), i + 1)
        if sx < 500:  # hello first, then the wait
            for t, w, g in ((0, 'hello', back), (50, 'hello, I hear you', at), (100, 'good. send the song', back)): arrow([g(t, .01), g(t, .985)], 'yellow', 2, 11); a, b = g(t, .5); write(a, b - 13, w, 18, 'yellow', anchor='middle', tilt=13.4 if g is at else -13.4)
            for i, t in enumerate((260, 280, 300)): arrow([back(t, .02), back(t, .985)], 'yellow', 1.7, 10); a, b = back(t, .54 + .15 * i); person(a, b, 30, 'walk', 'yellow', flip=True)
            write(sx + 10, Y(284), 'still need 3', 18.5, 'yellow'); arrow([at(350, .01), at(350, .985)], 'ink', 2.4, 13); runner(*at(350, .46), 3, 'yellow', 46); write(sx + 12, Y(392), '3 sent again', 19, 'yellow')
            for t, n in ((200, 1), (220, 2)): badge(px + 40, Y(t), n, 'ink', 14)
            for t, n in ((260, 4), (280, 5), (300, 6)): outline(oval(px + 26, Y(t), 14, start=0), 'soft', 1.6); write(px + 26, Y(t) + 6, n, 16, 'soft', anchor='middle', tilt=0)
            lines(px + 52, Y(272), ['4, 5 and 6 are', 'here, but must', 'wait for 3'], 18, 'soft', 1.3)
            for q in ((px + 34, 5, 'A'), (sx - 32, 50, 'B'), (px + 34, 105, 'C'), (sx - 32, 150, 'D'), (sx - 32, 188, 'E'), (px + 72, 316, 'F'), (sx - 32, 350, 'G')): step(q[0], Y(q[1]), q[2])
            step(px + 40, Y(400) + 40, 'H'); write(px + 64, Y(400) + 47, 'plays on, in order', 18, 'yellow')
            for i in range(4): badge(px + 40 + i * 33, Y(400), i + 3, 'yellow' if i == 0 else 'ink', 14)
            arrow([(px + 204, Y(222)), (px + 204, Y(392))], 'red', 2.4, 11, both=True); write(px + 62, Y(236), '180 ms', 25, 'red', bold=True); write(px + 62, Y(248), 'of silence', 19, 'red')
        else:
            arrow([back(0, .01), back(0, .985)], 'yellow', 2, 11); a, b = back(0, .5); write(a, b - 13, 'send the song', 18, 'yellow', anchor='middle', tilt=-13.4)
            for t, n in ((100, 1), (120, 2), (160, 4), (180, 5), (200, 6)): badge(px + 40, Y(t), n, 'ink', 14)
            outline(oval(px + 40, Y(140), 14, start=0), 'red', 1.8); lines(px + 64, Y(137), ['3 never comes:', '20 ms missing'], 17.5, 'red', 1.3); write(px + 66, Y(203), 'done', 22, 'yellow', bold=True); [step(a, Y(b), c) for a, b, c in ((px + 34, 5, 'A'), (sx - 32, 50, 'B'), (sx - 32, 90, 'C'), (px + 148, 200, 'D'))]
    # which one to pick: the space UDP saved
    write(856, 870, 'Who uses which?', 32, bold=True)
    for x, head, rows in ((856, 'Missing is worse: TCP', (('gmail', 'email'), ('github', 'code, over SSH'), ('postgresql', 'database queries'), ('spotify', 'songs, over HTTP'))), (1200, 'Late is worse: UDP', (('zoom', 'video calls'), ('discord', 'voice chat'), ('steam', 'online games'), ('cloudflare', 'name lookups (DNS)')))):
        write(x, 914, head, 23, 'yellow', bold=True)
        for i, (l, q) in enumerate(rows): z = 46 if l == 'zoom' else 30; logo(f'node_modules/simple-icons/icons/{l}.svg', x + 15 - z / 2, 949 + i * 44 - z / 2, z, T['ink']); write(x + 44, 956 + i * 44, q, 20)
    lines(856, 1134, ['HTTP/3 takes both: QUIC runs on UDP and resends lost', 'packets itself, so one loss only holds up its own stream.'], 18.5, 'soft', 1.4)
    # every step in words
    pen([(84, 1226), (1516, 1224)], 'ink', 2); write(88, 1272, 'TCP, step by step', 28, 'yellow', bold=True); write(1060, 1272, 'UDP, step by step', 28, 'yellow', bold=True); pen([(1028, 1250), (1028, 1670)], 'soft', 1.4)
    tcp = (('A', 'Say hello', 'The phone asks to connect (SYN).', 'No music can move yet.'), ('B', 'Hello back', 'The server agrees (SYN-ACK).', 'Both now know the other can hear.'), ('C', 'Ask for the song', 'The phone confirms (ACK) and asks.', '100 ms went on greetings.'), ('D', 'Send six packets', 'Each has a number, so the phone', 'can put them back in order.'),
           ('E', 'One goes missing', 'A busy router drops packet 3.', 'Nobody tells the server.'), ('F', 'The phone notices', '4, 5 and 6 come without 3. Each time', 'it repeats: "I still need 3".'), ('G', 'Send 3 again', 'Three repeats in a row are the sign.', 'The server resends only packet 3.'), ('H', 'Play in order', '3 fills the hole, so 3, 4, 5 and 6 are', 'handed over together. Nothing is lost.'))
    udp = (('A', 'Just ask', 'No greeting. The request itself', 'is the first packet.'), ('B', 'Send six packets', 'The server sends them and forgets', 'them. It keeps no copies to resend.'), ('C', 'One goes missing', 'Packet 3 is dropped here too.', 'UDP does not notice or ask again.'), ('D', 'Play what came', 'The app skips the gap: 20 ms of', 'sound is gone, but nothing waits.'))
    for i, (n, t, a, b) in enumerate(tcp + udp): x, y = 104 + (i // 4) * 474 + (24 if i > 7 else 0), 1316 + (i % 4) * 92; step(x, y - 7, n); write(x + 30, y, t, 22, bold=True); lines(x + 30, y + 27, [a, b], 18, 'soft', 1.32)
    # the same story in numbers
    pen([(84, 1696), (1516, 1694)], 'ink', 2); write(430, 1732, 'TCP', 25, 'yellow', bold=True); write(1000, 1732, 'UDP', 25, 'yellow', bold=True)
    for i, (what, a, b, u) in enumerate((('first packet is heard', 200, 100, ' ms'), ('last packet is heard', 400, 200, ' ms'), ('longest wait between packets', 180, 40, ' ms'), ('header on every packet', 20, 8, ' bytes'), ('packets missing at the end', 0, 1, ''))):
        yy = 1770 + i * 45; write(88, yy, what, 20.5)
        for x, v in ((430, a), (1000, b)):
            if u == ' ms': q = rect(x, yy - 20, v * 1.02, 24, 1); hatch(q, 'ink', 5.5, 62, 1.7); outline(q, 'ink', 1.6, False); w = v * 1.02
            elif u: w = v * 15; S.extend(f'<path d="M{x + j * 15:.0f} {yy + 2}l6.5 -20l6.5 20z" fill="{col("ink")}"/>' for j in range(v))
            else: w = 26 if v else -12; person(x + 14, yy + 6, 32, 'fallen', 'red') if v else None; w = 46 if v else -14
            write(x + w + 14, yy, f'{v}{u}' if u or v else 'none', 21, 'yellow', bold=True)
    write(88, 1998, 'Worked out, not measured: 50 ms each way, fast resend after three repeat requests (RFC 5681). Least header sizes from RFC 9293 and 768.', 16.5, 'soft', tilt=0)
    return save('example-hand-warli')


def fuji(x, y, w, h):
    p = smooth([(x - w / 2, y), (x - w * .2, y - h * .5), (x - w * .05, y - h), (x + w * .05, y - h * .99), (x + w * .2, y - h * .5), (x + w / 2, y)]); press(p, '#6d86a0'); snow = [(x - w * .125, y - h * .72), (x - w * .05, y - h), (x + w * .05, y - h * .99), (x + w * .125, y - h * .72), (x + w * .07, y - h * .8), (x + w * .03, y - h * .66), (x - w * .02, y - h * .79), (x - w * .07, y - h * .64)]
    S.append(f'<path d="M{"L".join(f"{a:.1f} {b:.1f}" for a, b in snow)}Z" fill="#fbf6e8"/>'); pen(p, 'ink', 2, .5)


def cargo(x, y, n='', c='yellow', s=.4):
    """A river boat with one numbered crate."""
    q = smooth([(x - 92 * s, y - 34 * s), (x - 60 * s, y - 6 * s), (x, y + 4 * s), (x + 62 * s, y - 6 * s), (x + 98 * s, y - 40 * s)]) + smooth([(x + 98 * s, y - 40 * s), (x + 52 * s, y - 22 * s), (x, y - 16 * s), (x - 52 * s, y - 20 * s), (x - 92 * s, y - 34 * s)])
    if n: r = rect(x - 14, y - 34, 28, 28, 2); press(r, T['paper'], (0, 0)); outline(r, 'ink', 1.5, False); write(x, y - 14, n, 18, anchor='middle', bold=True, tilt=0)
    press(q, c, (0, 0)); pen(q, 'ink', 1.5, .2)


def store(x, y, w, h, name, sub='', c='blue', mark=None):
    """A storehouse standing on y: white walls, heavy tiled roof, its name on the wall."""
    wall = rect(x, y - h, w, h, 1); press(wall, '#fbf6e8', (0, 0)); outline(wall, 'ink', 2, False)
    roof = [(x - 18, y - h + 4), (x + 8, y - h - 30), (x + w - 8, y - h - 30), (x + w + 18, y - h + 4)]; S.append(f'<path d="M{"L".join(f"{a} {b}" for a, b in roof)}Z" fill="{col(c)}"/>'); outline(roof, 'ink', 2.2, False)
    for i in range(1, int(w / 14)): a = x + 8 + (w - 16) * i / int(w / 14); pen([(a, y - h - 28), (a + (a - x - w / 2) * .16, y - h + 2)], '#8fb3c4', 1.2, .1)
    write(x + w / 2, y - (h * .5 if sub else 18 if mark else h * .36), name, 22, anchor='middle', bold=True, tilt=0); write(x + w / 2, y - h * .18, sub, 17, 'soft', anchor='middle', tilt=0) if sub else None
    if mark: logo(mark[0], x + w / 2 - mark[2] / 2, y - h + 14, mark[2], mark[1])


def woodblock():
    """Published facts plus sums: the road a song takes, and what each sound quality costs."""
    page('woodblock', 1600, 1700, seed=4); si = 'node_modules/simple-icons/icons/'; step = lambda x, y, n: badge(x, y, n, 'red', 17)
    bokashi(0, -20, 1600, 300, '#c9573a', op=.55); bokashi(0, 300, 1600, 344, '#e9c98f', True, .7); fuji(236, 640, 470, 300)
    logo(si + 'spotify.svg', 66, 50, 72, '#14202e'); write(156, 108, 'How a song reaches your ear', 62, head=True); write(66, 156, 'Spotify, from the tap to the sound. A song is a file, and it arrives in pieces of 512 kB.', 24)
    # the river: the road for audio
    river = smooth([(150, 640), (430, 646), (760, 640), (1100, 648), (1700, 640)]) + [(1900, 640), (1900, 850), (1700, 850)] + smooth([(1620, 850), (1100, 846), (700, 852), (430, 836), (250, 770), (150, 640)]); press(river, '#3f7194', (0, 0)); pen(smooth([(150, 640), (430, 646), (760, 640), (1100, 648), (1610, 640)]), 'ink', 2.2); pen(smooth([(150, 640), (250, 770), (430, 836), (700, 852), (1100, 846), (1610, 850)]), 'ink', 2.2)
    for r in range(3):
        x = 330 + rnd(50)
        while x < 1580: L = random.uniform(50, 130); yy = 668 + r * 14; pen(smooth([(x, yy), (x + L * .3, yy - 4), (x + L * .7, yy + 3), (x + L, yy)]), random.choice(('#8fb3c4', 'blue')), 1.6, .3); x += L + random.uniform(60, 160)
    store(96, 640, 214, 96, 'Storage', 'one file per quality', 'red')
    for x, n, f, c in ((500, 'Akamai', si + 'akamai.svg', '#0096D6'), (668, 'AWS', 'node_modules/devicon/icons/amazonwebservices/amazonwebservices-original.svg', None), (836, 'Fastly', si + 'fastly.svg', '#FF282D')): store(x, 640, 132, 104, n, mark=(f, c, 42))
    write(500, 490, 'CDN: copies on servers near you', 23, bold=True); arrow([(330, 588), (400, 566), (476, 588)], 'ink', 2.4, 13); write(396, 545, 'copied', 19)
    # the phone and what it asks for
    ph = rect(1330, 276, 190, 366, 24); press(ph, 'ink', (0, 0)); sc = rect(1344, 302, 162, 306, 10); press(sc, '#fbf6e8', (0, 0))
    for i in range(13): h = 16 + 34 * abs(math.sin(i * 1.7)); pen([(1360 + i * 10.8, 416 - h), (1360 + i * 10.8, 416 + h)], 'red' if i < 4 else 'grey', 5, .2)
    write(1425, 360, 'now playing', 18, 'soft', anchor='middle', tilt=0); write(1425, 502, '3:30', 30, anchor='middle', bold=True, tilt=0); pen([(1362, 526), (1488, 526)], 'grey', 4, .2); pen([(1362, 526), (1392, 526)], 'red', 5, .2); write(1425, 562, '9 pieces', 19, anchor='middle', tilt=0); write(1425, 586, '2 are here', 17, 'soft', anchor='middle', tilt=0)
    store(800, 392, 200, 84, 'Backend', 'knows every song', 'green'); logo(si + 'spotify.svg', 1411, 312, 28, '#1DB954')
    arrow([(1318, 366), (1170, 326), (1026, 342)], 'ink', 2.4, 13); step(1070, 292, 1); write(1096, 299, 'Where is this song?', 20)
    arrow([(1026, 380), (1170, 392), (1318, 412)], 'ink', 2.4, 13); step(1070, 424, 2); write(1096, 431, 'At this address', 21)
    arrow([(1318, 520), (1170, 548), (1000, 586)], 'ink', 2.4, 13); step(1070, 500, 3); write(1096, 507, 'Fetch piece 1', 21)
    for i in range(9): cargo(1270 - i * 78, 760, 9 - (8 - i) if i > 8 else i + 1, 'red' if i < 2 else 'yellow')
    for i in range(3): cargo(560 - i * 62, 762 - i * 6, '', '#8fb3c4', .28)
    step(662, 806, 4); write(690, 813, 'One song at 160 kbit/s: 4.2 MB, so 9 boats', 22, '#fbf6e8', bold=True); write(300, 742, 'next song,', 18, '#fbf6e8'); write(330, 764, 'already', 18, '#fbf6e8'); write(346, 786, 'loading', 18, '#fbf6e8')
    # the waves: how much data per second each quality needs, exactly half a pixel per kbit/s
    write(66, 912, 'Better sound is a bigger wave', 34, head=True); base = 1130
    for X, n, w in ((262, 24, 74), (396, 96, 130), (570, 160, 176), (772, 320, 296)): breaker(X, base, n * .62, w)
    pen([(66, base), (1080, base)], 'ink', 1.8)
    cols = (300, 460, 660, 925); table = (('kbit/s', '24', '96', '160', '320'), ('a 3:30 song', '0.6 MB', '2.5 MB', '4.2 MB', '8.4 MB'), ('boats of 512 kB', '2', '5', '9', '17'), ('one boat plays for', '171 s', '43 s', '26 s', '13 s'))
    for i, (x, n) in enumerate(zip(cols, ('Low', 'Normal', 'High', 'Very high'))): write(x, base + 28, n, 20, 'red', anchor='middle', bold=True)
    for r, row in enumerate(table): write(66, base + 60 + r * 30, row[0], 19, 'soft'); [write(x, base + 60 + r * 30, v, 21, anchor='middle', bold=r == 0) for x, v in zip(cols, row[1:])]
    write(66, base + 188, 'Lossless goes up to 24-bit, 44.1 kHz. Its size changes from song to song, so it is not drawn.', 18, 'soft')
    # what goes back, and what breaks
    pen([(1112, 900), (1112, 1326)], 'ink', 1.4); arrow([(1425, 654), (1444, 770), (1436, 884)], 'ink', 2.8, 14); step(1160, 906, 5); write(1188, 914, 'The phone reports back', 25, bold=True)
    write(1144, 982, '8 million', 46, 'red', bold=True); write(1144, 1010, 'app events a second at the busiest', 19.5); write(1144, 1034, 'moment, about 70 TB a day (2021)', 19.5)
    write(1144, 1090, 'When does it stutter?', 25, bold=True); lines(1144, 1120, ['When the next boat takes longer to', 'arrive than the last one takes to play.'], 19.5, 'ink', 1.32)
    write(1144, 1216, '6 to 10%', 46, 'red', bold=True); lines(1144, 1246, ['fewer stutters after servers changed how', 'they pace the boats (TCP BBR, 2018)'], 19.5, 'ink', 1.32)
    pen([(66, 1358), (1534, 1356)], 'ink', 1.4); write(66, 1404, 'What happens at each step', 34, head=True)
    for i, (n, ic, t, a, b) in enumerate((('', 'file-music', 'Before you press play', 'The label sends one FLAC file. Spotify', 'makes one per quality, copied near you.'), (1, 'circle-play', 'You tap play', 'The app does not have the song yet, so it', 'asks the backend where the files are.'), (2, 'map-pin', 'The backend answers', 'It points at a file on a CDN, at the quality', 'your plan, settings and network allow.'),
            (3, 'download', 'The app fetches a piece', 'Not the whole song: an HTTP range request', 'for the next 512 kB, then the one after.'), (4, 'audio-lines', 'Sound comes out', 'The phone decodes piece 1 while the others', 'are still sailing. The next song loads early.'), (5, 'chart-line', 'The phone reports back', 'Plays, skips and stutters become events.', 'They shape what Home offers you next.'))):
        x, y = 66 + (i % 3) * 500, 1446 + (i // 3) * 112; logo(f'node_modules/lucide-static/icons/{ic}.svg', x, y - 24, 46, T['ink']); step(x + 82, y - 12, n) if n else None; write(x + (108 if n else 64), y - 5, t, 23, bold=True); lines(x + 64, y + 24, [a, b], 18.5, 'soft', 1.35)
    write(66, 1666, 'Facts: Spotify Engineering 2018, 2020, 2021, and Spotify Support. Sizes worked out from them. Simplified, not an official diagram.', 17, 'soft', tilt=0)
    return save('example-hand-woodblock')


if __name__ == '__main__':
    pictures = {'marker': marker, 'notebook': notebook, 'wash': sea, 'warli': warli, 'woodblock': woodblock}
    for n in sys.argv[1:] or pictures: pictures[n]()
