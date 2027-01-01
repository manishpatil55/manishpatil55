"""Draws the pixel pictures of this profile. Run: python3 img/pixel/draw.py
Everything is made here, pixel by pixel. Needs only Python."""
import base64, math, os, random, struct, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
S = 4  # one drawn pixel is 4 picture pixels, so it stays sharp when a page scales it


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


class Art:
    """A small canvas. None is see-through. With wrap, the left and right edges join."""
    def __init__(self, w, h, wrap=False):
        self.w, self.h, self.wrap = w, h, wrap
        self.p = [[None] * w for _ in range(h)]

    def dot(self, x, y, c):
        x, y = int(x), int(y)
        if self.wrap: x %= self.w
        if c and 0 <= x < self.w and 0 <= y < self.h: self.p[y][x] = c

    def box(self, x, y, w, h, c):
        for j in range(int(h)):
            for i in range(int(w)): self.dot(x + i, y + j, c)

    def disc(self, cx, cy, r, c):
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + .5: self.dot(x, y, c)

    def sprite(self, rows, colours, x=0, y=0, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in colours: self.dot(x + i, y + j, colours[ch])

    def png(self):
        names = sorted({c for row in self.p for c in row if c})
        index = {c: i + 1 for i, c in enumerate(names)}; index[None] = 0
        raw = b''.join((b'\0' + b''.join(bytes([index[c]]) * S for c in row)) * S for row in self.p)
        part = lambda kind, data: struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
        return (b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', self.w * S, self.h * S, 8, 3, 0, 0, 0))
                + part(b'PLTE', b'\0\0\0' + b''.join(bytes(rgb(c)) for c in names)) + part(b'tRNS', b'\0')
                + part(b'IDAT', zlib.compress(raw, 9)) + part(b'IEND', b''))

    def image(self, x=0, y=0, extra=''):
        data = base64.b64encode(self.png()).decode()
        return f'<image x="{x}" y="{y}" width="{self.w}" height="{self.h}" {extra} href="data:image/png;base64,{data}"/>'


BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def sky(w, h, colours):
    a = Art(w, h)
    for y in range(h):
        t = y / (h - 1) * (len(colours) - 1)
        for x in range(w):
            i = min(int(t + (BAYER[y % 4][x % 4] + .5) / 16 * .7), len(colours) - 1)
            a.dot(x, y, colours[i])
    return a


def mountains(w, h, peaks, light, dark, snow, shade, snowline):
    a = Art(w, h, True); r = random.Random(5)
    for cx, top, slope in peaks:
        jag = [r.choice((-1, 0, 0, 1)) for _ in range(h)]
        for y in range(top, h):
            half = (y - top) * slope + 1
            edge = cx + jag[y] + math.sin(y * .7 + cx) * 1.5
            for x in range(int(cx - half), int(cx + half) + 1):
                lit = x < edge
                white = y < top + snowline + [0, 2, 4, 1, 3, 5, 2, 0][x % 8]
                a.dot(x, y, (snow if lit else shade) if white else (light if lit else dark))
    return a


def pine(a, x, base, size, c, hi, trunk):
    a.box(x, base - 2, 1, 2, trunk)
    for t in range(3):
        top = base - 2 - size + t * size // 4
        for k in range(size // 2):
            half = k * (t + 2) // 4
            for i in range(-half, half + 1): a.dot(x + i, top + k, hi if i < 0 and (k + i) % 3 else c)


FONT = {'M': '10001 11011 10101 10101 10001 10001 10001', 'A': '01110 10001 10001 11111 10001 10001 10001',
        'N': '10001 11001 10101 10011 10001 10001 10001', 'I': '111 010 010 010 010 010 111', 'S': '01111 10000 10000 01110 00001 00001 11110',
        'H': '10001 10001 10001 11111 10001 10001 10001', 'P': '11110 10001 10001 11110 10000 10000 10000',
        'T': '11111 00100 00100 00100 00100 00100 00100', 'L': '10000 10000 10000 10000 10000 10000 11111', ' ': '00 00 00 00 00 00 00'}


def title(text, k, top, mid, low, line):
    w = sum((len(FONT[c].split()[0]) + 1) * k for c in text) + 2
    a = Art(w, 7 * k + 4); cells = []; x = 1
    for c in text:
        rows = FONT[c].split()
        cells += [(x + i * k, 1 + j * k, j) for j, row in enumerate(rows) for i, b in enumerate(row) if b == '1']
        x += (len(rows[0]) + 1) * k
    for cx, cy, _ in cells: a.box(cx - 1, cy - 1, k + 2, k + 4, line)
    for cx, cy, j in cells: a.box(cx, cy, k, k, top if j < 3 else mid if j < 5 else low)
    return a


# ---- The traveller and the dog
INK = {'h': '#2b1d2a', 'H': '#47303f', 's': '#d99a6c', 'S': '#b97850', 'e': '#1c1420', 'g': '#4fb548', 'G': '#348a3a', 'l': '#86d95c',
       'b': '#e0793a', 'B': '#b2552c', 'n': '#34406e', 'N': '#252d52', 'w': '#f4f1e8', 'W': '#c3bfb8',
       'o': '#e39a4b', 'O': '#b8702f', 'c': '#fbe6c4', 'r': '#d8403f', 'k': '#1c1420'}
TOP = ['....hhhhh...', '...hhhHhhhh.', '..hhhhhhhhh.', '..hhhhhssh..', '..hhhsssess.', '..hhssssess.', '...hsssssss.', '....Sssss...',
       '.bb.GgggG...', 'bbbbggggl...', 'bBbbggggg...', 'bBbbgggGg...', 'bBbbggGGgs..', 'BBBbgggggs..', '.BB.ggggg...', '....GGGGG...']
LEGS = [['....nnnnn...', '....nn.nnn..', '...NN...nn..', '..NN....nn..', '..WW....www.'],
        ['....nnnnn...', '....nnnn....', '....Nnnn....', '...NN.nn....', '...W..www...'],
        ['....nnnnn...', '....NN.nn...', '...nn...NN..', '..nn....NN..', '..ww....WWW.'],
        ['....nnnnn...', '....nnNN....', '....nnNN....', '...nn.NN....', '...w..WWW...']]
DOG = ['..........o.o..', 'o.........ooo..', 'oo.......ookoo.', '.o.......ooooow', '.oooooooorrcc..', '..ooooooooo....', '..oOoooocco....']
PAWS = [['..O.o....O.o...', '.O...o..O...o..'], ['...Oo....Oo....', '...Oo....Oo....'], ['..o.O....o.O...', '.o...O..o...O..'], ['...oO....oO....', '...oO....oO....']]


def strip(frames, colours):
    """Frames next to each other in one picture."""
    w, h = len(frames[0][0]), len(frames[0])
    a = Art(w * len(frames), h)
    for i, f in enumerate(frames): a.sprite(f, colours, i * w, 0)
    return a, w, h


def moving(key, art, w, h, n, seconds, x, y):
    """Shows one frame after the other through a small window."""
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g class="{key}">{art.image()}</g></svg>',
            f'.{key}{{animation:{key} {seconds}s steps({n}) infinite}}@keyframes {key}{{to{{transform:translateX(-{w * n}px)}}}}')


def rolling(key, art, seconds, y):
    """Two copies next to each other, going past without an end."""
    return (f'<g class="{key}">{art.image(0, y, f"id={chr(34)}{key}{chr(34)}")}<use href="#{key}" x="{art.w}"/></g>',
            f'.{key}{{animation:{key} {seconds}s steps({art.w * 4}) infinite}}@keyframes {key}{{to{{transform:translateX(-{art.w}px)}}}}')


def corners(w, h):
    return f'<clipPath id="edge"><path d="M3 0H{w-3}V1H{w-1}V3H{w}V{h-3}H{w-1}V{h-1}H{w-3}V{h}H3V{h-1}H1V{h-3}H0V3H1V1H3Z"/></clipPath>'


def save(name, w, h, label, body, css):
    still = '@media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * S}" height="{h * S}" role="img" aria-label="{label}" shape-rendering="crispEdges">'
           f'<style>image{{image-rendering:pixelated}}{"".join(css)}{still}</style>{corners(w, h)}<g clip-path="url(#edge)">{"".join(body)}</g></svg>')
    with open(os.path.join(HERE, name), 'w') as f: f.write(svg)
    print(f'{name}: {len(svg) // 1024} KB')


DAY = dict(sky=['#3f9be0', '#62b3ea', '#8bcbf0', '#b5dff2', '#ddeee6', '#fbeac0'], far=('#8ea3cf', '#7488ba', '#ffffff', '#d3def3'), mid=('#6a8f95', '#527680', '#f4fbff', '#bcd2e2'),
           hill='#79b466', hill2='#66a257', pine=('#2f7350', '#43906a', '#5a3d2b'), pine2=('#4e9168', '#62a67a', '#6b4b35'), grass='#8fd257', grass2='#6fb945', soil='#a8693f', soil2='#8b5233', soil3='#c48552',
           name=('#ffffff', '#fff0b3', '#ffcf4d', '#2b3a67'), cloud=('#ffffff', '#d9ebf7'), flower=('#ff6f91', '#ffffff', '#ffd23f'), log=('#9a6238', '#6e4226', '#e0b07a'))
NIGHT = dict(sky=['#0a0e24', '#10163a', '#1b1f54', '#33296e', '#5a3680', '#92487f', '#d2686f'], far=('#3d3f78', '#2d2e60', '#cdd3f5', '#8a8fca'), mid=('#2a3260', '#1f264d', '#a5b0e0', '#6a74ae'),
             hill='#1f3b4c', hill2='#19313f', pine=('#0f2a30', '#1a3f43', '#1c1a24'), pine2=('#173842', '#224b54', '#221f2b'), grass='#3f8a4f', grass2='#2c6a43', soil='#4d3247', soil2='#3a2538', soil3='#63415a',
             name=('#ffffff', '#d5f5a0', '#8ee04e', '#0a0e24'), cloud=('#4a4386', '#3a3573'), flower=('#e077b0', '#c6d0ff', '#f2cf5b'), log=('#6b4338', '#4a2d2b', '#a97a5e'))


def rocket():
    a = Art(9, 18)
    a.sprite(['....r....', '...rrr...', '...www...', '..wwwwW..', '..wwwwW..', '..wnnwW..', '..wnnwW..', '..wwwwW..', '..wwwwW..', '..wwwwW..', '.rwwwwWr.', 'rrwwwwWrr', 'rr.NNN.rr'], INK)
    return a


def flames():
    f1 = ['..y..', '.yyy.', '.yYy.', '.YYY.', '..Y..', '.....']; f2 = ['.yyy.', '.yyy.', '.yYy.', '.YYY.', '..Y..', '..Y..']
    return strip([f1, f2], {'y': '#ffe36b', 'Y': '#ff8b3d'})


def banner(name, c, night):
    W, H, FLOOR, T = 280, 104, 86, 14
    body, css, r = [sky(W, 84, c['sky']).image()], [], random.Random(11)
    if night:
        for g in range(3):
            a = Art(W, 60)
            for _ in range(26):
                x, y = r.randrange(W), r.randrange(58); a.dot(x, y, r.choice(('#ffffff', '#ffffff', '#c6d0ff', '#ffe9b0')))
                if r.random() < .12: [a.dot(x + i, y + j, '#8e96d6') for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            body.append(a.image(0, 0, f'class="tw" style="animation-delay:-{g * 1.3}s"'))
        css.append('.tw{animation:tw 4s steps(4) infinite}@keyframes tw{50%{opacity:.25}}')
        m = Art(22, 22); m.disc(10, 10, 10, '#fbf3d0'); m.disc(14, 7, 8, None)
        for x, y, k in ((6, 6, 2), (13, 12, 3), (7, 14, 2), (14, 5, 1)): m.disc(x, y, k, '#e0d3a4')
        body.append(m.image(12, 38))
        star = Art(14, 7); [star.dot(13 - i, i // 2, ['#ffffff', '#ffffff', '#c6d0ff', '#8e96d6', '#5a5fa8'][i // 3]) for i in range(14)]
        body.append(f'<g class="fall">{star.image()}</g>')
        css.append('.fall{opacity:0;animation:fall 11s steps(66) infinite}@keyframes fall{0%,60%{transform:translate(250px,2px);opacity:0}61%{opacity:1}68%{transform:translate(150px,52px);opacity:1}69%,100%{transform:translate(140px,57px);opacity:0}}')
    else:
        m = Art(24, 24); m.disc(11, 11, 11, '#ffe08a'); m.disc(11, 11, 8, '#fff3bf'); body.append(m.image(10, 37))
    clouds = Art(W, 60, True)
    for x, y, k in ((30, 48, 6), (108, 46, 5), (176, 51, 7), (246, 44, 5), (70, 6, 4), (222, 8, 4)):
        for i, q in ((-k * 1.4, .6), (0, 1), (k * 1.3, .7)): clouds.disc(x + i, y, k * q, c['cloud'][0])
        for yy in range(int(y + 1), y + k + 2):
            for xx in range(x - 3 * k, x + 3 * k):
                if 0 <= yy < 60: clouds.p[yy][xx % W] = None
        clouds.box(x - int(2.1 * k), y, int(4.1 * k), 1, c['cloud'][1])
    b, s = rolling('clouds', clouds, 150, 0); body.append(b); css.append(s)
    # The rocket climbs out from behind the mountains.
    fl, fw, fh = flames(); fb, fs = moving('flame', fl, fw, fh, 2, .2, 2, 13)
    trail = Art(9, 70)
    for y in range(70):
        for x in range(9):
            if abs(x - 4) < 1.5 + y / 22 and r.random() > y / 72: trail.dot(x, y, ('#ffd9a0', '#f2b6a0', '#c9a0b8')[min(y // 9, 2)] if night else ('#fff3cf', '#ffffff', '#eef4f8')[min(y // 9, 2)])
    body.append(f'<g class="up">{trail.image(0, 18)}{fb}{rocket().image()}</g>')
    css += [fs, '.up{animation:up 18s cubic-bezier(.5,0,.9,.6) infinite}@keyframes up{0%,18%{transform:translate(257px,74px)}58%,100%{transform:translate(257px,-95px)}}']
    n = title('MANISH PATIL', 3, *c['name']); nx = (W - n.w) // 2 - 4
    body.append(n.image(nx, 12))
    far = mountains(W, 52, [(20, 14, 1.3), (62, 6, 1.2), (110, 18, 1.4), (150, 2, 1.15), (205, 12, 1.3), (250, 7, 1.2)], *c['far'], 8)
    mid = mountains(W, 40, [(0, 14, 1.5), (45, 9, 1.4), (95, 16, 1.6), (135, 11, 1.4), (190, 5, 1.4), (238, 15, 1.5)], *c['mid'], 4)
    hills = Art(W, 30, True)
    for x in range(W):
        top = 10 + 4 * math.sin(x * 2 * math.pi / W * 2) + 2 * math.sin(x * 2 * math.pi / W * 5)
        for y in range(int(top), 30): hills.dot(x, y, c['hill'] if y < top + 5 else c['hill2'])
    for x in range(0, W, 7): pine(hills, x + r.randrange(5), 13 + r.randrange(5), r.choice((7, 8, 10)), *c['pine2'])
    trees = Art(W, 34, True); x = 0
    while x < W - 6:
        if r.random() < .72: pine(trees, x, 33, r.choice((13, 16, 19, 22)), *c['pine'])
        x += r.choice((7, 9, 12, 20))
    ground = Art(W, H - FLOOR + 8, True); g = 8
    ground.box(0, g, W, 2, c['grass']); ground.box(0, g + 2, W, 1, c['grass2']); ground.box(0, g + 3, W, 20, c['soil'])
    for x in range(W):
        if r.random() < .5: ground.dot(x, g + 3, c['grass2'])
        if r.random() < .3: ground.dot(x, g - 1, c['grass'])
        if r.random() < .1: ground.dot(x, g - 2, c['grass'])
    for _ in range(70): ground.box(r.randrange(W), g + 5 + r.randrange(12), r.choice((2, 3, 4)), 1, r.choice((c['soil2'], c['soil2'], c['soil3'])))
    for _ in range(20):
        x = r.randrange(W); f = r.choice(c['flower']); ground.box(x, g - 2, 1, 2, c['grass2']); ground.box(x - 1, g - 4, 3, 1, f); ground.box(x, g - 5, 1, 3, f); ground.dot(x, g - 4, '#ffe36b')
    me, log1, log2 = 84, 178, 30  # where the traveller is, and where the logs lie
    bark, deep, ring = c['log']
    for lx in (log1, log2):
        ground.box(lx - 6, g - 5, 13, 5, bark); ground.box(lx - 6, g - 1, 13, 1, deep); ground.box(lx - 3, g - 3, 5, 1, deep); ground.box(lx + 5, g - 5, 3, 5, ring); ground.dot(lx + 6, g - 3, deep)
    for key, art, sec, y in (('far', far, 120, FLOOR - 50), ('mid', mid, 70, FLOOR - 37), ('hills', hills, 42, FLOOR - 26), ('trees', trees, 24, FLOOR - 32)):
        b, s = rolling(key, art, sec, y); body.append(b); css.append(s)
    # Coins lie in an arc over each log. Each goes at the moment the traveller touches it.
    coin, cw, ch = strip([['.yyy.', 'ywYYy', 'ywYYy', 'ywYYy', '.yyy.'], ['..y..', '.ywy.', '.ywy.', '.ywy.', '..y..'], ['..y..', '..y..', '..y..', '..y..', '..y..'], ['..y..', '.yYy.', '.yYy.', '.yYy.', '..y..']], {'y': '#ffd23f', 'Y': '#f2a428', 'w': '#fff6c2'})
    b, s = rolling('ground', ground, T, FLOOR - 8); css.append(s)
    coins = ''
    for k, lx in enumerate((log1, log2)):
        for j, (dx, up) in enumerate(((-9, 24), (0, 30), (9, 24))):
            cb, cs = moving('coin', coin, cw, ch, 4, .6, lx + dx - 2, FLOOR - up)
            if not (k or j): css.append(cs)
            at = ((lx + dx - me) % W) / W * 100
            coins += f'<g class="c{k}{j}">{cb}</g>'
            # back again only once it is off the left side
            back = min(at + 40, 99.9)
            css.append(f'.c{k}{j}{{animation:c{k}{j} {T}s infinite}}@keyframes c{k}{j}{{0%,{at:.2f}%{{opacity:1;transform:none}}{at + 1.6:.2f}%{{opacity:0;transform:translateY(-7px)}}{back:.2f}%{{opacity:0;transform:none}}{min(back + .05, 100):.2f}%,100%{{opacity:1;transform:none}}}}')
    body.append(b[:-4] + f'<g id="coins">{coins}</g><use href="#coins" x="{W}"/></g>')
    def hop(key, x, height, d):
        k = ''
        for lx in sorted(((l - x) % W for l in (log1, log2))):
            t = lx / W * 100
            k += f'{t - d:.2f}%{{transform:none;animation-timing-function:cubic-bezier(.2,.6,.4,1)}}{t:.2f}%{{transform:translateY(-{height}px);animation-timing-function:cubic-bezier(.6,0,.8,.4)}}{t + d:.2f}%{{transform:none}}'
        css.append(f'.{key}{{animation:{key} {T}s infinite}}@keyframes {key}{{0%{{transform:none}}{k}100%{{transform:none}}}}')
    dog, dw, dh = strip([DOG + p for p in PAWS], INK); db, ds = moving('dog', dog, dw, dh, 4, .44, me - 34, FLOOR - 8)
    man, mw, mh = strip([TOP + l if i % 2 else ['............'] + TOP[:-1] + l for i, l in enumerate(LEGS)], INK); mb, ms = moving('man', man, mw, mh, 4, .64, me - 6, FLOOR - 20)
    css += [ds, ms]; hop('hopd', me - 27, 15, 5.4); hop('hopm', me, 18, 4.7)
    body += [f'<g class="hopd">{db}</g>', f'<g class="hopm">{mb}</g>']
    if night:
        for i in range(7):
            x, y = 20 + i * 39, 62 + (i * 7) % 18
            body.append(f'<rect class="fly" x="{x}" y="{y}" width="1" height="1" fill="#e9ff7a" style="animation-delay:-{i * 1.1:.1f}s"/>')
        css.append('.fly{animation:fly 7s steps(28) infinite}@keyframes fly{0%{transform:none;opacity:0}25%{transform:translate(4px,-3px);opacity:1}50%{transform:translate(-2px,-6px);opacity:.2}75%{transform:translate(-6px,-2px);opacity:1}100%{transform:none;opacity:0}}')
    save(name, W, H, 'Manish Patil. A pixel traveller and a dog walk through the mountains, jump over logs and collect coins, while a rocket takes off.', body, css)


def desk(name, night):
    W, H = 120, 85; r = random.Random(4)
    wall, wall2, wood, wood2 = ('#2a2550', '#231f45', '#8a5537', '#6b3f2b') if night else ('#f2d9b3', '#e9cda3', '#b9774a', '#96592f')
    a = Art(W, H); a.box(0, 0, W, H, wall)
    for x in range(0, W, 12): a.box(x, 0, 6, H, wall2)
    c = NIGHT if night else DAY
    # window
    a.box(7, 8, 38, 34, '#f4f1e8' if not night else '#4b3f7d')
    view = sky(34, 30, c['sky']); ridge = mountains(34, 16, [(8, 5, 1.2), (24, 1, 1.2)], *c['far'], 4)
    for y in range(30):
        for x in range(34): a.dot(9 + x, 10 + y, view.p[y][x])
    for y in range(16):
        for x in range(34): a.dot(9 + x, 24 + y, ridge.p[y][x])
    if night: [a.dot(9 + r.randrange(34), 10 + r.randrange(14), '#ffffff') for _ in range(16)]
    frame = Art(W, H); fc = '#f4f1e8' if not night else '#4b3f7d'
    frame.box(25, 8, 2, 34, fc); frame.box(7, 24, 38, 1, fc); frame.box(5, 41, 42, 3, wood); frame.box(5, 43, 42, 1, wood2)
    # shelf with books, plant, and a small planet
    frame.box(80, 19, 34, 2, wood); frame.box(80, 21, 34, 1, wood2)
    x = 82
    for hgt, col in ((9, '#d8403f'), (11, '#4fb548'), (8, '#f2a428'), (10, '#5d7be0'), (9, '#a45cc4')): frame.box(x, 19 - hgt, 3, hgt, col); frame.box(x, 19 - hgt + 2, 3, 1, '#f4f1e8'); x += 3
    frame.disc(105, 13, 4, '#e0793a'); frame.box(98, 13, 15, 1, '#fbe6c4'); frame.box(104, 17, 3, 2, wood2)
    # monitor
    frame.box(43, 33, 50, 31, '#1c1420'); frame.box(45, 35, 46, 27, '#101b33'); frame.box(64, 64, 8, 4, '#3a3446'); frame.box(58, 67, 20, 2, '#3a3446')
    front = Art(W, H); front.box(0, 69, W, 3, wood); front.box(0, 72, W, 13, wood2)
    for x in range(0, W, 9): front.box(x, 75 + x % 4, 5, 1, wood)
    # lamp, mug
    front.box(104, 50, 2, 19, '#3a3446'); front.box(100, 67, 10, 2, '#3a3446'); front.sprite(['...rrrrr..', '..rrrrrrr.', '.rrrrrrrrr', 'yyyyyyyyyy'], {'r': '#d8403f', 'y': '#ffe36b'}, 99, 46)
    front.sprite(['wwwww.', 'wwwwww', 'wwwww.w', 'wwwwww', '.www..'], {'w': '#e8eefc' if night else '#3f6fc4'}, 30, 64)
    # the traveller from behind, with headphones
    body_ = Art(40, 36)
    body_.disc(20, 9, 8, INK['h']); body_.box(13, 9, 15, 7, INK['h']); body_.box(16, 15, 9, 4, INK['S']); body_.box(13, 4, 3, 1, INK['H']); body_.box(17, 3, 5, 1, INK['H'])
    for y in range(18, 36):
        half = min(8 + (y - 18) * 2, 16); body_.box(20 - half, y, half * 2 + 1, 1, INK['g']); body_.box(20 - half, y, 2, 1, INK['G']); body_.box(19 + half, y, 2, 1, INK['G'])
    body_.box(14, 18, 13, 3, INK['G']); body_.box(13, 20, 15, 2, INK['l']); body_.box(13, 1, 15, 2, '#f4f1e8'); body_.box(10, 7, 4, 7, '#d8403f'); body_.box(27, 7, 4, 7, '#d8403f'); body_.box(12, 3, 2, 5, '#f4f1e8'); body_.box(27, 3, 2, 5, '#f4f1e8')
    # cat on the desk
    cat = Art(16, 14); cat.sprite(['.k....k.........', '.kk..kk.........', '.kkkkkk.........', '.kykkyk.........', '.kkkkkk.........', '..kkkkkk........', '..kkkkkkk.......', '..kkkkkkkk......', '..kkkkkkkk......', '..kk.kkkkk......'], {'k': '#37304f' if not night else '#15112a', 'y': '#e9ff7a'})
    tail, tw, th = strip([['...k', '..k.', '..k.', '.k..', 'k...'], ['.k..', '.k..', '..k.', '.k..', 'k...'], ['k...', 'k...', '.k..', '.k..', 'k...'], ['.k..', '.k..', '..k.', '.k..', 'k...']], {'k': '#37304f' if not night else '#15112a'})
    tb, ts = moving('tail', tail, tw, th, 4, 1.8, 20, 63)
    b = [a.image()]; css = [ts]
    fl, fw, fh = flames(); fb, fs = moving('flame', fl, fw, fh, 2, .2, 2, 13); css.append(fs)
    b.append(f'<svg x="9" y="10" width="34" height="22"><g class="go"><g transform="scale(.5)">{fb}{rocket().image()}</g></g></svg>')
    css.append('.go{animation:go 9s cubic-bezier(.5,0,.9,.6) infinite}@keyframes go{0%,20%{transform:translate(22px,24px)}70%,100%{transform:translate(22px,-16px)}}')
    b.append(frame.image())
    # code, typed line by line
    lines = [(0, 14, '#a45cc4'), (3, 20, '#5dc8e0'), (3, 12, '#8ee04e'), (6, 24, '#f2cf5b'), (6, 16, '#5dc8e0'), (3, 9, '#e077b0'), (0, 18, '#8ee04e'), (0, 6, '#a45cc4')]
    for i, (ind, w, col) in enumerate(lines):
        y = 37 + i * 3; s0, s1 = i * 10, i * 10 + 9
        b.append(f'<rect class="t{i}" x="{47 + ind}" y="{y}" width="{w}" height="1" fill="{col}"/>')
        b.append(f'<rect class="u{i}" x="{47 + ind + w + 2}" y="{y}" width="{max(3, 26 - w)}" height="1" fill="#6b789c"/>')
        css.append(f'.t{i},.u{i}{{transform-box:fill-box;transform-origin:0 0;animation:t{i} 12s infinite}}@keyframes t{i}{{0%,{s0}%{{transform:scaleX(0);animation-timing-function:steps({w})}}{s1}%,96%{{transform:scaleX(1)}}97%,100%{{transform:scaleX(0)}}}}')
    b += [front.image(), f'<g class="nod">{body_.image(48, 51)}</g>', cat.image(10, 59), tb]
    css.append('.nod{animation:nod 1.1s steps(1) infinite}@keyframes nod{50%{transform:translateY(1px)}}')
    for i in range(3): b.append(f'<rect class="steam" x="{31 + i}" y="62" width="1" height="2" fill="{'#ffffff' if night else '#a58a63'}" style="animation-delay:-{i * .9}s"/>')
    css.append('.steam{animation:steam 2.7s steps(9) infinite}@keyframes steam{0%{opacity:.7;transform:none}100%{opacity:0;transform:translate(1px,-9px)}}')
    save(name, W, H, 'The traveller codes at a desk with headphones on, next to a cat. A rocket takes off outside the window.', b, css)


def camp(name, c, night):
    W, H, F = 280, 64, 52; r = random.Random(8)
    evening = c['sky'] if night else ['#5b6fc4', '#8c7fd0', '#c98fc0', '#f2a48f', '#ffc97f', '#ffe3a1']
    b, css = [sky(W, 52, evening).image()], []
    if night:
        for g in range(2):
            a = Art(W, 34); [a.dot(r.randrange(W), r.randrange(32), r.choice(('#ffffff', '#c6d0ff'))) for _ in range(34)]
            b.append(a.image(0, 0, f'class="tw" style="animation-delay:-{g * 2}s"'))
        css.append('.tw{animation:tw 4s steps(4) infinite}@keyframes tw{50%{opacity:.25}}')
    b.append(mountains(W, 42, [(25, 13, 1.4), (78, 5, 1.3), (130, 16, 1.5), (182, 8, 1.3), (240, 3, 1.25)], *(c['far'] if night else ('#8f7fc0', '#7569ad', '#fff1e6', '#e3c3da')), 7).image(0, 12))
    a = Art(W, 40); x = 2
    while x < W:
        if not 96 < x < 186: pine(a, x, 39, r.choice((13, 17, 21, 24)), *(c['pine'] if night else ('#2d5a55', '#3f736a', '#4a3430')))
        x += r.choice((8, 11, 14))
    b.append(a.image(0, F - 38))
    g = Art(W, 14); g.box(0, 2, W, 2, c['grass']); g.box(0, 4, W, 1, c['grass2']); g.box(0, 5, W, 9, c['soil'])
    for x in range(W):
        if r.random() < .4: g.dot(x, 1, c['grass'])
        if r.random() < .5: g.dot(x, 5, c['grass2'])
    for _ in range(40): g.box(r.randrange(W), 7 + r.randrange(6), 3, 1, c['soil2'])
    b.append(g.image(0, F - 2))
    for i, (w, h) in enumerate(((60, 18), (40, 12), (22, 7)) if night else ((22, 7),)): b.append(f'<ellipse class="glow" cx="149" cy="{F-3}" rx="{w}" ry="{h}" fill="#ffb347" opacity=".13"/>')
    css.append('.glow{animation:glow .9s steps(2) infinite}@keyframes glow{50%{opacity:.08}}')
    t = Art(34, 20)
    for y in range(20):
        h = int(y * .8); t.box(13 - h // 1 if h < 13 else 0, y, min(13, h) + 1, 1, '#e0793a'); t.box(14, y, min(h + 2, 18), 1, '#b2552c')
        if y > 7: t.box(14 - (y - 7) // 3, y, (y - 7) // 2 + 1, 1, '#3a2030')
    b.append(t.image(100, F - 20))
    sit = Art(18, 20); sit.sprite(TOP[:8], INK, 2, 0, True); sit.sprite(['..GgggG.....', '..lggggg....', '.sgGgggg....', '.sggGggg....', '..nnnnggg...', '.nnnnnnnn...', '.nn.Nnnnn...', 'www..WW.....'], INK, 3, 8)
    log = Art(26, 5); log.box(0, 0, 26, 5, c['log'][0]); log.box(0, 4, 26, 1, c['log'][1]); log.box(5, 2, 9, 1, c['log'][1]); log.box(23, 0, 3, 5, c['log'][2])
    b += [log.image(163, F - 4), sit.image(165, F - 15)]
    nap, nw, nh = strip([['................', '....oooooo......', '..oooooooooo.oo.', '.oooooooooooooo.', 'oooOooooorookoow', '.OOoocccccccoo..'], ['....oooooo......', '..oooooooooo....', '..oooooooooo.oo.', '.oooooooooooooo.', 'oooOooooorookoow', '.OOoocccccccoo..']], INK)
    nb, ns = moving('nap', nap, nw, nh, 2, 3, 190, F - 5); b.append(nb); css.append(ns)
    for i in range(2): b.append(f'<path class="zz" d="M0 0h4v1h-1v1h-1v1h2v1h-4v-1h1v-1h1v-1h-2z" fill="#fff" style="animation-delay:-{i * 2.25}s"/>')
    css.append('.zz{animation:zz 4.5s steps(18) infinite}@keyframes zz{0%{transform:translate(206px,44px);opacity:0}20%{opacity:.9}100%{transform:translate(214px,28px);opacity:0}}')
    f = [['....y....', '...yy....', '..yyyY...', '..yYyyy..', '.yYYYyy..', '.YYrYYY..', '.YrrrYY..', 'kkkkkkkkk', '.kk.kk.k.'], ['.....y...', '....yy...', '..y.yyy..', '..yyyYy..', '..yYYYyy.', '.YYYrYY..', '..YrrrY..', 'kkkkkkkkk', '.kk.kk.k.'], ['...y.....', '...y..y..', '..yy.yy..', '.yyYyyy..', '.yyYYYy..', '..YYrYYY.', '.YYrrrY..', 'kkkkkkkkk', '.kk.kk.k.']]
    fa, fw, fh = strip(f, {'y': '#ffe36b', 'Y': '#ff9a3d', 'r': '#f2553d', 'k': '#5a3528'}); q, s = moving('fire', fa, fw, fh, 3, .45, 145, F - 8); b.append(q); css.append(s)
    for i in range(6): b.append(f'<rect class="spark" x="{147 + i % 4}" y="{F - 9}" width="1" height="1" fill="#ffd23f" style="animation-delay:-{i * .6:.1f}s;--x:{(-1) ** i * (3 + i * 2)}px"/>')
    css.append('.spark{animation:spark 3.6s steps(24) infinite}@keyframes spark{0%{opacity:1;transform:none}100%{opacity:0;transform:translate(var(--x),-36px)}}')
    save(name, W, H, 'The traveller rests at a campfire next to a tent, and the dog sleeps.', b, css)


def line(name, c):
    """A thin path for between the parts, with the dog running along it."""
    W, H = 280, 12; r = random.Random(3); a = Art(W, H)
    for x in range(W):
        a.dot(x, 10, c['grass'] if x % 9 else c['grass2']); a.dot(x, 11, c['grass2'])
        if r.random() < .2: a.dot(x, 9, c['grass'])
    for _ in range(14): x = r.randrange(W); a.box(x, 8, 1, 2, c['grass2']); a.dot(x, 7, r.choice(c['flower'])); a.dot(x + 1, 8, c['flower'][0]); a.dot(x - 1, 8, c['flower'][0])
    dog, dw, dh = strip([DOG + p for p in PAWS], INK); db, ds = moving('dog', dog, dw, dh, 4, .36, 0, 1)
    save(name, W, H, '', [a.image(), f'<g class="run">{db}</g>'], [ds, '.run{animation:run 12s steps(600) infinite}@keyframes run{0%{transform:translateX(-22px)}80%,100%{transform:translateX(282px)}}'])


def orb(name, night):
    """The sun in light mode and the moon in dark mode."""
    W = H = 60; b, css, r = [], [], random.Random(2)
    if night:
        for g in range(3):
            a = Art(W, H)
            for _ in range(3): x, y = r.randrange(4, 56), r.randrange(4, 50); a.box(x - 1, y, 3, 1, '#ffe9b0'); a.box(x, y - 1, 1, 3, '#ffe9b0')
            b.append(a.image(0, 0, f'class="tw" style="animation-delay:-{g}s"'))
        css.append('.tw{animation:tw 3s steps(4) infinite}@keyframes tw{50%{opacity:.15}}')
        m = Art(W, H); m.disc(30, 28, 19, '#fbf3d0')
        for y in range(H):
            for x in range(W):
                if m.p[y][x] and (x - 39) ** 2 + (y - 23) ** 2 < 17 ** 2: m.p[y][x] = None
        for x, y, k in ((17, 30, 2), (24, 39, 3), (18, 22, 1)): m.disc(x, y, k, '#e0d3a4')
        b.append(m.image())
    else:
        for g in range(2):
            a = Art(W, H)
            for i in range(8):
                t = (i + g / 2) * math.pi / 4
                for d in range(19, 26): a.box(29 + math.cos(t) * d, 27 + math.sin(t) * d, 2, 2, '#f2a428' if g else '#ffc83d')
            b.append(a.image(0, 0, f'class="ray" style="animation-delay:-{g}s"'))
        css.append('.ray{animation:ray 2s steps(1) infinite}@keyframes ray{50%{opacity:0}}')
        m = Art(W, H); m.disc(30, 28, 15, '#f2a428'); m.disc(30, 28, 14, '#ffd23f'); m.disc(26, 24, 6, '#ffe88a'); b.append(m.image())
    k = Art(34, 14); col = ('#8a90c8', '#6a70ac') if night else ('#ffffff', '#b9d3e6')
    edge = '#4d5490' if night else '#7fa6c6'
    for grow, cc in ((1, edge), (0, col[0])):
        for x, y, q in ((8, 9, 4), (16, 7, 6), (25, 9, 4)): k.disc(x, y, q + grow, cc)
    k.box(6, 11, 21, 2, col[1])
    b.append(f'<g class="drift">{k.image(22, 38)}</g>'); css.append('.drift{animation:drift 9s steps(24) infinite alternate}@keyframes drift{from{transform:translateX(-18px)}to{transform:translateX(3px)}}')
    save(name, W, H, 'A pixel moon with stars' if night else 'A pixel sun', b, css)


if __name__ == '__main__':
    for mode, c, night in (('light', DAY, False), ('dark', NIGHT, True)):
        banner(f'trail-{mode}.svg', c, night); desk(f'desk-{mode}.svg', night); camp(f'camp-{mode}.svg', c, night); line(f'path-{mode}.svg', c); orb(f'orb-{mode}.svg', night)
