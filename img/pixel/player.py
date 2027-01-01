"""The character select screen. Six players, all of them me. Run this file to draw it again."""
from kit import *
from cards import LOOK, INKS
EACH = 4.0
PLAYERS = [('THE STUDENT', 'BTECH, COMPUTER SCIENCE', (7, 4, 9), 'READS THE ERROR MESSAGE.', 'THEN READS IT AGAIN.'),
           ('BOT TEACHER', 'COMPUTER VISION', (9, 5, 8), 'TAUGHT A CAMERA TO READ', 'FACES. IT LIKES MINE.'),
           ('LAP BREAKER', 'REINFORCEMENT LEARNING', (6, 10, 6), 'MY DRIVER CRASHED 1000S OF', 'TIMES. THEN IT GOT GOOD.'),
           ('CLOUD RANGER', 'GOOGLE ARCADE, DIAMOND', (8, 7, 7), 'HEAD IN THE CLOUDS.', 'SERVERS TOO.'),
           ('OFF DUTY', 'DRAWING AND GAMES', (4, 2, 3), 'ONE MORE LEVEL, THEN SLEEP.', 'IT IS 3 AM.'),
           ('ASTRONAUT', 'LOCKED', (0, 0, 0), 'TO UNLOCK: BUILD', 'SOMETHING THAT FLIES.')]
OX, OY, CW, CH = 5, 7, 24, 29  # where the plain me stands on a costume's canvas
plain = lambda rows, *gone: [''.join('.' if ch in gone else ch for ch in r) for r in rows]


def me(k, i):
    """Player k, picture i of 2."""
    a = Art(CW, CH); y = OY + i; ink = dict(INK); body = BODY
    if k == 1: ink.update(g='#f4f1e8', G='#c9c4d6', l='#ffffff'); body = plain(BODY, 'b', 'B')
    if k == 2: ink.update(g='#e2483f', G='#a92c38', l='#ff8b7e', n='#e2483f', N='#a92c38'); body = plain(BODY, 'b', 'B')
    if k == 3: ink.update(g='#3b82d6', G='#2a62a8', l='#6fb4ff'); body = plain(BODY, 'b', 'B')
    if k == 4: ink.update(g='#8a4fc4', G='#5b2f94', l='#b584ea', n='#6b748e', N='#4b5268', w='#ff8ab5'); body = plain(BODY, 'b', 'B')
    if k == 5: ink.update(g='#f4f1e8', G='#c9c4d6', l='#ffffff', n='#f4f1e8', N='#c9c4d6'); body = BODY
    if k == 3:  # the cape goes behind
        for j in range(12): a.box(OX + 3 - j // 3 - (j > 6 and i), y + 8 + j, 3 + j // 4, 1, '#e2483f' if j % 5 else '#a92c38')
    a.sprite(STAND, OX, OY + 16, ink).sprite(HEAD + body, OX, y, ink)
    if k == 0:
        a.box(OX + 3, y - 1, 7, 2, '#232a4d').box(OX + 1, y - 3, 11, 1, '#34406e').box(OX - 1, y - 2, 15, 1, '#34406e').box(OX + 1, y - 1, 1, 4, '#ffd23f').box(OX, y + 3, 3, 1, '#ffd23f')
        a.box(OX + 9, y + 11, 7, 5, '#d8403f').box(OX + 9, y + 11, 1, 5, '#a12a3c').box(OX + 11, y + 12, 3, 1, '#ffe08a').box(OX + 10, y + 16, 6, 1, '#f4f1e8').box(OX + 9, y + 13, 1, 2, INK['s'])
    if k == 1:
        a.box(OX + 6, y + 3, 5, 1, INKS).box(OX + 7, y + 3, 4, 3, '#5dc8e0').box(OX + 8, y + 4, 1, 1, '#ffffff').box(OX + 2, y + 4, 5, 1, INKS)
        a.box(OX + 7, y + 9, 1, 6, '#c9c4d6').line(OX + 10, y + 12, OX + 15, y + 8 - i, '#b57a48').dot(OX + 15, y + 8 - i, '#ffffff').box(OX + 10, y + 12, 1, 2, INK['s'])
    if k == 2:
        a.disc(OX + 6, y + 3, 5, '#e2483f').box(OX + 2, y + 7, 8, 1, '#a92c38').box(OX + 7, y + 2, 5, 4, '#1c1420').box(OX + 8, y + 3, 4, 2, '#5dc8e0').box(OX + 9, y + 3, 1, 1, '#ffffff').box(OX + 3, y - 2, 3, 10, '#ffffff').box(OX + 4, y - 2, 1, 10, '#ffd23f')
        a.paste(words('1', '#ffffff'), OX + 5, y + 10)
    if k == 3:
        a.box(OX + 2, y + 3, 9, 1, '#e2483f').box(OX, y + 3, 2, 1, '#e2483f').box(OX - 1, y + 4 + i, 2, 1, '#a92c38'); a.box(OX + 6, y + 10, 3, 2, '#ffffff').box(OX + 5, y + 11, 5, 1, '#ffffff')
    if k == 4:
        a.box(OX + 4, y + 3, 3, 4, '#ffd23f').box(OX + 5, y - 1, 1, 4, '#c98a24').box(OX + 5, y - 1, 3, 1, '#c98a24')
        a.box(OX + 9, y + 11, 6, 3, '#3b4258').box(OX + 10, y + 12, 1, 1, '#e2483f').box(OX + 13, y + 12, 1, 1, '#57c274').box(OX + 9, y + 11, 1, 2, INK['s'])
    if k == 5:
        a.disc(OX + 6, y + 3, 6, '#f4f1e8').disc(OX + 7, y + 3, 4, '#2a62a8').box(OX + 8, y + 1, 2, 1, '#ffffff')
    return a


def robot(i):
    a = Art(13, 17).box(6, 0, 1, 3, '#8b93a8').box(5, 0, 3, 1, '#ff5d5d' if i else '#ffb0a0').box(1, 3, 11, 8, '#8b93a8').box(1, 3, 11, 1, '#c3c9da').box(2, 5, 9, 5, '#171029').box(4 + i, 6, 4, 3, '#5dc8e0').box(5 + i, 7, 1, 1, '#ffffff')
    return a.box(3, 11, 7, 4, '#6b748e').box(0, 11, 2, 3, '#8b93a8').box(11, 11, 2, 3, '#8b93a8').box(3, 15, 2, 2, '#3b4258').box(8, 15, 2, 2, '#3b4258')


def room(f, k, night, W, H, t0):
    """What is behind player k. W by H, the floor is 12 high."""
    a = Art(W, H); g = H - 12; c = NIGHT if night else DAY; u = lambda t: t - t0
    if k == 0:
        a.box(0, 0, W, H, '#5c4a72' if night else '#f0c98e').box(5, 5, W - 10, 32, '#8a5a35').box(7, 7, W - 14, 28, '#22513f'); q = '#cfe8d8'
        a.paste(words('TODO: SLEEP', q), 12, 8).line(34, 10, 56, 10, '#ff8a7a'); a.box(0, g, W, 12, '#4b3b2c' if night else '#a9693f'); f.put(a)
    if k == 1:
        a.box(0, 0, W, H, '#16243c' if night else '#cfe3ee')
        for x in range(0, W, 8): a.box(x, 0, 1, H, '#1d3050' if night else '#bdd6e4')
        for y in range(0, H, 8): a.box(0, y, W, 1, '#1d3050' if night else '#bdd6e4')
        a.box(0, g, W, 12, '#22324c' if night else '#8ea7b8'); f.put(a); f.put(strip(robot(0), robot(1)), (4, g - 14), 1)
    if k == 2:
        a.paste(sky(W, 34, c['sky'])).box(0, 34, W, 8, c['hill']).box(0, 42, W, H - 42, '#4a4658' if night else '#6b6a78')
        for x in range(0, W, 3): a.box(x, 30 - x % 2, 2, 5, ('#d8403f', '#ffd23f', '#5dc8e0', '#f4f1e8', '#8a4fc4')[x * 7 % 5]).box(x, 28 - x % 2, 2, 2, '#d99a6c')
        a.box(0, 35, W, 3, '#f4f1e8'); f.put(a); kerb = Art(W + 12, 3)
        for x in range(0, W + 12, 12): kerb.box(x, 0, 6, 3, '#e2483f').box(x + 6, 0, 6, 3, '#f4f1e8')
        f.css.append('.kerb{animation:kerb .28s linear infinite}@keyframes kerb{to{transform:translateX(-12px)}}'); f.body.append(f'<g transform="translate(0 42)"><g class="kerb">{f.picture(kerb)}</g></g><g transform="translate(0 {H - 3})"><g class="kerb">{f.picture(kerb)}</g></g>')
        f.put(car(False), lambda t: (W + 10 - (u(t) - 1.1) * 130, 22) if 1.1 < u(t) < 2.1 else None, .1)
    if k == 3:
        a.paste(sky(W, H, c['sky'])); f.put(a)
        if night: f.put(stars(W, 50, 24, 4))
        for y, v, o in ((8, 5, 0), (22, 9, 30), (40, 14, 55)): cl = Art(26, 7).box(0, 4, 26, 3, c['cloud'][1]).box(3, 2, 18, 3, c['cloud'][0]).box(8, 0, 9, 3, c['cloud'][0]); f.put(cl, lambda t, y=y, v=v, o=o: (W - ((u(t) * v + o) % (W + 30)), y))
        big = Art(56, 14).disc(12, 8, 6, '#ffffff').disc(26, 6, 7, '#ffffff').disc(42, 8, 6, '#ffffff').box(4, 8, 48, 6, '#ffffff').box(4, 12, 48, 2, '#d9ebf7'); f.put(big, lambda t: (5, H - 13 + 1.5 * math.sin(t * 2.2)))
        f.put(GEM, lambda t: (7, 24 + 2 * math.sin(t * 3))); [f.rect(1, 3, '#ffffff', lambda t, x=x, y=y, o=o: (x, y) if (t + o) % 1.2 < .25 else None) for x, y, o in ((5, 20, 0), (17, 26, .5), (10, 35, .9))]
    if k == 4:
        a.box(0, 0, W, H, '#33264f' if night else '#f6d6c4').box(0, g, W, 12, '#4a3568' if night else '#c98a9a'); a.box(4, 10, 24, 22, '#8a5a35').box(6, 12, 20, 18, '#fff6e0').paste(Art(15, 9).paste(DOGSIT), 8, 18).box(6, 27, 20, 3, '#8fd257').box(20, 14, 4, 4, '#ffd23f')
        a.line(8, 32, 4, g + 4, '#6e4226', 1).line(23, 32, 27, g + 4, '#6e4226', 1); a.box(0, 2, W, 1, '#1c1420'); f.put(a)
        for x in range(4, W, 8): f.rect(2, 2, ('#ff5d7a', '#ffd23f', '#5dc8e0')[x // 8 % 3], lambda t, x=x: (x, 3) if (t * 2 + x / 8) % 2 < 1.3 else None)
        n_ = Art(5, 7).box(3, 0, 1, 6, '#ff8ab5').box(4, 1, 1, 2, '#ff8ab5').box(1, 5, 3, 2, '#ff8ab5')
        for o in (0, 1.0): f.put(n_, lambda t, o=o: (lambda p: (34 - p * 10 + 2 * math.sin(p * 9), 24 - p * 16) if p < .8 else None)(((u(t) + o) / 2) % 1))
    if k == 5:
        a.box(0, 0, W, H, '#0a0e24').paste(stars(W, H, 46, 9)).disc(12, 14, 7, '#e39a4b').box(1, 14, 23, 1, '#fbe6c4').disc(W // 2, H + 40, 52, '#8b93a8').disc(20, H - 5, 3, '#6b748e').disc(50, H - 6, 2, '#6b748e'); f.put(a); f.put(rocket(), (4, g - 34))


def select(night):
    c = LOOK(night); n = len(PLAYERS); T = n * EACH; f = Film(210, 120, T); a = Art(210, 120).box(0, 0, 210, 120, c['back']).box(3, 3, 204, 114, c['line']).box(4, 4, 202, 112, c['panel'])
    a.paste(words('CHOOSE YOUR PLAYER', c['text'], font=BIG), 9, 8); X, Y, W, H = 9, 19, 70, 68; a.box(X - 1, Y - 1, W + 2, H + 2, c['line']); a.box(86, 60, 115, 27, c['slot'])
    for i, l in enumerate(('BRAIN', 'SPEED', 'COFFEE')): a.paste(words(l, c['soft']), 86, 39 + i * 7); a.box(115, 39 + i * 7, 86, 5, c['slot'])
    tiles = [(9 + i * 32.4, 92) for i in range(n)]
    for x, y in tiles: a.box(x, y, 30, 21, c['line']).box(x + 1, y + 1, 28, 19, c['slot'])
    f.put(a); f.body.append(f'<svg x="{X}" y="{Y}" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    for k in range(n):
        t0 = k * EACH; f.scene((t0, t0 + EACH)); room(f, k, night, W, H, t0); both = [me(k, i).double(2) for i in range(2)]
        if k == 5: both = [b.filled('#05060f').around('#3d3f78') for b in both]
        lift = lambda t, k=k: 1.5 * math.sin(t * 2.2) if k == 3 else 0
        if k != 3: f.put(Art(34, 4).disc(16, 1, 15, INKS, 1), (19, H - 8)) if k != 5 else None
        f.put(strip(*both), lambda t, k=k, t0=t0: (16 - (k == 5) + 4 * max(0, 1 - (t - t0) / .15), H - 62 + lift(t) - (k == 5)), .9)
        if k == 1:
            br = Art(28, 26)
            for x, y, dx, dy in ((0, 0, 1, 1), (27, 0, -1, 1), (0, 25, 1, -1), (27, 25, -1, -1)): br.line(x, y, x + 5 * dx, y, '#ffd23f').line(x, y, x, y + 5 * dy, '#ffd23f')
            f.put(br, lambda t, t0=t0: (26, 17) if t - t0 > .9 and (t - t0 > 1.7 or (t - t0) % .3 < .2) else None); l = words('HAPPY', '#ffd23f', INKS); f.put(l, lambda t, t0=t0: (29, 9) if t - t0 > 1.7 else None)
        if k == 5:
            q = words('?', '#ffd23f', INKS, BIG, 3); f.put(q, (33, 15)); lock = Art(13, 14).box(3, 0, 7, 1, '#c3c9da').box(2, 1, 2, 6, '#c3c9da').box(9, 1, 2, 6, '#c3c9da').box(0, 6, 13, 8, '#f2a428').box(0, 6, 13, 1, '#ffe08a').box(6, 9, 1, 3, INKS); f.put(lock.around(INKS), lambda t, t0=t0: (31 + (t * 24 % 2 > 1) * (1.4 < t - t0 < 1.9) * 2, 44))
        puff = strip(*[Art(50, 50).disc(25, 25, r1, '#ffffff').paste(Art(50, 50)) for r1 in (10, 18, 23)]); f.put(puff, lambda t, t0=t0: (10, 10) if t - t0 < .12 else None, frame=lambda t, t0=t0: (t - t0) * 25) if k else None
        f.end()
    f.body.append('</svg>'); at = lambda t: min(n - 1, int(t / EACH)); show = lambda k, p: lambda t: p if at(t) == k else None
    for k, (name, job, stats, l1, l2) in enumerate(PLAYERS):
        big = words(name, c['hot'], font=BIG); small = words(job, c['text']); one, two = words(l1, c['text']), words(l2, c['text']); assert max(one.w, two.w) <= 109 and big.w <= 117, (name, one.w, two.w, big.w)
        f.put(big, show(k, (86, 20))); f.put(small, show(k, (86, 30))); f.put(one, show(k, (89, 64))); f.put(two, show(k, (89, 73)))
        if k == 5: [f.put(words('???', c['soft']), show(k, (151, 39 + i * 7))) for i in range(3)]
    for i, col in enumerate(('#a78bff', '#ff8b5e', '#57c274')):
        def part(t, i=i):
            k = at(t); u = min(1, (t - k * EACH) / .45) if k else 1; u = u * u * (3 - 2 * u); return (PLAYERS[k - 1][2][i] * (1 - u) + PLAYERS[k][2][i] * u) / 10
        f.rect(80, 3, col, lambda t, i=i: (116, 40 + i * 7, max(.001, part(t, i)), 1))
    grid = Art(86, 19)
    for x in range(8, 86, 8): [grid.box(x, 7 * i + 1, 1, 3, c['slot']) for i in range(3)]
    f.put(grid, (115, 39))
    for k, (x, y) in enumerate(tiles):
        m = me(k, 0); h = Art(CW, 17); [h.dot(i, j, m.p[j + 2][i]) for j in range(17) for i in range(CW)]; h = h.filled('#4b3b78' if night else '#b08a64') if k == 5 else h; f.put(h, (int(x) + 3, y + 3))
        if k == 5: f.put(words('?', c['hot'], INKS, BIG), (int(x) + 11, y + 6))
    sel = Art(34, 25)
    for x, y, w, h in ((0, 0, 34, 2), (0, 23, 34, 2), (0, 0, 2, 25), (32, 0, 2, 25)): sel.box(x, y, w, h, c['hot'])
    f.put(sel, lambda t: (int(tiles[at(t)][0]) - 2, 90) if t % .6 < .48 else None)
    f.save(f'player-{"dark" if night else "light"}.svg', 'Choose your player. The pixel me as a student, a bot teacher, a lap breaker, a cloud ranger, off duty, and as an astronaut who is still locked.')


if __name__ == '__main__':
    for night in (True, False): select(night)
