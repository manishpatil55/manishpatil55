"""Tools for the pixel pictures of this profile: a canvas, a cast, and a small film engine.
Every picture is drawn here, pixel by pixel. Needs only Python."""
import base64, math, os, random, struct, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2  # one drawn pixel is stored as 2 by 2


def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


class Art:
    """A small canvas. None is see-through. With wrap, the left and right edges join."""
    def __init__(self, w, h, wrap=False):
        self.w, self.h, self.wrap = int(w), int(h), wrap
        self.p = [[None] * self.w for _ in range(self.h)]

    def dot(self, x, y, c):
        x, y = math.floor(x), math.floor(y)
        if self.wrap: x %= self.w
        if c and 0 <= x < self.w and 0 <= y < self.h: self.p[y][x] = c
        return self

    def clear(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h: self.p[int(y)][int(x)] = None

    def box(self, x, y, w, h, c):
        for j in range(int(h)):
            for i in range(int(w)): self.dot(x + i, y + j, c)
        return self

    def disc(self, cx, cy, r, c, ry=None):
        ry = ry or r
        for y in range(math.floor(cy - ry), math.floor(cy + ry) + 2):
            for x in range(math.floor(cx - r), math.floor(cx + r) + 2):
                if ((x - cx) / (r + .3)) ** 2 + ((y - cy) / (ry + .3)) ** 2 <= 1: self.dot(x, y, c)
        return self

    def line(self, x0, y0, x1, y1, c, t=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1): self.box(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), t, t, c)
        return self

    def sprite(self, rows, x=0, y=0, ink=None, flip=False):
        ink = ink or INK
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in ink: self.dot(x + i, y + j, ink[ch])
        return self

    def paste(self, o, x=0, y=0):
        for j in range(o.h):
            for i in range(o.w): self.dot(x + i, y + j, o.p[j][i])
        return self

    def copy(self):
        a = Art(self.w, self.h); a.p = [r[:] for r in self.p]; return a

    def turned(self):
        """A quarter turn to the right."""
        a = Art(self.h, self.w); a.p = [list(r) for r in zip(*self.p[::-1])]; return a

    def flipped(self, down=False):
        a = Art(self.w, self.h); a.p = [r[:] for r in self.p[::-1]] if down else [r[::-1] for r in self.p]; return a

    def filled(self, c):
        a = Art(self.w, self.h); a.p = [[c if q else None for q in r] for r in self.p]; return a

    def around(self, *colours):
        """The same picture with rings around it, the first colour inside."""
        n = len(colours); a = Art(self.w + 2 * n, self.h + 2 * n).paste(self, n, n)
        for c in colours:
            b = a.copy()
            for y in range(a.h):
                for x in range(a.w):
                    if not a.p[y][x] and any(0 <= x + i < a.w and 0 <= y + j < a.h and a.p[y + j][x + i] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): b.p[y][x] = c
            a = b
        return a

    def double(self, k=2):
        a = Art(self.w * k, self.h * k); a.p = [[c for c in r for _ in range(k)] for r in self.p for _ in range(k)]; return a

    def png(self):
        names = sorted({c for row in self.p for c in row if c}); index = {c: i + 1 for i, c in enumerate(names)}; index[None] = 0
        assert len(names) < 256
        raw = b''.join((b'\0' + b''.join(bytes([index[c]]) * S for c in row)) * S for row in self.p)
        part = lambda kind, data: struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
        return (b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', self.w * S, self.h * S, 8, 3, 0, 0, 0))
                + part(b'PLTE', b'\0\0\0' + b''.join(bytes(rgb(c)) for c in names)) + part(b'tRNS', b'\0') + part(b'IDAT', zlib.compress(raw, 9)) + part(b'IEND', b''))


def strip(*arts):
    """Frames next to each other."""
    w, h = max(a.w for a in arts), max(a.h for a in arts); s = Art(w * len(arts), h)
    for i, a in enumerate(arts): s.paste(a, i * w, h - a.h)
    s.n = len(arts); return s


# ---- Letters
def _font(text): return {line[0]: line[2:].split() for line in text.strip().split('\n')}


BIG = _font('''
A 01110 10001 10001 11111 10001 10001 10001
B 11110 10001 10001 11110 10001 10001 11110
C 01111 10000 10000 10000 10000 10000 01111
D 11110 10001 10001 10001 10001 10001 11110
E 11111 10000 10000 11110 10000 10000 11111
F 11111 10000 10000 11110 10000 10000 10000
G 01111 10000 10000 10011 10001 10001 01111
H 10001 10001 10001 11111 10001 10001 10001
I 111 010 010 010 010 010 111
J 00111 00010 00010 00010 00010 10010 01100
K 10001 10010 10100 11000 10100 10010 10001
L 10000 10000 10000 10000 10000 10000 11111
M 10001 11011 10101 10101 10001 10001 10001
N 10001 11001 10101 10011 10001 10001 10001
O 01110 10001 10001 10001 10001 10001 01110
P 11110 10001 10001 11110 10000 10000 10000
R 11110 10001 10001 11110 10100 10010 10001
S 01111 10000 10000 01110 00001 00001 11110
T 11111 00100 00100 00100 00100 00100 00100
U 10001 10001 10001 10001 10001 10001 01110
V 10001 10001 10001 10001 10001 01010 00100
W 10001 10001 10001 10101 10101 11011 10001
X 10001 10001 01010 00100 01010 10001 10001
Y 10001 10001 01010 00100 00100 00100 00100
Z 11111 00001 00010 00100 01000 10000 11111
1 010 110 010 010 010 010 111
2 01110 10001 00001 00110 01000 10000 11111
3 11110 00001 00001 01110 00001 00001 11110
4 10010 10010 10010 11111 00010 00010 00010
0 01110 10001 10011 10101 11001 10001 01110
5 11111 10000 11110 00001 00001 10001 01110
6 01110 10000 10000 11110 10001 10001 01110
7 11111 00001 00010 00100 00100 01000 01000
8 01110 10001 10001 01110 10001 10001 01110
9 01110 10001 10001 01111 00001 00001 01110
! 1 1 1 1 1 0 1
? 01110 10001 00001 00110 00100 00000 00100
'''); BIG[' '] = ['00'] * 7
TINY = _font('''
A 010 101 111 101 101
B 110 101 110 101 110
C 011 100 100 100 011
D 110 101 101 101 110
E 111 100 110 100 111
F 111 100 110 100 100
G 011 100 101 101 011
H 101 101 111 101 101
I 111 010 010 010 111
J 001 001 001 101 010
K 101 101 110 101 101
L 100 100 100 100 111
M 10001 11011 10101 10001 10001
N 1001 1101 1011 1001 1001
O 111 101 101 101 111
P 111 101 111 100 100
Q 111 101 101 111 001
R 110 101 110 101 101
S 111 100 111 001 111
T 111 010 010 010 010
U 101 101 101 101 111
V 101 101 101 101 010
W 10001 10001 10101 11011 10001
X 101 101 010 101 101
Y 101 101 010 010 010
Z 111 001 010 100 111
0 111 101 101 101 111
1 010 110 010 010 111
2 111 001 111 100 111
3 111 001 011 001 111
4 101 101 111 001 001
5 111 100 111 001 111
6 111 100 111 101 111
7 111 001 010 010 010
8 111 101 111 101 111
9 111 101 111 001 111
+ 000 010 111 010 000
! 1 1 1 0 1
? 111 001 011 000 010
. 0 0 0 0 1
- 000 000 111 000 000
, 00 00 00 01 10
: 0 1 0 1 0
% 101 001 010 100 101
* 000 101 010 101 000
'''); TINY[' '] = ['00'] * 5


def words(text, c='#ffffff', edge=None, font=TINY, k=1, fade=None):
    """Writes a line. fade: colours from the top of a letter to its foot."""
    rows = len(font['A']); w = sum((len(font[ch][0]) + 1) * k for ch in text) - k; a = Art(w, rows * k); x = 0
    for ch in text:
        for j, row in enumerate(font[ch]):
            for i, b in enumerate(row):
                if b == '1': a.box(x + i * k, j * k, k, k, fade[min(j * len(fade) // rows, len(fade) - 1)] if fade else c)
        x += (len(font[ch][0]) + 1) * k
    if edge:
        out = Art(a.w + 2, a.h + 2 + (k > 1) * (k - 1))
        for d in range(k if k > 1 else 1): out.paste(a.around(edge).filled(edge), 0, d)
        return out.paste(a, 1, 1)
    return a


# ---- The cast
INK = {'h': '#2b1d2a', 'H': '#47303f', 's': '#d99a6c', 'S': '#b97850', 'e': '#1c1420', 'g': '#4fb548', 'G': '#348a3a', 'l': '#86d95c',
       'b': '#e0793a', 'B': '#b2552c', 'n': '#34406e', 'N': '#252d52', 'w': '#f4f1e8', 'W': '#c3bfb8',
       'o': '#e39a4b', 'O': '#b8702f', 'c': '#fbe6c4', 'r': '#d8403f', 'R': '#a12a3c', 'k': '#1c1420', 'y': '#ffd23f', 'Y': '#f2a428', 'L': '#fff6c2', 'p': '#8a4fc4', 'P': '#5b2f94', 't': '#5dc8e0'}
HEAD = ['....hhhhh...', '...hhhHhhhh.', '..hhhhhhhhh.', '..hhhhhssh..', '..hhhsssess.', '..hhssssess.', '...hsssssss.', '....Sssss...']
BODY = ['.bb.GgggG...', 'bbbbggggl...', 'bBbbggggg...', 'bBbbgggGg...', 'bBbbggGGgs..', 'BBBbgggggs..', '.BB.ggggg...', '....GGGGG...']
LEGS = [['....nnnnn...', '....nn.nnn..', '...NN...nn..', '..NN....nn..', '..WW....www.'], ['....nnnnn...', '....nnnn....', '....Nnnn....', '...NN.nn....', '...W..www...'],
        ['....nnnnn...', '....NN.nn...', '...nn...NN..', '..nn....NN..', '..ww....WWW.'], ['....nnnnn...', '....nnNN....', '....nnNN....', '...nn.NN....', '...w..WWW...']]
STAND = ['....nnnnn...', '....nn.nn...', '....nn.nn...', '....nn.nn...', '....www.www.']
TUCK = ['....nnnnnn..', '...nnn..nnn.', '..NNN...www.', '..WW........']
DOG = ['..........o.o..', 'o.........ooo..', 'oo.......ookoo.', '.o.......ooooow', '.oooooooorrcc..', '..ooooooooo....', '..oOoooocco....']
PAWS = [['..O.o....O.o...', '.O...o..O...o..'], ['...Oo....Oo....', '...Oo....Oo....'], ['..o.O....o.O...', '.o...O..o...O..'], ['...oO....oO....', '...oO....oO....']]
BUG = ['k..k.........', '.kk...RRRR...', '.ppp.RrrRRR..', 'pwkpRrrkRRkR.', 'pwkpRrRRRRRRR', '.pppRRkRRkRRR', '..kkRRRRRRRk.']
FEET = [['..k..k...k...', '.k..k...k....'], ['...k..k...k..', '...k...k...k.']]

hero = lambda *rows: Art(12, sum(map(len, rows))).sprite(sum(rows, []))
RUN = strip(*[Art(12, 22).sprite(HEAD + BODY + l, 0, 1 - i % 2) for i, l in enumerate(LEGS)])
IDLE = strip(hero(HEAD, BODY, STAND), hero(HEAD, BODY, STAND), hero(HEAD, BODY, STAND), hero([r.replace('e', 'S') for r in HEAD], BODY, STAND))


def leaping():
    a = Art(14, 20).sprite(HEAD + [r.replace('s', '.') for r in BODY] + TUCK)
    a.box(9, 9, 2, 1, INK['g']); a.box(11, 6, 1, 3, INK['g']); a.box(11, 4, 2, 2, INK['s']); return a


def cheering(up):
    a = Art(18, 23).sprite([r.replace('b', '.').replace('B', '.') for r in HEAD + [q.replace('s', '.') for q in BODY] + (TUCK if up else STAND)], 3, 0 if up else 1)
    y = 0 if up else 1
    for x, d in ((6, -1), (12, 1)):
        a.box(x + d * 1 - (d < 0), y + 9, 2, 1, INK['g']); a.box(x + d * 3, y + 5, 1, 4, INK['g']); a.box(x + d * 3 - (d < 0), y + 3, 2, 2, INK['s'])
    return a


LEAP = leaping(); CHEER = strip(cheering(0), cheering(1))
DOGRUN = strip(*[Art(15, 9).sprite(DOG + p) for p in PAWS])
DOGSIT = strip(Art(15, 9).sprite(DOG + PAWS[1]), Art(15, 9).sprite(['..........o.o..', '..........ooo..', '.........ookoo.', 'oo.......ooooow', 'ooooooooorrcc..', '..ooooooooo....', '..oOoooocco....'] + PAWS[1]))
DOGHEAD = strip(Art(9, 7).sprite(['..o.o....', '..ooo....', '.ookoo...', '.ooooow..', 'oorcc....', 'oorrr....', 'oocc.....']), Art(9, 7).sprite(['.........', 'o.ooo....', 'oookoo...', '.ooooow..', 'oorccr...', 'oorrr....', 'oocc.....']))
BUGWALK = strip(*[Art(13, 9).sprite(BUG + f) for f in FEET]); BUGFLAT = Art(13, 3).sprite(['.k..RRRR.....', 'pwkpRrrRRRRR.', 'ppppRRkRRkRRR'])
BUGSPIN = strip(Art(13, 9).sprite(BUG + FEET[0]), Art(13, 9).sprite(BUG + FEET[0]).flipped(True))
COIN = strip(*[Art(7, 7).sprite(f) for f in (['..yyy..', '.yLLYy.', 'yLyyYYy', 'yLyyYYy', 'yLyyYYy', '.yYYYy.', '..yyy..'], ['...y...', '..yLy..', '..yLy..', '..yLy..', '..yLy..', '..yLy..', '...y...'], ['...Y...', '...y...', '...y...', '...y...', '...y...', '...y...', '...Y...'], ['...y...', '..yLy..', '..yLy..', '..yLy..', '..yLy..', '..yLy..', '...y...'])])
HEART = Art(7, 6).sprite(['.rr.rr.', 'rLrrrrr', 'rrrrrrr', '.rrrrr.', '..rrr..', '...r...'])
GEM = Art(9, 9).sprite(['....l....', '...lLl...', '..lLlgg..', '.lLllggg.', 'lLlllgggG', '.llllggG.', '..lllgG..', '...lgG...', '....G....'])


def boom(r, seed=1):
    """An explosion in five frames."""
    q = random.Random(seed); f = []
    for i, (a, b) in enumerate(((.35, 0), (.7, 0), (1, .35), (1.05, .75), (1.1, 1.0))):
        x = Art(2 * r + 6, 2 * r + 6); c = r + 3
        for k in range(9):
            t = k * .7 + i * .2; x.disc(c + math.cos(t) * r * a * .6, c + math.sin(t) * r * a * .6, r * a * .42, '#f2553d' if i < 3 else '#8a5a6c')
        if i < 4: x.disc(c, c, r * a * .62, '#ff9a3d'); x.disc(c, c, r * a * .4, '#ffe36b' if i < 3 else '#ff9a3d')
        if i < 2: x.disc(c, c, r * a * .3, '#ffffff')
        if b:
            for yy in range(x.h):
                for xx in range(x.w):
                    if (xx - c) ** 2 + (yy - c) ** 2 < (r * b * .8) ** 2 or q.random() < b * .35: x.clear(xx, yy)
        f.append(x)
    return strip(*f)


def rocket():
    """Stands up, 19 by 40."""
    a = Art(19, 40); w, W, r, R = INK['w'], INK['W'], INK['r'], INK['R']
    for y in range(32):
        h = min(6, int((y + 1) ** .62 * 1.05)); a.box(9 - h, y, 2 * h + 1, 1, r if y < 7 else w); a.box(9 + h - min(h, 2), y, min(h, 2) + 1, 1, R if y < 7 else W)
    for i in range(12):
        k = min(i // 2 + 1, 6); a.box(3 - k // 2 - 1, 22 + i, k // 2 + 1, 1, r); a.box(16, 22 + i, k // 2 + 1, 1, R)
    a.box(3, 30, 13, 2, r); a.box(5, 32, 9, 2, '#4a4658'); a.box(6, 34, 7, 1, '#2f2c3d'); a.disc(9, 13, 4, '#34406e'); a.disc(9, 13, 3, '#8bcbf0'); a.box(3, 19, 13, 1, W); return a


FIRE = strip(*[Art(9, 14).sprite(f) for f in (['..yyyyy..', '..yLLLy..', '.yyLLLyy.', '.yyLLLyy.', '.YyyLyyY.', '.YYyyyYY.', '..YyyyY..', '..YYyYY..', '...YyY...', '...YYY...', '....Y....', '....Y....'], ['..yyyyy..', '..yLLLy..', '..yLLLy..', '.yyLLLyy.', '.yyyLyyy.', '.YyyLyyY.', '.YYyyyYY.', '..YyyyY..', '..YYyYY..', '...YyY...', '...YYY...', '...Y.Y...', '....Y....', '....Y....'])])
CAR_INK = {'r': '#e2483f', 'R': '#a92c38', 'w': '#dff3ff', 'k': '#1c1420', 'm': '#8b93a8', 'y': '#ffe36b', 'd': '#3b3550', 'f': '#ff8b7e'}


def car(people=True, body=CAR_INK, driver=None):
    """Two frames, 44 by 26."""
    out = []
    for i in range(2):
        a = Art(44, 26)
        if people: a.paste(driver or Art(12, 13).sprite(HEAD + BODY[:5]), 16, 2); a.sprite([['..o.o....', '..ooo....', '.ookoo...', '.ooooow..', 'oorcc....', 'oorrr....', 'oocc.....'], ['.........', 'o.ooo....', 'oookoo...', '.ooooow..', 'oorccr...', 'oorrr....', 'oocc.....']][i], 6, 8) if not driver else None
        a.line(29, 15, 26, 9, body['w']); a.line(30, 15, 27, 9, body['w'])
        a.box(4, 15, 36, 3, body['r']); a.box(2, 17, 41, 4, body['r']); a.box(1, 18, 1, 3, body['R']); a.box(4, 15, 30, 1, body['f']); a.box(2, 20, 41, 2, body['R']); a.box(0, 14, 7, 1, body['R']); a.box(1, 15, 1, 2, body['R'])
        a.box(41, 17, 2, 2, body['y']); a.box(1, 18, 2, 1, '#ffb0a0'); a.box(20, 17, 1, 4, body['R'])
        for x in (10, 34): a.disc(x, 21, 4, body['k']); a.disc(x, 21, 2, body['m']); a.dot(x + (1 if i else -1), 21, body['k']); a.dot(x, 21 + (1 if i else -1), body['k'])
        out.append(a)
    return strip(*out)


def bubble(text, c='#1c1420'):
    t = words(text, c); a = Art(t.w + 6, t.h + 8); a.box(1, 0, a.w - 2, t.h + 4, '#ffffff'); a.box(0, 1, a.w, t.h + 2, '#ffffff'); a.box(4, t.h + 4, 3, 1, '#ffffff'); a.box(4, t.h + 5, 2, 1, '#ffffff'); a.dot(4, t.h + 6, '#ffffff')
    return a.paste(t, 3, 2).around('#1c1420')


# ---- Nature
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
DAY = dict(sky=['#3f9be0', '#62b3ea', '#8bcbf0', '#b5dff2', '#ddeee6', '#fbeac0'], far=('#8ea3cf', '#7488ba', '#ffffff', '#d3def3'), mid=('#6a8f95', '#527680', '#f4fbff', '#bcd2e2'),
           hill='#79b466', hill2='#66a257', pine=('#2f7350', '#43906a', '#5a3d2b'), pine2=('#4e9168', '#62a67a', '#6b4b35'), grass='#8fd257', grass2='#6fb945', soil='#a8693f', soil2='#8b5233', soil3='#c48552',
           name=('#ffffff', '#ffffff', '#fff0b3', '#ffcf4d'), edge='#2b3a67', cloud=('#ffffff', '#d9ebf7'), flower=('#ff6f91', '#ffffff', '#ffd23f'), log=('#9a6238', '#6e4226', '#e0b07a'), water=('#3f8fe0', '#8fd0ff', '#2f6fc0'))
NIGHT = dict(sky=['#0a0e24', '#10163a', '#1b1f54', '#33296e', '#5a3680', '#92487f', '#d2686f'], far=('#3d3f78', '#2d2e60', '#cdd3f5', '#8a8fca'), mid=('#2a3260', '#1f264d', '#a5b0e0', '#6a74ae'),
             hill='#1f3b4c', hill2='#19313f', pine=('#0f2a30', '#1a3f43', '#1c1a24'), pine2=('#173842', '#224b54', '#221f2b'), grass='#3f8a4f', grass2='#2c6a43', soil='#4d3247', soil2='#3a2538', soil3='#63415a',
             name=('#ffffff', '#ffffff', '#d5f5a0', '#8ee04e'), edge='#0a0e24', cloud=('#4a4386', '#3a3573'), flower=('#e077b0', '#c6d0ff', '#f2cf5b'), log=('#6b4338', '#4a2d2b', '#a97a5e'), water=('#2b4a9c', '#7fa0ea', '#1d3273'))


def sky(w, h, colours):
    a = Art(w, h)
    for y in range(h):
        t = y / (h - 1) * (len(colours) - 1)
        for x in range(w): a.dot(x, y, colours[min(int(t + (BAYER[y % 4][x % 4] + .5) / 16 * .7), len(colours) - 1)])
    return a


def mountains(w, h, peaks, light, dark, snow, shade, snowline):
    a = Art(w, h, True); r = random.Random(5)
    for cx, top, slope in peaks:
        jag = [r.choice((-1, 0, 0, 1)) for _ in range(h)]
        for y in range(top, h):
            half = (y - top) * slope + 1; edge = cx + jag[y] + math.sin(y * .7 + cx) * 1.5
            for x in range(int(cx - half), int(cx + half) + 1):
                lit = x < edge; white = y < top + snowline + [0, 2, 4, 1, 3, 5, 2, 0][x % 8]
                a.dot(x, y, (snow if lit else shade) if white else (light if lit else dark))
    return a


def pine(a, x, base, size, c, hi, trunk):
    a.box(x, base - 2, 1, 2, trunk)
    for t in range(3):
        top = base - 2 - size + t * size // 4
        for k in range(size // 2):
            half = k * (t + 2) // 4
            for i in range(-half, half + 1): a.dot(x + i, top + k, hi if i < 0 and (k + i) % 3 else c)


def stars(w, h, n, seed, colours=('#ffffff', '#ffffff', '#c6d0ff', '#ffe9b0'), wrap=False):
    r = random.Random(seed); a = Art(w, h, wrap)
    for _ in range(n):
        x, y = r.randrange(w), r.randrange(h); a.dot(x, y, r.choice(colours))
        if r.random() < .1: [a.dot(x + i, y + j, '#8e96d6') for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    return a


def meadow(w, c, seed=11, deep=20):
    """Ground with grass on top. The grass starts 5 pixels below the top."""
    r = random.Random(seed); a = Art(w, 5 + deep, True); g = 5
    a.box(0, g, w, 2, c['grass']); a.box(0, g + 2, w, 1, c['grass2']); a.box(0, g + 3, w, deep, c['soil'])
    for x in range(w):
        if r.random() < .5: a.dot(x, g + 3, c['grass2'])
        if r.random() < .3: a.dot(x, g - 1, c['grass'])
        if r.random() < .1: a.dot(x, g - 2, c['grass'])
    for _ in range(w // 4): a.box(r.randrange(w), g + 5 + r.randrange(max(1, deep - 6)), r.choice((2, 3, 4)), 1, r.choice((c['soil2'], c['soil2'], c['soil3'])))
    for _ in range(w // 14):
        x = r.randrange(w); f = r.choice(c['flower']); a.box(x, g - 2, 1, 2, c['grass2']); a.box(x - 1, g - 4, 3, 1, f); a.box(x, g - 5, 1, 3, f); a.dot(x, g - 4, '#ffe36b')
    return a


def log(c):
    a = Art(15, 7); k, d, r = c['log']; a.box(0, 0, 15, 7, k); a.box(0, 6, 15, 1, d); a.box(3, 2, 6, 1, d); a.box(1, 4, 4, 1, d); a.box(11, 0, 4, 7, r); a.box(12, 2, 2, 3, d); a.dot(12, 3, r); return a


# ---- The film: everything is a place in time, and becomes CSS
class Road:
    """How far the world has gone by. Takes (second, speed) points."""
    def __init__(self, *points, step=1 / 120):
        self.step, self.at, d = step, [0], 0; end = points[-1][0]; t = 0
        self.start = points[0][0]
        while t < end - self.start:
            now = self.start + t
            for (a, v), (b, w) in zip(points, points[1:]):
                if a <= now < b: d += (v + (w - v) * (now - a) / (b - a)) * step; break
            self.at.append(d); t += step

    def __call__(self, t):
        i = (t - self.start) / self.step
        if i <= 0: return 0
        if i >= len(self.at) - 1: return self.at[-1]
        k = int(i); return self.at[k] + (self.at[k + 1] - self.at[k]) * (i - k)

    def when(self, far):
        lo, hi = self.start, self.start + len(self.at) * self.step
        for _ in range(40):
            m = (lo + hi) / 2; lo, hi = (m, hi) if self(m) < far else (lo, m)
        return lo


def leap(t, mid, half, high): return max(0, high * (1 - ((t - mid) / half) ** 2)) if abs(t - mid) < half else 0


class Film:
    FPS = 24
    def __init__(self, w, h, seconds):
        self.w, self.h, self.T = w, h, seconds; self.body, self.css, self.defs, self.ids, self.n, self.loops = [], [], [], {}, 0, set(); self.spans = [(0, seconds)]

    def picture(self, art):
        key = base64.b64encode(art.png()).decode()
        if key not in self.ids:
            self.ids[key] = f'i{len(self.ids)}'; self.defs.append(f'<image id="{self.ids[key]}" width="{art.w}" height="{art.h}" href="data:image/png;base64,{key}"/>')
        return f'<use href="#{self.ids[key]}"/>'

    def scene(self, *spans, shake=None):
        """What follows belongs to these seconds only. A span that starts after the end of the story is time before its start."""
        self.spans = spans or [(0, self.T)]; self.n += 1; k = f's{self.n}'; on = sorted(spans); keys = []; e = .002
        if spans and not (len(on) == 1 and on[0] == (0, self.T)):
            if on[0][0] > 0: keys.append('0%{visibility:hidden}')
            for a, b in on:
                if a > 0: keys.append(f'{self.pc(a) - e:.3f}%{{visibility:hidden}}')
                keys.append(f'{self.pc(a):.3f}%{{visibility:visible}}')
                if b < self.T: keys += [f'{self.pc(b) - e:.3f}%{{visibility:visible}}', f'{self.pc(b):.3f}%{{visibility:hidden}}']
            keys.append(f'100%{{visibility:{"visible" if on[-1][1] >= self.T else "hidden"}}}')
            self.css.append(f'.{k}{{animation-name:{k}}}@keyframes {k}{{{"".join(keys)}}}')
            self.body.append(f'<g class="a {k}">')
        else: self.body.append('<g>')
        name = self.track(shake) if shake else ''
        self.body.append(f'<g class="{name}">' if name else '<g>')

    def end(self): self.body.append('</g></g>'); self.spans = [(0, self.T)]

    def pc(self, t): return t / self.T * 100

    def track(self, fn, step=False):
        """Turns a function of time into keyframes, and gives the class."""
        runs = []  # lists of (time, value), a new list after each jump
        for a, b in sorted(self.spans):
            n = max(1, round((b - a) * self.FPS)); last = None; run = []
            for i in range(n + 1):
                t = a + (b - a) * i / n; v = fn(t - self.T if a > self.T * .6 and len(self.spans) > 1 else t)
                if v is not None: v = tuple(v) + ((1, 1) if len(v) == 2 else ())
                if v is None:
                    if run: runs.append(run + [(t, run[-1][1])]); run = []
                elif run and (step and v != last or abs(v[0] - last[0]) > 24 or abs(v[1] - last[1]) > 24):
                    if step: run.append((t, last))
                    elif len(run) > 1:
                        p, q = run[-2], run[-1]; run.append((t, tuple(2 * m - o for m, o in zip(q[1], p[1]))))
                    runs.append(run); run = [(t, v)]
                else: run.append((t, v))
                last = v
            if run: runs.append(run)
        if not runs: return None
        every = [v for r in runs for _, v in r]
        scaled = any(v[2:] != (1, 1) for v in every)
        css = lambda v: f'translate({self.num(v[0])}px,{self.num(v[1])}px)' + (f'scale({self.num(v[2], 3)},{self.num(v[3], 3)})' if scaled else '')
        away = 'translate(-999px,0px)' + ('scale(1,1)' if scaled else '')
        if all(v == every[0] for v in every) and abs(runs[0][0][0] - self.spans[0][0]) < .1 and abs(runs[-1][-1][0] - self.spans[-1][1]) < .1 and len(runs) == len(self.spans):
            return f'" transform="translate({self.num(every[0][0])} {self.num(every[0][1])})' + (f' scale({every[0][2]} {every[0][3]})' if scaled else '')
        keys, e, before = [], .002, -1
        def key(p, v):
            nonlocal before
            p = max(p, before + .001) if before >= 0 else p; before = p
            if p <= 100.0005: keys.append((f'{min(p, 100):.3f}'.rstrip('0').rstrip('.'), v))
        if self.pc(runs[0][0][0]) > e: key(0, away); key(self.pc(runs[0][0][0]) - e, away)
        for i, r in enumerate(runs):
            points = self.thin(r) if not step else [r[0], r[-1]]
            tail = self.pc(r[-1][0]) - e if self.pc(r[-1][0]) < 99.99 else 100
            for t, v in points[:-1]: key(self.pc(t), css(v))
            key(max(tail, self.pc(points[0][0])), css(points[-1][1]))
            nxt = runs[i + 1][0][0] if i + 1 < len(runs) else None
            if nxt is None and tail < 100: key(tail + e, away); key(100, away)
            elif nxt is not None and nxt - r[-1][0] > .01: key(tail + e, away); key(self.pc(nxt) - e, away)
        out = []  # neighbours with the same value need only their first and last key
        for k in keys: out.append(k)
        self.n += 1; name = f'a{self.n}'
        self.css.append(f'.{name}{{animation-name:{name}}}@keyframes {name}{{' + ''.join(f'{p}%{{transform:{v}}}' for p, v in out) + '}'); return f'a {name}'

    @staticmethod
    def num(v, d=1): return f'{v:.{d}f}'.rstrip('0').rstrip('.') if d and '.' in f'{v:.{d}f}' else f'{v:.0f}'

    def thin(self, run):
        """Leaves out every point that lies on the line between its neighbours."""
        keep = [0, len(run) - 1]; todo = [(0, len(run) - 1)]
        while todo:
            a, b = todo.pop()
            if b - a < 2: continue
            (ta, va), (tb, vb) = run[a], run[b]; worst, at = 0, None
            for i in range(a + 1, b):
                t, v = run[i]; f = (t - ta) / (tb - ta or 1)
                d = max(abs(v[j] - va[j] - (vb[j] - va[j]) * f) / (.35 if j < 2 else .02) for j in range(4))
                if d > worst: worst, at = d, i
            if worst > 1: keep.append(at); todo += [(a, at), (at, b)]
        return [run[i] for i in sorted(keep)]

    def put(self, art, fn=(0, 0), beat=0, frame=None, late=0):
        """Places a picture. fn: a place, or a function of time that gives one or None. beat: seconds for one round of a strip.
        frame: a function that gives the number of the frame instead."""
        n = getattr(art, 'n', 1); w = art.w // n; far = w + 2  # an empty gap keeps the next frame from peeking in
        if n > 1:
            spaced = Art(far * n, art.h)
            for i in range(n):
                for y in range(art.h): spaced.p[y][far * i:far * i + w] = art.p[y][w * i:w * i + w]
            art = spaced
        inner = self.picture(art)
        if n > 1:
            if frame: cls = self.track(lambda t: (-far * max(0, min(n - 1, int(frame(t)))), 0), step=True) or ''
            else:
                cls = f'l{far}x{n}x{round(beat * 100)}'
                if cls not in self.loops: self.loops.add(cls); self.css.append(f'.{cls}{{animation:{cls} {beat:g}s steps({n}) infinite}}@keyframes {cls}{{to{{transform:translateX(-{far * n}px)}}}}')
                if late: cls += f'" style="animation-delay:-{late:g}s'
            inner = f'<svg width="{w}" height="{art.h}" viewBox="0 0 {w} {art.h}"><g class="{cls}">{inner}</g></svg>'
        self.wrap(inner, fn)

    def wrap(self, inner, fn):
        if not callable(fn): self.body.append(f'<g transform="translate({fn[0]:g} {fn[1]:g})">{inner}</g>' if tuple(fn) != (0, 0) else inner); return
        name = self.track(fn)
        if name: self.body.append(f'<g class="{name}">{inner}</g>')

    def rect(self, w, h, c, fn, extra=''): self.wrap(f'<rect width="{w}" height="{h}" fill="{c}" {extra}/>', fn)

    def roll(self, art, y, far):
        """A layer without an end. far: a function of time, how far it has gone by."""
        pic = self.picture(art); self.wrap(pic + pic.replace('/>', f' x="{art.w}"/>'), lambda t: (-(far(t) % art.w), y))

    def save(self, name, label, corners=True):
        w, h = self.w, self.h
        edge = f'<clipPath id="e"><path d="M3 0H{w-3}V1H{w-1}V3H{w}V{h-3}H{w-1}V{h-1}H{w-3}V{h}H3V{h-1}H1V{h-3}H0V3H1V1H3Z"/></clipPath>'
        still = '@media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}'
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * 4}" height="{h * 4}" role="img" aria-label="{label}" shape-rendering="crispEdges"><style>image{{image-rendering:pixelated}}'
               f'.a{{animation:0s linear infinite;animation-duration:{self.T:g}s}}{"".join(self.css)}{still}</style><defs>{edge}{"".join(self.defs)}</defs>{"<g clip-path=" + chr(34) + "url(#e)" + chr(34) + ">" if corners else "<g>"}{"".join(self.body)}</g></svg>')
        with open(os.path.join(HERE, name), 'w') as f: f.write(svg)
        print(f'{name}: {len(svg) // 1024} KB, {len(self.css)} moves')
