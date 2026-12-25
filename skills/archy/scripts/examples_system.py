"""A detailed architecture in the house style: one real system, every part named, every step numbered and explained.
Run: python examples_system.py   Facts and their sources are listed at the foot of the picture."""
from draw import *
W, H = 2000, 1610; PUR = '#8250df'; S.clear(); random.seed(7)
HEX = dict(spotify='#1DB954', akamai='#0096D6', fastly='#FF282D', googlepubsub='#4285F4', googledataflow='#4285F4', googlebigquery='#669DF6', kubernetes='#326CE5', envoyproxy='#AC6199')


def pic(name, x, y, s, c=INK):
    """An official logo if there is one, else a plain glyph."""
    if name in HEX: svg = open(f'node_modules/simple-icons/icons/{name}.svg').read().replace('<svg ', f'<svg fill="{HEX[name]}" ', 1)
    elif name in ('amazonwebservices', 'grpc'): svg = open(f'node_modules/devicon/icons/{name}/{name}-{'plain' if name == 'grpc' else 'original'}.svg').read()
    else: svg = open(f'node_modules/lucide-static/icons/{name}.svg').read().replace('currentColor', c)
    S.append(f'<image x="{x}" y="{y}" width="{s}" height="{s}" href="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"/>')


def part(x, y, w, icon, name, job, c=INK, h=78):
    rect(x, y, w, h, c=c); pic(icon, x + 15, y + h / 2 - 20, 40, c); text(x + 67, y + h / 2 - 4, name, 18, head=True); text(x + 67, y + h / 2 + 18, job, 13.5, MUTED)


def num(x, y, n, c): S.append(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}" stroke="#fff" stroke-width="3"/>'); text(x, y + 6, n, 17, '#fff', head=True, anchor='middle')


def label(x, y, s, c):
    w = len(s) * 7.6 + 20; S.append(f'<rect x="{x - w / 2}" y="{y - 14}" width="{w}" height="28" rx="14" fill="#fff" stroke="{c}" stroke-width="1.8"/>'); text(x, y + 5, s, 13.5, c, bold=True, anchor='middle')


def hatched(x, y, w, h, c):
    """A small filled bar with exact size."""
    rect(x, y, w, h, c=c, hatch=c) if w > 16 else S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')


pic('spotify', 60, 40, 68); text(148, 84, 'How a song reaches your ear', 48, head=True); text(150, 118, 'Spotify, from the studio file to your headphones. Follow the numbers.', 21, MUTED)
for i, (t, c) in enumerate((('audio', GREEN), ('questions and answers', BLUE), ('what you played', PUR))): x = 1330 + (0, 120, 370)[i]; arrow([(x, 84), (x + 38, 84)], c); text(x + 48, 90, t, 16, c, bold=True)

# zones
for x, y, w, h, t in ((60, 160, 290, 340, 'Record label'), (450, 160, 710, 770, 'Spotify cloud'), (1262, 160, 250, 340, 'CDN near you'), (1620, 160, 320, 770, 'Your phone')): rect(x, y, w, h, '#f4f4f4'); text(x + 20, y + 36, t, 23, head=True)
for y, h, t, c in ((212, 288, 'Audio files', GREEN), (524, 190, 'Services that answer the app', BLUE), (738, 172, 'Data platform', PUR)): rect(472, y, 666, h, '#fff', c); text(490 if c != PUR else 1120, y + 28, t, 16.5, c, bold=True, anchor='start' if c != PUR else 'end')

# 1 and 2: the files, made before anyone presses play
part(80, 236, 250, 'mic', 'Artist', 'records the song'); part(80, 372, 250, 'file-music', 'Master file', 'FLAC, up to 24-bit', GREEN); arrow([(205, 314), (205, 372)])
part(490, 372, 212, 'settings', 'Encoder', 'one file per quality', GREEN); arrow([(330, 411), (490, 411)], GREEN); label(400, 411, 'upload', GREEN); num(400, 376, 1, GREEN)
rect(790, 250, 330, 232, c=GREEN); arrow([(702, 411), (790, 411)], GREEN); num(746, 376, 2, GREEN); text(806, 278, 'Stored files, by kbit/s', 15.5, bold=True)
for i, (n, v) in enumerate((('Low', 24), ('Normal', 96), ('High', 160), ('Very high', 320))): y = 292 + i * 36; text(886, y + 17, n, 14.5, anchor='end'); hatched(898, y, v * .52, 22, GREEN); text(908 + v * .52, y + 17, v, 15, bold=True)
text(886, 453, 'Lossless', 14.5, anchor='end'); path('M898 436 H1064', GREEN, 1.8, '6 6'); path('M898 458 H1064', GREEN, 1.8, '6 6'); text(981, 453, 'size varies', 14, MUTED, anchor='middle')

# the CDN
for i, (l, n, j_) in enumerate((('akamai', 'Akamai', 'CDN partner'), ('amazonwebservices', 'AWS', 'CDN partner'), ('fastly', 'Fastly', 'CDN partner'))): part(1280, 216 + i * 92, 214, l, n, j_, GREEN, 76)
arrow([(1120, 440), (1262, 440)], GREEN); label(1200, 440, 'copied', GREEN)

# the phone
rect(1640, 214, 280, 128, c=GREEN); text(1656, 242, 'Buffer', 18, head=True); text(1726, 242, '9 pieces of 512 kB', 13.5, MUTED)
for i in range(9): rect(1656 + i * 28, 258, 23, 34, c=GREEN, hatch=GREEN if i < 4 else None)
text(1656, 326, '4 are here, 5 to come', 14, MUTED)
part(1640, 378, 280, 'audio-lines', 'Decoder', 'pieces back into sound', GREEN, 72); arrow([(1780, 342), (1780, 378)], GREEN); part(1640, 486, 280, 'headphones', 'Your ear', 'the song plays', INK, 72); arrow([(1780, 450), (1780, 486)], GREEN); num(1812, 468, 7, GREEN)
part(1640, 594, 280, 'spotify', 'Spotify app', 'you tap play', BLUE, 86); part(1640, 790, 280, 'list-music', 'Listening log', 'plays, skips, stutters', PUR, 78); arrow([(1780, 680), (1780, 790)], PUR)
arrow([(1640, 250), (1512, 250)], BLUE); label(1566, 250, 'next piece?', BLUE); num(1566, 215, 5, BLUE); arrow([(1512, 312), (1640, 312)], GREEN); label(1566, 312, '512 kB', GREEN); num(1566, 347, 6, GREEN)

# the services
for i, (ic, n, j_) in enumerate((('house', 'Home', 'picks for you'), ('search', 'Search', 'finds songs'), ('map-pin', 'Song lookup', 'where files are'))): part(490 + i * 214, 566, 202, ic, n, j_, BLUE)
text(490, 690, 'Built with', 14, MUTED)
for x, l, n in ((572, 'kubernetes', 'Kubernetes'), (790, 'envoyproxy', 'Envoy')): pic(l, x, 672, 26); text(x + 33, 690, n, 14.5, bold=True)
pic('grpc', 706, 656, 58)
text(1120, 690, 'thousands of small services', 14, MUTED, anchor='end')
arrow([(1640, 616), (1120, 616)], BLUE); label(1400, 616, 'where is this song?', BLUE); num(1300, 616, 3, BLUE); arrow([(1138, 662), (1640, 662)], BLUE); label(1400, 662, 'at this address', BLUE); num(1315, 662, 4, BLUE)

# the data platform, right to left
for i, (l, n, j_) in enumerate((('googlebigquery', 'BigQuery', 'data warehouse'), ('googledataflow', 'Dataflow', 'processes events'), ('googlepubsub', 'Pub/Sub', 'queue per event'))): part(490 + i * 222, 790, 190, l, n, j_, PUR)
arrow([(1640, 829), (1124, 829)], PUR); label(1400, 829, 'events', PUR); num(1348, 829, 8, PUR); arrow([(934, 829), (902, 829)], PUR); arrow([(712, 829), (680, 829)], PUR); arrow([(585, 790), (585, 714)], PUR); label(668, 752, 'better picks', PUR); num(585, 752, 9, PUR)

# numbers beside the picture
rect(60, 524, 290, 406, c=INK); text(80, 560, 'How big is it?', 21, head=True)
for y, n, a, b, c in ((612, '1 trillion', 'events a day, and more', '(2024)', PUR), (730, '512 kB', 'a typical piece of audio', '(2018)', GREEN), (848, '6 to 10%', 'less stutter after servers', 'switched to TCP BBR (2018)', RED)): text(80, y, n, 34, c, head=True); text(80, y + 26, a, 15, MUTED); text(80, y + 46, b, 15, MUTED)

# every step in words
text(60, 984, 'What happens at each step', 27, head=True)
steps = (('Deliver the master', 'The label sends one FLAC file, untouched.', 'Spotify does every conversion itself.', GREEN), ('Make a file per quality', 'Each quality is encoded and stored as its own file,', 'then copied to servers around the world.', GREEN), ('You tap play', 'The app does not hold the song yet. It asks', 'the backend which file to fetch, and from where.', BLUE),
         ('Get the address', 'The answer points at a file on a CDN, at the', 'quality your plan, settings and network allow.', BLUE), ('Ask for one piece', 'The app asks a nearby server for the next 512 kB', 'with an HTTP range request, not the whole song.', BLUE), ('Fill the buffer', 'Pieces wait on the phone until their turn. At 160', 'kbit/s, one piece holds 26 seconds of music.', GREEN),
         ('Decode and play', 'The phone turns pieces back into sound. When this', 'song has arrived, the next one starts loading.', GREEN), ('Report back', 'The app sends events such as plays and stutters.', 'Pub/Sub keeps a separate queue for each type.', PUR), ('Learn from it', 'Pipelines work through the events. What you played', 'and skipped shapes what Home offers next.', PUR))
for i, (t, a, b, c) in enumerate(steps): x, y = 76 + (i % 3) * 632, 1012 + (i // 3) * 116; rect(x, y, 600, 100, c=c); num(x, y + 28, i + 1, c); text(x + 28, y + 33, t, 19, head=True); text(x + 28, y + 60, a, 15.5, MUTED); text(x + 28, y + 82, b, 15.5, MUTED)

# one song, counted
rect(60, 1372, 1180, 176, c=INK); text(80, 1404, 'One song of 3:30, in pieces of 512 kB', 20, head=True)
for i, (n, mb, k, s) in enumerate((('Low', '0.6 MB', 2, '171 s'), ('Normal', '2.5 MB', 5, '43 s'), ('High', '4.2 MB', 9, '26 s'), ('Very high', '8.4 MB', 17, '13 s'))):
    y = 1420 + i * 30; text(80, y + 16, n, 15.5, bold=True); text(180, y + 16, mb, 15.5, MUTED)
    for q in range(k): S.append(f'<rect x="{270 + q * 34 + j(.8):.1f}" y="{y + j(.8):.1f}" width="28" height="20" rx="3" fill="{GREEN}" fill-opacity=".28" stroke="{GREEN}" stroke-width="1.8"/>')
    text(286 + k * 34, y + 16, f'{k} pieces, one lasts {s}', 15.5)
rect(1272, 1372, 668, 176, c=RED); pic('wifi-off', 1294, 1392, 40, RED); text(1350, 1420, 'When does it stutter?', 21, head=True)
for i, t in enumerate(('When the next piece takes longer to arrive than the last one', 'takes to play, the buffer runs dry and the music stops.', 'At 320 kbit/s each piece must arrive within 13 seconds.', 'At 96 kbit/s there are 43, so lower quality survives a bad network.')): text(1294, 1454 + i * 24, t, 15.5, MUTED)
text(60, 1582, 'Unofficial and simplified. Sources: Spotify Engineering (2018 BBR, 2020 CDN and Home, 2019 to 2024 data platform), Spotify Support, Spotify hardware docs, CNCF case study (2019). Sizes are worked out from the bitrates.', 14, '#777')

if __name__ == '__main__': render('example-system', W, H)
