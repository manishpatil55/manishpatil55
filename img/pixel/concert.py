"""The concert around the live song card: a roof, a tower on each side and the crowd. The card itself is the big screen in the middle.
Run this file to draw it again. 210 wide in all: 48 for a tower, 114 for the card, 55.2 high like the card."""
from kit import *
INKS, T, SIDE, HIGH = '#1c1420', 24, 48, 114 * 184 / 380
BEAT = '.jump{animation:jump .25s ease-out infinite alternate}@keyframes jump{to{transform:translateY(-3px)}}.slow{animation:jump .5s ease-in-out infinite alternate}.cone{animation:cone .5s ease-out infinite}@keyframes cone{0%{transform:scale(1.28)}60%,100%{transform:scale(1)}}.sway{animation:sway 1s ease-in-out infinite alternate}@keyframes sway{from{transform:rotate(-9deg)}to{transform:rotate(9deg)}}.beam{animation:beam 4s ease-in-out infinite alternate}@keyframes beam{from{transform:rotate(-24deg)}to{transform:rotate(24deg)}}'
LOOKS = lambda night: dict(frame='#0d1117', truss='#3b4258', truss2='#565f7c', floor='#171029', floor2='#241a3f', box='#1b1332', box2='#2c2250', cone='#4b3b78') if night else dict(frame='#ffffff', truss='#8b93a8', truss2='#c3c9da', floor='#8a5a35', floor2='#a9693f', box='#3b4258', box2='#565f7c', cone='#8b93a8')
late = lambda s: f'style="animation-delay:-{s:g}s"'


def bar(w, c):
    """A steel bar with a zigzag in it, 7 high."""
    a = Art(w, 7).box(0, 0, w, 1, c['truss2']).box(0, 6, w, 1, c['truss'])
    for x in range(w): a.dot(x, 1 + abs((x % 10) - 5), c['truss'])
    return a


def roof(night):
    c, d = LOOKS(night), NIGHT if night else DAY; f = Film(210, 34, T); f.css.append(BEAT); a = Art(210, 34).paste(sky(210, 52, d['sky']))
    if night: a.paste(stars(210, 30, 50, 21))
    else: [a.box(x, y + 4, 26, 3, d['cloud'][1]).box(x + 4, y + 2, 17, 3, d['cloud'][0]).box(x + 9, y, 9, 3, d['cloud'][0]) for x, y in ((16, 15), (168, 18))]
    f.put(a); cols = ('#ff5d7a', '#ffd23f', '#5dc8e0', '#b584ea', '#57c274')
    for i, x in enumerate((12, 34, 176, 198)): f.body.append(f'<g transform="translate({x} 9)"><g class="beam" {late(i * 1.7)}><path d="M-1 0H1L9 40H-9Z" fill="{cols[i]}" opacity="{".38" if night else ".5"}"/></g></g>')
    f.put(bar(210, c), (0, 1))
    for i, x in enumerate((12, 34, 176, 198)): f.put(Art(5, 4).box(0, 0, 5, 3, '#2b3146').box(1, 3, 3, 1, cols[i]), (x - 2, 7))
    for x in range(47, 166, 9):  # little flags
        k = (x - 47) // 9; f.body.append(f'<g transform="translate({x} 8)"><g class="sway" {late(k * .3)}>{f.picture(Art(7, 5).box(0, 0, 7, 1, cols[k % 5]).box(1, 1, 5, 1, cols[k % 5]).box(2, 2, 3, 2, cols[k % 5]).box(3, 4, 1, 1, cols[k % 5]))}</g></g>') if not night else None
    sign = Art(104, 20).box(0, 0, 104, 20, INKS).box(1, 1, 102, 18, '#a12a3c').box(4, 4, 96, 12, '#2a1020'); f.put(Art(2, 7).box(0, 0, 2, 7, c['truss']), (64, 7)); f.put(Art(2, 7).box(0, 0, 2, 7, c['truss']), (144, 7)); f.put(sign, (53, 12))
    bulbs = [(x, y) for x in range(2, 103, 6) for y in (2, 17)] + [(x, y) for y in (7, 12) for x in (2, 101)]
    for g in (0, 1):
        b = Art(104, 20); [b.box(x, y, 1, 1, '#fff0b3') for i, (x, y) in enumerate(bulbs) if (x // 6 + (y > 9)) % 2 == g]; f.put(b, lambda t, g=g: (53, 12) if int(t * 4) % 2 == g else None)
    for s, p, q in (('NOW ON STAGE', 0, 8), ('REAL SONG, REAL ME', 8, 16), ('PRESS THE SCREEN', 16, 24)):
        w = words(s, '#ffe36b', font=BIG if len(s) < 14 else TINY); w = words(s, '#ffe36b') if w.w > 94 else w; f.put(w, lambda t, p=p, q=q, w=w: (53 + (104 - w.w) // 2, 12 + (20 - w.h) // 2) if p <= t < q else None)
    f.put(Art(210, 1).box(0, 0, 210, 1, c['frame']), (0, 33)); f.save(f'stage-top-{"dark" if night else "light"}.svg', 'The roof of a stage. A sign says: now on stage', corners=False)


def speaker(f, c, x, y, w, h, o=0):
    f.put(Art(w, h).box(0, 0, w, h, INKS).box(1, 1, w - 2, h - 2, c['box']).box(1, 1, w - 2, 1, c['box2']), (x, y)); r = min(w, h) // 2 - 3
    f.body.append(f'<g transform="translate({x + w / 2 - .5} {y + h / 2 - .5})"><g class="cone" {late(o)}><g transform="translate(-{r} -{r})">{f.picture(Art(2 * r + 1, 2 * r + 1).disc(r, r, r, c["cone"]).disc(r, r, max(1, r - 2), INKS).disc(r, r, max(0, r - 4), c["truss2"]))}</g></g></g>')


NOTE = lambda col: Art(6, 7).box(2, 0, 1, 6, col).box(3, 0, 3, 1, col).box(5, 1, 1, 3, col).box(0, 5, 3, 2, col)


def side(night, right):
    c, d = LOOKS(night), NIGHT if night else DAY; f = Film(SIDE, 56, T); f.h = round(HIGH, 3); f.css.append(BEAT); a = Art(SIDE, 56)
    back = sky(SIDE, 56, ['#33296e', '#5a3680', '#92487f'] if night else ['#8bcbf0', '#b5dff2', '#ddeee6']); a.paste(back); f.put(a)
    if not right:  # me and the guitar, on top of nothing but confidence
        speaker(f, c, 1, 1, 20, 20, .1); speaker(f, c, 1, 21, 20, 23, 0); f.put(Art(SIDE, 13).box(0, 0, SIDE, 13, c['floor']).box(0, 0, SIDE, 2, c['floor2']), (0, 44))
        both = []
        for i in range(2):
            g = Art(26, 24).sprite(STAND, 3, 18).sprite(HEAD + plain_body(), 3, 2 + i); y = 2 + i; g.box(4, y + 3, 3, 1, '#ff5d7a').box(3, y + 3, 9, 1, '#ff5d7a').box(2, y + 4, 2, 2, '#ff5d7a')
            g.line(9, y + 12, 23, y + 7, '#6e4226', 1).box(22, y + 5, 3, 3, '#e0b07a').disc(8, y + 13, 3, '#e2483f').disc(11, y + 13, 2, '#e2483f').box(8, y + 13, 3, 1, '#1c1420').box(9 - i, y + 11 + i, 2, 2, INK['s']).box(17, y + 8, 2, 2, INK['s']).box(7, y + 9, 2, 3, INK['g']); both.append(g)
        f.put(strip(*both), (20, 21), .5)
        for o in range(3): f.put(NOTE(('#ffd23f', '#ff8ab5', '#8fd0ff')[o]), lambda t, o=o: (lambda p: (30 + 6 * math.sin(p * 8 + o * 2), 18 - p * 24) if p < .9 else None)((t / 3 + o / 3) % 1))
        for s, p, q, x in (('E MINOR!', 6, 8, 9), ('SOLO!', 17, 19, 19)): b = bubble(s); f.put(b, lambda t, p=p, q=q, x=x: (x, 6 + (t < p + .1)) if p < t < q else None)
    else:  # the cat is the DJ
        speaker(f, c, 27, 1, 20, 20, .1); speaker(f, c, 27, 21, 20, 23, 0); f.put(Art(SIDE, 13).box(0, 0, SIDE, 13, c['floor']).box(0, 0, SIDE, 2, c['floor2']), (0, 44)); fur = '#15111f'; frames = []
        for i in range(4):
            k = Art(24, 20); y = i % 2; k.disc(11, 14 + y, 6, fur, 6).disc(10, 7 + y, 5, fur, 4).box(5, 1 + y, 2, 3, fur).box(13, 1 + y, 2, 3, fur)
            [k.box(x, 6 + y, 2, 2, '#b8f26b').dot(x + (i > 1), 6 + y, INKS) for x in (7, 12)]; k.box(10, 9 + y, 1, 1, '#ff9a8a').box(4, 4 + y, 2, 5, '#ff5d7a').box(15, 4 + y, 2, 5, '#ff5d7a').box(6, 2 + y, 9, 1, '#ff5d7a'); k.box(4 + i % 2, 15, 2, 4, fur).box(16 - i % 2, 15, 2, 4, fur); frames.append(k)
        f.put(strip(*[x.copy() for x in frames]), (2, 15), 1); f.put(Art(28, 13).box(0, 0, 28, 13, INKS).box(1, 1, 26, 11, '#5b2f94').box(1, 1, 26, 1, '#b584ea').paste(words('DJ CAT', '#ffe36b'), 3, 5), (1, 33))
        for x in (4, 18): f.put(strip(*[Art(8, 3).box(1, 0, 6, 1, INKS).box(0, 1, 8, 1, INKS).box(1, 2, 6, 1, INKS).box(1 + 2 * i, 1, 2, 1, '#5dc8e0') for i in range(3)]), (x, 31), .5)
        cup = Art(8, 7).sprite(['wwwww...', 'whhhwww.', 'wwwww.w.', 'wgwgwww.', 'wwwww...', '.WWW....'])
        mug = lambda t: (36, 38) if t < 13 or t > 22.5 else (36 + (t - 13) * 10, 38 + 90 * (t - 13) ** 2) if t < 13.5 else None
        f.put(cup, mug); paw = Art(9, 2).box(0, 0, 9, 2, fur).box(8, 0, 1, 2, '#f4f1e8'); f.put(paw, lambda t: (min(28, 20 + (t - 12.3) * 14), 39) if 12.3 < t < 13.3 else None)
        for o in range(2): f.put(NOTE(('#57c274', '#ffd23f')[o]), lambda t, o=o: (lambda p: (22 + 4 * math.sin(p * 8 + o * 2), 16 - p * 24) if p < .9 else None)((t / 2.6 + o / 2) % 1))
        for s, p, q, x in (('MEOW!', 3, 5, 12), ('OOPS.', 13.8, 15.6, 12), ('DROP!', 19, 20.6, 10)): b = bubble(s); f.put(b, lambda t, p=p, q=q, x=x, b=b: (x, 1 + (t < p + .1)) if p < t < q else None)
    f.put(Art(1, 56).box(0, 0, 1, 56, c['frame']), (0 if right else SIDE - 1, 0))
    f.save(f'stage-{"right" if right else "left"}-{"dark" if night else "light"}.svg', 'A cat in headphones is the DJ' if right else 'The pixel me plays the guitar in front of a tower of speakers', corners=False)


def plain_body(): return [r.replace('b', '.').replace('B', '.') for r in BODY]


def fan(hair, shirt, skin, arms, edge=None):
    """Somebody seen from behind, 15 by 24, arms up or not."""
    a = Art(15, 26)
    if arms: a.box(1, 3, 2, 11, skin).box(12, 3, 2, 11, skin).box(1, 1, 2, 2, skin).box(12, 1, 2, 2, skin)
    a.box(6, 11, 3, 2, skin).disc(7, 7, 4, hair).box(4, 9, 7, 2, hair).box(2, 13, 11, 13, shirt).box(1, 14, 1, 12, shirt).box(13, 14, 1, 12, shirt); return a


def crowd(night):
    c, d = LOOKS(night), NIGHT if night else DAY; f = Film(210, 46, T); f.css.append(BEAT); r = random.Random(8)
    a = Art(210, 46).box(0, 0, 210, 1, c['frame']).box(0, 1, 210, 9, c['floor']).box(0, 1, 210, 2, c['floor2']).box(0, 10, 210, 36, '#120c22' if night else '#5f8f4a'); [a.box(x, 5, 3, 2, ('#ff5d7a', '#ffd23f', '#5dc8e0', '#b584ea')[x // 15 % 4]) for x in range(6, 210, 15)]; f.put(a)
    hair = ('#2b1d2a', '#5a3a2c', '#1c1420', '#7a3b24', '#3a2b4c', '#4a2d2b'); skin = ('#d99a6c', '#b97850', '#8a5a3c', '#f0c09a'); dim = lambda h, k: '#' + ''.join(f'{int(v * k):02x}' for v in rgb(h))
    shirts = ('#4a5a9c', '#a84a5c', '#4f8f5b', '#8a5ab0', '#c98a3c', '#3f8f9c'); k2, k1 = (.42, .95) if night else (.72, 1)
    def row(y, step, k, o, arms, edge=False):
        for i, x in enumerate(range(o, 214, step)):
            art = fan(dim(r.choice(hair), k), dim(r.choice(shirts), k), dim(r.choice(skin), k), r.random() < arms); art = art.around(INKS) if edge else art; f.body.append(f'<g transform="translate({x} {y + r.randrange(3)})"><g class="{"jump" if r.random() < .7 else "slow"}" {late(r.choice((0, .25, .06, .31)))}>{f.picture(art)}</g></g>')
    row(9, 13, k2, -5, .45)
    def board(text, x, y, o, col): w = words(text, col); b = Art(w.w + 6, 30).box(w.w // 2 + 2, 9, 2, 21, '#b57a48').box(0, 0, w.w + 6, 10, '#f4f1e8').paste(w, 3, 3); f.body.append(f'<g transform="translate({x} {y})"><g class="slow" {late(o)}>{f.picture(b)}</g></g>')
    board('ONE MORE!', 18, 5, .2, '#d8403f'); board('I LOVE THE CAT', 128, 7, .6, '#5b2f94')
    # the dog, then a bug, carried over the heads
    f.put(strip(*[Art(15, 9).sprite(['.O..O...O..O...', '.o..o...o..o...', '..ooooooooo.o.o', '.ooocccccoo.ooo', 'oo.oooooooookoo', '...........oorr']).flipped() if i else Art(15, 9).sprite(['..O..O.O..O....', '.o..o...o..o...', '..ooooooooo.o.o', '.ooocccccoo.ooo', 'oo.oooooooookoo', '...........oorr']).flipped() for i in range(2)]), lambda t: (216 - (t - 2) * 26, 8 + 2 * math.sin(t * 12)) if 2 < t < 11.5 else None, .3)
    flip = strip(*[Art(13, 9).paste(BUGWALK, -13 * i).flipped(True) for i in range(2)]); f.put(flip, lambda t: (-14 + (t - 13) * 28, 8 + 2 * math.sin(t * 12)) if 13 < t < 21.5 else None, .2)
    row(19, 19, k1, -7, .35, True)
    for x, o in ((47, 0), (118, .25), (176, .1)):  # bugs in the front row
        b = Art(27, 18).paste(BUGWALK, 0, 0); b = Art(13, 9).paste(BUGWALK).double(2); b = b if o else b.flipped(); f.body.append(f'<g transform="translate({x} 31)"><g class="jump" {late(o)}>{f.picture(b)}</g></g>')
    if night:
        for i, x in enumerate((9, 62, 101, 149, 203)): f.body.append(f'<g transform="translate({x} {15 + i * 5 % 7})"><g class="sway" {late(i * .4)}><g transform="translate(-2 -6)">{f.picture(Art(5, 8).box(1, 3, 3, 5, "#2b3146").box(0, 0, 5, 3, "#fff6c2").box(1, 1, 3, 1, "#ffffff"))}</g></g></g>')
    else:
        ball = Art(11, 11).disc(5, 5, 5, '#ffffff').box(4, 0, 3, 11, '#ff5d7a').box(0, 4, 11, 3, '#5dc8e0').disc(5, 5, 1, '#ffd23f'); f.put(ball, lambda t: (20 + 150 * abs((t / 12) % 2 - 1), 12 - 12 * abs(math.sin(t * 2.1))))
    for i in range(26):
        col = ('#ff5d7a', '#ffd23f', '#5dc8e0', '#b584ea', '#57c274')[i % 5]; x0, o = r.randrange(210), r.random() * 4; f.rect(2, 1, col, lambda t, x0=x0, o=o: (lambda p: (x0 + 5 * math.sin(p * 9 + o), -2 + p * 48))(((t + o) / 4) % 1))
    f.save(f'stage-crowd-{"dark" if night else "light"}.svg', 'The crowd jumps. A dog and a bug are carried over the heads. Signs say: one more, and I love the cat', corners=False)


if __name__ == '__main__':
    for night in (True, False): roof(night); side(night, 0); side(night, 1); crowd(night)
