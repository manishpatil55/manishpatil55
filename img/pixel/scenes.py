"""Everything below the banner: six doors, a desk, four dividers, a sun, a moon, a campfire and a secret. Run this file to draw it all again."""
import sys
from kit import *
INKS = '#1c1420'
SMALL = strip(*[Art(13, 9).paste(BUGWALK, -13 * i) for i in range(2)]); RIGHT = strip(*[Art(13, 9).paste(BUGWALK, -13 * i).flipped() for i in range(2)])
ease = lambda k: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, k)))


def say(f, text, t0, t1, x, y, c=INKS, left=0):
    b = bubble(text, c); b = b.copy(); f.put(b, lambda t: (x - left, y - b.h + (t < t0 + .08)) if t0 <= t < t1 else None)


def pop(f, text, t0, x, y, c='#ffffff', stay=.9, up=9, font=TINY):
    a = words(text, c, INKS, font); f.put(a, lambda t: (x - a.w / 2, y - up * min(1, (t - t0) / stay * 1.5)) if t0 <= t < t0 + stay else None)


# ---- Six doors. Side by side they make one house.
def wall(night, i):
    a = Art(70, 64); b, m, hi = ('#3a2b5c', '#2c2048', '#463470') if night else ('#d98f6c', '#c0735a', '#e8a582'); r = random.Random(40 + i)
    a.box(0, 0, 70, 56, b)
    for y in range(0, 56, 5):
        a.box(0, y, 70, 1, m)
        for x in range((y // 5 % 2) * 5, 70, 10): a.box(x, y, 1, 5, m)
        for x in range((y // 5 % 2) * 5, 70, 10):
            if r.random() < .16: a.box(x + 1, y + 1, 9, 4, hi)
    a.box(0, 55, 70, 2, '#efe3cf' if not night else '#6d6392'); a.box(0, 57, 70, 7, '#8a7f9c' if not night else '#241b3c'); a.box(0, 57, 70, 1, '#a59ab8' if not night else '#33284f')
    for x in range(0, 70, 14): a.box(x, 58, 1, 6, '#766b8a' if not night else '#1b1430')
    return a


DOORS = [('SPINDLE', '#1ed760', '#2f8f5b', '#257048'), ('FER', '#ffd23f', '#e0a030', '#b87c20'), ('BEAT THE LAP', '#ff7a6b', '#d8403f', '#a12a3c'),
         ('RK8 ARCADE', '#b79cff', '#7d4fc9', '#5b3699'), ('CHAAK POTTERY', '#ffb27a', '#c9673a', '#9c4b28'), ('DO NOT OPEN', '#ff5d5d', '#4a4358', '#332d40')]
SAYS = ['Spindle: a live widget for the music you play', 'FER: it reads your facial expression in the browser', 'Beat the lap: a driver teaches itself to race', 'RK8: my arcade of small games', 'Chaak: make Indian pottery on a turning wheel', 'A locked door. The sign says: do not open']


def door(i, night):
    f = Film(70, 64, 13); name, neon, body, dark = DOORS[i]; o = .8 + (i % 3) * 1.1 + (i // 3) * 1.6; x0, y0, w, h = 21, 17, 28, 38; stay = 6.4
    f.put(wall(night, i)); sign = words(name, neon); sw = max(sign.w + 8, 36); b = Art(sw, 11).box(0, 0, sw, 11, neon).box(1, 1, sw - 2, 9, '#140d22').paste(sign, (sw - sign.w) // 2, 3); f.put(b, ((70 - sw) // 2, 2))
    room = Art(w, h).box(0, 0, w, h, '#1a1230' if i < 5 else '#08060d')
    if i < 5:
        for y in range(h): room.box(0, y, w, 1, ('#2a1c48', '#33225a')[(y // 4) % 2]) if y < h - 8 else room.box(0, y, w, 1, '#47307a')
    f.put(Art(w + 4, h + 2).box(0, 0, w + 4, h + 2, '#efe3cf' if not night else '#8a7fb0').paste(room, 2, 2), (x0 - 2, y0 - 2))
    open_ = lambda t: ease((t - o) / .35) - ease((t - o - stay) / .35); a, z = o + .35, o + stay
    inside = lambda fn: lambda t: fn(t - a) if a - .3 <= t < z + .3 else None
    if i == 0:
        rec = []
        for k in range(4):
            d = Art(24, 24).disc(11, 11, 11, '#0d0916').disc(11, 11, 9, '#2b2440').disc(11, 11, 7, '#171126').disc(11, 11, 4, '#1ed760'); d.box(11, 11, 1, 1, '#ffffff')
            q = k * math.pi / 2 + .5; [d.dot(11 + math.cos(q) * r, 11 + math.sin(q) * r, '#8d82b8') for r in (6, 7, 8, 9)]; [d.dot(11 + math.cos(q + math.pi) * r, 11 + math.sin(q + math.pi) * r, '#8d82b8') for r in (6, 7, 8, 9)]; rec.append(d)
        f.put(strip(*rec), (x0 + 2, y0 + 5), .9); f.put(Art(w, 10).box(1, 2, 26, 7, '#8a5a35').box(1, 2, 26, 1, '#b57a48').disc(23, 5, 1, '#ffd23f'), (x0, y0 + 27)); arm = Art(10, 14); arm.line(8, 0, 8, 7, '#d5dbea'); arm.line(8, 7, 3, 12, '#d5dbea'); f.put(arm, (x0 + 17, y0 + 4))
        note = Art(7, 9).sprite(['..yyyyy', '..y...y', '..y...y', '..y...y', 'yyy.yyy', 'yyy.yyy'])
        for k in range(6): c = ('#1ed760', '#ffd23f', '#5dc8e0')[k % 3]; f.put(note.filled(c).around(INKS), inside(lambda t, k=k: (lambda p: (34 - 4 + (k % 2 * 2 - 1) * (4 + p * 21) + 2 * math.sin(p * 9), 30 - p * 20 + 4 * (k % 3)) if 0 <= p < 1 and 0 < t < 5.6 else None)((t - k * .45) % 2.7 / 1.5)))
    if i == 1:
        faces = []
        for e, m in (('..', ['.......', '#.....#', '.#####.']), ('OO', ['..###..', '..#.#..', '..###..']), ('..', ['.#####.', '#.....#', '.......']), ('^^', ['#######', '#rrrrr#', '.#####.']), ('-.', ['.......', '...####', '###....'])):
            d = Art(26, 26).disc(12, 12, 11, '#f2a428').disc(12, 11, 10, '#ffd23f')
            for x, c in zip((7, 15), e): d.box(x, 9, 3, 1, INKS) if c == '-' else d.box(x, 7, 3, 4, INKS) if c == 'O' else [d.dot(x + k, 8 + (k != 1), INKS) for k in range(3)] if c == '^' else d.box(x, 8, 2, 3, INKS)
            [d.dot(9 + x, 14 + y, INKS if ch == '#' else '#d8403f') for y, row in enumerate(m) for x, ch in enumerate(row) if ch != '.']; faces.append(d)
        f.put(strip(*faces), (x0 + 1, y0 + 6), frame=lambda t: t % 5.5 / 1.1)
        br = Art(28, 28)
        for x, y in ((0, 0), (22, 0), (0, 27), (22, 27)): br.box(x, y, 6, 1, '#5dff9a')
        for x, y in ((0, 0), (27, 0), (0, 22), (27, 22)): br.box(x, y, 1, 6, '#5dff9a')
        f.put(br, lambda t: (x0, y0 + 4) if t % .8 < .6 else None)
        for k, s in enumerate(('HAPPY', 'WOW', 'SAD', 'LOL', 'HMM')):
            q = words(s, '#5dff9a', INKS); f.put(q, (lambda k, q: lambda t: (35 - q.w // 2, y0 + 31) if int(t % 5.5 / 1.1) == k else None)(k, q))
    if i == 2:
        race = Art(30, 13); race.box(4, 5, 20, 4, '#e2483f').box(20, 6, 9, 2, '#e2483f').box(4, 5, 16, 1, '#ff8b7e').box(0, 2, 5, 2, '#a12a3c').box(2, 4, 2, 2, '#a12a3c').box(26, 8, 4, 1, '#f4f1e8').disc(14, 4, 2, '#ffd23f').box(15, 4, 2, 1, INKS)
        for x in (7, 23): race.disc(x, 9, 3, INKS).disc(x, 9, 1, '#8b93a8')
        flagged = Art(w, 12); [flagged.box(x * 4, y * 4, 4, 4, '#ffffff' if (x + y) % 2 else INKS) for x in range(7) for y in range(3)]; f.put(flagged, (x0, y0)); f.put(Art(w, 8).box(0, 0, w, 8, '#3a3454').box(0, 3, 8, 1, '#ffe36b').box(16, 3, 8, 1, '#ffe36b'), (x0, y0 + h - 8))
    if i == 3:
        box_ = []
        for k in range(4):
            d = Art(24, 34).box(1, 0, 22, 33, '#4a2f9c').box(1, 0, 2, 33, '#6b4ad0').box(3, 1, 18, 5, '#ffd23f').paste(words('RK8', INKS), 7, 1).box(3, 8, 18, 14, '#050310').box(2, 23, 20, 4, '#2c1a66').disc(7, 24, 1, '#ff5d7a').box(7, 21, 1, 3, '#cfc6ee').box(14, 24, 2, 1, '#5dff9a').box(18, 24, 2, 1, '#ff5d7a').box(9, 29, 6, 2, '#1c1040')
            for y in (0, 1):
                for x in range(3 - (k > 1 and y == 1)): X = 4 + x * 5 + (k % 2); d.box(X, 9 + y * 4, 3, 2, ('#5dff9a', '#ff5d7a')[y]); d.dot(X + 1, 9 + y * 4, '#050310') if k % 2 else d.dot(X, 11 + y * 4 - 0, ('#5dff9a', '#ff5d7a')[y])
            d.box(10 + (k % 3) * 2, 20, 4, 1, '#5dc8e0'); d.box(11 + (k % 3) * 2, 18 - k, 1, 2, '#ffffff'); box_.append(d)
        f.put(strip(*box_), (x0 + 2, y0 + 3), 1.2)
    if i == 4:
        pots = []
        for k, prof in enumerate(([0] * 9 + [6, 7, 7], [0] * 6 + [5, 6, 7, 7, 7, 6], [0, 0, 4, 4, 5, 7, 8, 8, 8, 7, 6, 5], [5, 4, 3, 3, 5, 7, 8, 9, 8, 7, 6, 5], [5, 4, 3, 3, 5, 7, 8, 9, 8, 7, 6, 5], [5, 4, 3, 3, 5, 7, 8, 9, 8, 7, 6, 5])):
            for turn in (0, 1):
                d = Art(28, 30)
                for y, r in enumerate(prof):
                    if r: d.box(13 - r, 4 + y, 2 * r + 1, 1, '#d9793f'); d.box(13 - r, 4 + y, 2, 1, '#f0a066'); d.box(13 + r - 1, 4 + y, 2, 1, '#a9552a'); d.dot(13 - r + 3 + turn * 4 + (y % 2), 4 + y, '#e89556')
                if k > 3: [d.box(4 + x * 3, 11 + (x + turn) % 2, 2, 1, '#fff3cf') for x in range(7)]; d.box(6, 14, 15, 1, '#fff3cf')
                d.box(2, 16, 23, 2, '#b8ad94').box(2 + turn * 8, 16, 7, 1, '#e5dcc6').box(11, 18, 5, 9, '#6e6455').box(5, 26, 17, 3, '#4f473c'); pots.append(d)
        f.put(strip(*pots), (x0, y0 + 8), 4.8)
    if i == 5:
        eye = Art(18, 6).disc(3, 2, 2, '#ffe36b').disc(14, 2, 2, '#ffe36b').box(3, 2, 1, 2, INKS).box(14, 2, 1, 2, INKS); d = Art(w, h).box(0, 0, w, h, body).box(0, 0, 1, h, '#6a627c').box(w - 1, 0, 1, h, dark)
        for y in (9, 28): d.box(0, y, w, 2, '#8b93a8'); [d.dot(x, y, '#d5dbea') for x in range(2, w, 6)]
        d.box(4, 13, 20, 9, '#07050c'); shake = lambda t: (1 if int(t * 24) % 2 else -1) if t % 4.3 < .5 or 3.2 < t % 6.5 < 3.55 else 0
        g = lambda t: (x0 + shake(t), y0); f.put(d, g); f.put(eye, lambda t: (x0 + 5 + shake(t) + 2 * math.sin(t * .97), y0 + 15) if t % 3.25 > .16 else None)
        ch = Art(w + 6, h)
        for k in range(0, 46, 4): [ch.box(3 + round(k * 28 / 44) if s else w + 1 - round(k * 28 / 44), round(k * .8), 3, 2, '#aab3c8' if k % 8 else '#7c86a0') for s in (0, 1)]
        ch.box(12, 20, 10, 9, '#f2a428').box(12, 20, 10, 1, '#ffd23f').box(14, 16, 6, 1, '#d5dbea').box(14, 16, 1, 4, '#d5dbea').box(19, 16, 1, 4, '#d5dbea').box(16, 23, 2, 3, INKS); f.put(ch, lambda t: (x0 - 3 + shake(t), y0 + abs(shake(t))))
        pop(f, 'KNOCK', .1, 16, 30, '#ffffff', .7); pop(f, 'KNOCK', 4.4, 55, 28, '#ffffff', .7); pop(f, 'KNOCK', 8.7, 15, 34, '#ffffff', .7); pop(f, 'PSST', 10.0, 56, 36, '#ffe36b', 1.3)
        f.put(SMALL, lambda t: (74 - t * 9, 50) if t < 10 else None, .22)
    else:
        leaf = Art(w, h).box(0, 0, w, h, body).box(0, 0, 1, h, neon).box(w - 1, 0, 1, h, dark).box(0, h - 1, w, 1, dark)
        for y, hh in ((3, 13), (20, 14)): leaf.box(4, y, 20, hh, dark).box(5, y + 1, 19, hh - 1, body)
        leaf.disc(23, 18, 1, '#ffe36b')
        if i == 2:
            f.put(leaf.copy(), lambda t: (x0, y0, 1, max(.09, 1 - open_(t))))
            f.put(race, lambda t: (lambda q: (x0 - 2 + q * q * 90, y0 + 26 - (1 if t * 12 % 2 < 1 else 0)) if 0 <= q < 1 else (-40 + (q - 2) * 62, y0 + 28) if 2 <= q < 3 else (22, y0 + 26) if 3 <= q < 5.4 else (22 + (q - 5.4) ** 2 * 120, y0 + 26) if 5.4 <= q < 6.3 else None)(t - a - .1)); pop(f, 'VROOM', a + .15, 24, 40, '#ffe36b', .8); pop(f, 'NEW BEST!', a + 3.2, 35, 36, '#5dff9a', 1.5); [f.rect(4, 4, '#cfc6ee', lambda t, k=k: (x0 - 2 - k * 6 - (t - a) * 8, y0 + 32 - (t - a) * 9 * (k % 2 + .4)) if a + .1 + k * .08 < t < a + .7 + k * .08 else None, 'opacity=".7"') for k in range(3)]
        else: f.put(leaf, lambda t: (x0, y0, max(.13, 1 - open_(t)), 1))
    lamp = Art(9, 13).box(4, 0, 1, 3, '#4a4358').box(2, 3, 5, 1, '#4a4358').box(2, 4, 5, 6, '#ffe36b' if night else '#fff6c2').box(3, 5, 3, 4, '#ffffff').box(2, 10, 5, 1, '#4a4358'); f.put(lamp, (5, 20))
    f.save(f'door{i + 1}-{"dark" if night else "light"}.svg', SAYS[i], corners=False)


# ---- The desk: the cat and the mug
def desk(night):
    f = Film(90, 84, 16); wallc, wall2 = ('#2b2450', '#332b5e') if night else ('#f3d9b1', '#efcfa0'); a = Art(90, 84).box(0, 0, 90, 84, wallc)
    for x in range(0, 90, 12): a.box(x, 0, 6, 84, wall2)
    a.box(0, 74, 90, 10, '#5a3a2c' if night else '#a9693f').box(0, 74, 90, 1, '#7a5138' if night else '#c98a58'); f.put(a)
    win = Art(34, 28).box(0, 0, 34, 28, '#6e4a36').paste(sky(30, 24, (NIGHT if night else DAY)['sky']), 2, 2)
    if night: win.paste(stars(30, 14, 12, 3), 2, 2)
    win.paste(mountains(30, 14, [(7, 3, 1.1), (21, 1, 1.0)], *(NIGHT if night else DAY)['mid'], 3), 2, 12); f.put(win, (4, 6)); f.put(Art(2, 24).box(0, 0, 1, 24, '#6e4a36'), (20, 8))
    poster = Art(45, 17).box(0, 0, 45, 17, '#f4f1e8').paste(words('ACCIDENTS', '#d8403f'), 4, 2); f.put(poster.around(INKS), (41, 5))
    f.put(words('FREE: 1 DAY', '#2f7350'), lambda t: (44, 15) if t < 10.3 else None); f.put(words('FREE: 0', '#d8403f'), lambda t: (51, 15) if t >= 10.3 and t * 4 % 2 > .4 else None)
    chair = Art(18, 34).box(0, 0, 4, 20, '#3b4258').box(0, 18, 16, 3, '#3b4258').box(7, 21, 2, 9, '#2b3146').box(1, 30, 14, 2, '#2b3146'); f.put(chair, (6, 44))
    me = []
    for k in range(4):
        h = Art(26, 34).sprite([r for r in HEAD] + [r.replace('b', '.').replace('B', '.').replace('s', '.') for r in BODY], 0, k == 3).box(4, 16, 11, 3, INK['n']).box(13, 18, 3, 9, INK['n']).box(13, 27, 5, 2, INK['w'])
        h.box(4, 4, 3, 4, '#e2483f').box(5, 0, 1, 4, '#a12a3c')
        h.box(9, 11, 6, 2, INK['g']).box(15, 11 - (k % 2), 2, 2, INK['s']).box(12, 13, 3, 1, INK['G']); me.append(h)
    f.put(strip(*me), lambda t: (12, 41) if t < 10.3 or t > 13.6 else None, .4)
    shock = Art(26, 34).sprite([r for r in HEAD] + [r.replace('b', '.').replace('B', '.').replace('s', '.') for r in BODY], 0, 0).box(4, 16, 11, 3, INK['n']).box(13, 18, 3, 9, INK['n']).box(13, 27, 5, 2, INK['w']).box(4, 4, 3, 4, '#e2483f').box(5, 0, 1, 4, '#a12a3c'); shock.box(10, 9, 2, 1, INK['g']).box(12, 5, 1, 5, INK['g']).box(12, 3, 2, 2, INK['s']).box(2, 9, 2, 1, INK['g']).box(1, 5, 1, 5, INK['g']).box(0, 3, 2, 2, INK['s']).box(9, 7, 2, 1, INK['r'])
    f.put(shock, lambda t: (12 + (t * 24 % 4 < 2), 40) if 10.3 <= t <= 13.6 else None)
    top = Art(56, 24).box(0, 0, 56, 3, '#8a5a35' if night else '#b57a48').box(0, 0, 56, 1, '#b57a48' if night else '#d9a06a').box(4, 3, 3, 21, '#5f3d28').box(49, 3, 3, 21, '#5f3d28'); f.put(top, (24, 54))
    mon = Art(26, 22).box(0, 0, 26, 17, '#3b4258').box(1, 1, 24, 15, '#0d1020').box(11, 17, 4, 3, '#2b3146').box(7, 20, 12, 1, '#2b3146'); f.put(mon, (32, 33)); r = random.Random(2); rows = []
    code = Art(22, 52)
    for y in range(26):
        x = r.choice((0, 2, 2, 4))
        while x < 19: n = r.randrange(2, 7); code.box(x, y * 2, min(n, 21 - x), 1, r.choice(('#5dff9a', '#5dc8e0', '#ffd23f', '#c9c3e6', '#ff8b7e'))); x += n + 1 + r.randrange(6)
    f.body.append('<svg x="34" y="35" width="22" height="13" viewBox="0 0 22 13">'); f.put(code, lambda t: (0, -2 * (int(t * 2.5) % 19)) if t < 10.3 or t > 13.6 else None); red = Art(22, 13).box(0, 0, 22, 13, '#c22f3d').paste(words('ERROR', '#ffffff'), 1, 4); f.put(red, lambda t: (0, 0) if 10.3 <= t <= 13.6 and t % .5 < .35 else None); f.body.append('</svg>')
    f.put(Art(10, 2).box(0, 0, 10, 2, '#d5dbea'), (26, 52))
    fur = '#15111f' if not night else '#0c0a14'; eye = '#b8f26b'

    def cat(look, paw, blink=False):
        c = Art(24, 24); c.disc(12, 17, 6, fur, 6).disc(11, 9, 5, fur, 4); c.box(6, 3, 2, 3, fur).box(14, 3, 2, 3, fur); c.box(7, 22, 11, 1, fur)
        for x in (8, 13): c.box(x, 8, 2, 1 if blink else 2, eye if not blink else '#5a5470'); c.dot(x + look, 8, INKS) if not blink else None
        c.box(11, 11, 1, 1, '#ff9a8a')
        if paw: c.box(18, 18, 2 + paw, 2, fur).box(19 + paw, 18, 1, 2, '#f4f1e8')
        return c
    cx, cy = 51, 31
    when = [(cat(0, 0), [(0, 3), (12.4, 16)]), (cat(0, 0, True), [(1.4, 1.55), (14.2, 14.9)]), (cat(1, 0), [(3, 4.2), (5.4, 6.2), (7.3, 8.2), (9.5, 10.2)]), (cat(1, 2), [(4.2, 5.4), (6.2, 7.3)]), (cat(1, 4), [(8.2, 9.5)]), (cat(0, 0), [(10.2, 12.4)])]
    for art, spans in when: f.put(art, lambda t, s=spans: (cx, cy) if any(p <= t < q for p, q in s) else None)
    tail = [Art(8, 10).line(0, 8, 4, 8, fur, 2).line(4, 8, 5 + k, 3, fur, 2).line(5 + k, 3, 4 + 2 * k, 0, fur, 2) for k in (0, 1)]
    cup = Art(8, 7).sprite(['wwwww...', 'whhhwww.', 'wwwww.w.', 'wgwgwww.', 'wwwww...', '.WWW....'])
    mx = lambda t: 71.5 + 1.5 * ease((t - 4.4) / .4) + 2 * ease((t - 6.4) / .4) + 2.6 * ease((t - 8.4) / .4)
    f.put(cup, lambda t: (mx(t), 48) if t < 9.4 else (mx(t) + (t - 9.4) * 5, 48 + 72 * (t - 9.4) ** 2 * 1.0) if t < 9.95 else None)
    shards = Art(14, 7).sprite(['.w.......w....', '...w..w.......', 'w....w....w...', '.hhhhhhhhhhh..', 'hhhhwhhhwhhhhh']); f.put(shards, lambda t: (74, 72) if 9.95 <= t < 14.9 else None); pop(f, 'CRASH', 9.95, 72, 69, '#ff8a7a', .8)
    say(f, 'NOOO!', 10.4, 12.2, 22, 40); say(f, 'MEOW.', 12.5, 14.2, 57, 36, left=14)
    f.put(SMALL, lambda t: (92 - t * 7.5, 74) if t < 14 else None, .25)
    f.save(f'desk-{"dark" if night else "light"}.svg', 'The pixel me codes at a desk. Next to it, a cat slowly pushes the coffee mug off the table.')


# ---- Four dividers, one chase
def divider(n, night):
    f = Film(210, 26, 11); c = NIGHT if night else DAY; g = meadow(210, c, 20 + n, 2); a = Art(210, 8).paste(g, 0, 0); f.put(a, (0, 18)); y = 23
    bob = lambda t, k, hh: abs(math.sin(t * k)) * hh
    if n == 1:
        f.put(RIGHT, lambda t: (-14 + t * 30, y - 9), .14); f.put(DOGRUN, lambda t: (-58 + t * 31, y - 9 - leap(t % 2.2, 1.1, .3, 5)), .25); pop(f, 'WOOF!', 3.4, 62, 12); pop(f, 'EEK!', 5.2, 152, 12, '#ff9a8a')
    if n == 2:
        f.put(strip(*[Art(13, 9).paste(BUGWALK, -13 * i).double(2) for i in range(2)]), lambda t: (225 - t * 31 + 34, y - 18), .2); f.put(strip(*[Art(15, 9).paste(DOGRUN, -15 * i).flipped() for i in range(4)]), lambda t: (222 - t * 33, y - 9), .18); pop(f, 'HE GREW!', 2.6, 128, 12, '#ffe36b', 1.2)
    if n == 3:
        f.put(DOGRUN, lambda t: (-10 + t * 30, y - 9 - leap(t % 1.9, .95, .28, 5)), .22); m = Art(8, 7).sprite(['wwwww...', 'whhhwww.', 'wwwww.w.', 'wgwgwww.', 'wwwww...', '.WWW....']); f.put(m, lambda t: (4 + t * 30, y - 10 - leap(t % 1.9, .95, .28, 5))); f.put(RUN, lambda t: (-52 + t * 30, y - 21), .3); pop(f, 'MY COFFEE!', 2.6, 66, 12, '#ffe36b', 1.4)
    if n == 4:
        f.put(DOGRUN, lambda t: (4 + t * 28, y - 9), .2); f.put(CHEER, lambda t: (-22 + t * 28, y - 23), .2)
        for k in range(7): f.put(RIGHT, lambda t, k=k: (-52 - k * 15 + t * 28 + 3 * math.sin(t * 5 + k), y - 9 - (k % 3 == 1) * bob(t, 7, 5)), .14 + k * .012)
    f.save(f'run{n}-{"dark" if night else "light"}.svg', '', corners=False)


# ---- The sun and the moon
def orb(night):
    f = Film(56, 56, 12)
    if night:
        r = random.Random(3)
        for k in range(9): x, y = r.randrange(54), r.randrange(50); f.put(Art(3, 3).box(1, 0, 1, 3, '#8e96d6').box(0, 1, 3, 1, '#8e96d6').box(1, 1, 1, 1, '#ffffff'), lambda t, k=k, x=x, y=y: (x, y) if (t + k * .7) % 3 > .5 else None)
        m = Art(40, 40).disc(18, 18, 17, '#fff3cf').disc(20, 20, 15, '#f2e0b2')
        for x, y, q in ((9, 24, 3), (27, 29, 4), (30, 15, 2), (20, 32, 2)): m.disc(x, y, q, '#dcc690')
        m.box(8, 16, 5, 1, INKS).box(20, 16, 5, 1, INKS).dot(7, 15, INKS); m.dot(19, 15, INKS); m.box(15, 22, 3, 2, INKS); m.disc(7, 20, 1, '#ffb8a0').disc(26, 20, 1, '#ffb8a0')
        cap = Art(40, 20)
        for y in range(12): cap.box(8 + y // 2, 12 - y, 24 - y, 1, ('#5b6fd0', '#3f4fa8')[y // 3 % 2])
        cap.box(6, 12, 27, 3, '#f4f1e8').line(24, 2, 33, 7, '#5b6fd0', 2).disc(35, 9, 2, '#f4f1e8')
        br = lambda t: 1.2 * math.sin(t * math.tau / 4); f.put(m, lambda t: (8, 13 + br(t))); f.put(cap, lambda t: (8, 2 + br(t) * 1.4))
        for k in range(3): z = words('Z', '#c6d0ff', font=BIG if k else TINY); f.put(z, lambda t, k=k: (lambda p: (40 + p * 9 + 2 * math.sin(p * 8), 26 - p * 24) if p < .8 else None)((t / 4 + k / 3) % 1))
    else:
        rays = []
        for k in range(2):
            a = Art(56, 56)
            for i in range(16):
                q = (i + k * .5) * math.tau / 16; n = 25 if i % 2 else 22; a.line(27 + math.cos(q) * 19, 27 + math.sin(q) * 19, 27 + math.cos(q) * n, 27 + math.sin(q) * n, '#ffb02e', 2)
            rays.append(a)
        f.put(strip(*rays), (0, 0), 1); s = Art(40, 40).disc(19, 19, 16, '#ffb02e').disc(19, 18, 15, '#ffd23f').disc(15, 13, 8, '#ffe36b'); s.disc(9, 23, 2, '#ff9a5d').disc(28, 23, 2, '#ff9a5d'); [s.dot(13 + i, 24 + (i in (2, 3, 4, 5, 6, 7)) + (i in (4, 5)), INKS) for i in range(10)]; [s.box(x, 15, 2, 3, INKS) for x in (12, 23)]; f.put(s, (8, 8))
        g = Art(28, 8).box(0, 0, 28, 1, INKS).box(2, 1, 11, 4, INKS).box(3, 5, 8, 1, INKS).box(15, 1, 11, 4, INKS).box(16, 5, 8, 1, INKS); [g.line(x, 4, x + 3, 1, '#7fb6ff') for x in (4, 17)]; f.put(g, lambda t: (13, -12 + 34 * ease((t - 1.5) / .5) - 36 * ease((t - 10.6) / .5)) if t > 1.4 else None); dw = words('DEAL WITH IT', '#b8702f'); f.put(dw, lambda t: (3, 51) if 2.3 < t < 4.8 else None)
    f.save(f'orb-{"dark" if night else "light"}.svg', 'The moon sleeps in a night cap' if night else 'The sun puts on sunglasses', corners=False)


# ---- The campfire: a scary story
def camp(night):
    f = Film(210, 84, 21); c = NIGHT if night else dict(DAY, sky=['#4a4a9c', '#7a5cb0', '#b56aa8', '#e88a8a', '#ffb27a', '#ffd89a'], far=('#8a6aa8', '#74589a', '#ffe0d0', '#d8a8b8'), mid=('#6a5490', '#584880', '#f0c0c0', '#b890a8'), pine=('#3a4a5c', '#4c6070', '#3a2c34'), pine2=('#566480', '#6a7890', '#4a3c48'), hill='#6f7f74', hill2='#5f7068', grass='#8fb257', grass2='#6f9945')
    f.put(sky(210, 84, c['sky']))
    if night: f.put(stars(210, 50, 70, 13))
    f.put(mountains(210, 46, [(20, 10, 1.1), (70, 3, 1.0), (120, 14, 1.2), (165, 5, 1.0), (200, 12, 1.1)], *c['far'], 7), (0, 24)); t_ = Art(210, 44, True)
    for x in (4, 18, 30, 44, 158, 170, 184, 198, 206, 62, 140): pine(t_, x, 43, 30 if x % 4 else 24, *(c['pine'] if x % 3 else c['pine2']))
    f.put(t_, (0, 28)); G = 72; f.put(meadow(210, c, 5, 12), (0, G - 5))
    shoot = Art(9, 5).line(0, 4, 6, 1, '#8e96d6').box(6, 0, 2, 2, '#ffffff')
    if night: f.put(shoot.flipped(), lambda t: (190 - (t - 3) * 120, 4 + (t - 3) * 40) if 3 < t < 3.9 else None)
    tent = Art(50, 30)
    for y in range(28): tent.box(24 - y * 5 // 6, 2 + y, y * 5 // 6 + 1, 1, '#f2a428' if y % 7 < 5 else '#e08a20'); tent.box(25, 2 + y, y * 5 // 6, 1, '#b8702f'); y > 8 and tent.box(24 - (y - 8) // 3, 2 + y, (y - 8) * 2 // 3 + 1, 1, '#4a2d2b')
    tent.line(24, 0, 24, 3, '#6e4226'); f.put(tent, (16, G - 30)); glow = lambda s: f'<ellipse cx="0" cy="0" rx="{s}" ry="{s*.42}" fill="#ffb02e" opacity=".{"13" if night else "09"}"/>'
    f.wrap(glow(52) + glow(34) + glow(20), lambda t: (110, G, 1 + .05 * math.sin(t * 11), 1))
    fire = strip(*[Art(13, 16).paste(a, 2, 2) for a in [Art(9, 14).paste(FIRE, -9 * i).flipped(True) for i in range(2)]]); f.put(fire, (104, G - 17), .28); f.put(Art(17, 5).line(0, 1, 15, 3, '#6e4226', 2).line(0, 3, 15, 1, '#9a6238', 2), (102, G - 4))
    for k in range(6): f.rect(1, 1, '#ffd23f', lambda t, k=k: (lambda p: (110 + 6 * math.sin(p * 7 + k * 2), G - 14 - p * 34) if p < .85 else None)((t / 2.3 + k / 6) % 1))
    sit = lambda talk, scare: Art(20, 22).sprite([r.replace('e', 'S') if scare else r for r in HEAD] + [r.replace('b', '.').replace('B', '.') for r in BODY], 0, 2 + talk).box(4, 17, 10, 3, INK['n']).box(13, 17, 3, 3, INK['N']).box(13, 19, 5, 2, INK['w'])
    wood = Art(22, 6).box(0, 0, 22, 6, c['log'][0]).box(0, 5, 22, 1, c['log'][1]).box(3, 2, 8, 1, c['log'][1]); f.put(wood, (72, G - 5)); f.put(strip(sit(0, 0), sit(1, 0)), lambda t: (74, G - 23), .5)
    hop = lambda t, k: leap(t, 11.3, .3, 12) + leap(t, 11.95, .25, 8) if k else 0
    f.put(wood, (128, G - 5)); f.put(strip(*[Art(15, 9).paste(DOGSIT, -15 * i).flipped() for i in range(2)]), lambda t: (130, G - 13 - hop(t, 1)), .6)
    f.put(SMALL, lambda t: (150 + 1.2 * (t * 24 % 2 > 1) * (11 < t < 13), G - 9 - hop(t, 1) * .8), .9); f.put(SMALL, lambda t: (167 + (t * 24 % 2 > 1) * (11 < t < 13), G - 9 - hop(t, 1) * 1.1), .7)
    for s, a, b, x, y in (('SO IT WAS FRIDAY NIGHT...', 1, 3.8, 82, 48), ('AND HE PUSHED TO MAIN...', 4.2, 7.0, 82, 48), ('WITHOUT. ANY. TESTS.', 7.5, 10.9, 82, 48)): say(f, s, a, b, x, y)
    say(f, 'AAAAAH!', 11.1, 13.2, 146, 50, '#d8403f'); say(f, 'IT WAS ME', 14.0, 16.2, 82, 48); say(f, '...', 16.4, 18.0, 154, 58)
    end = words('THANKS FOR PLAYING', '#ffffff', INKS, BIG); f.put(end, lambda t: ((210 - end.w) // 2, 8) if t < .9 or t > 18.3 else None); ins = words('SCROLL UP TO CONTINUE', '#ffe36b', INKS); f.put(ins, lambda t: ((210 - ins.w) // 2, 21) if (t < .9 or t > 18.3) and t % .9 < .6 else None)
    f.save(f'camp-{"dark" if night else "light"}.svg', 'The pixel me tells a scary story at the campfire: it was Friday night, and he pushed to main without any tests. The dog and two bugs scream.')


# ---- Behind the sixth door
def secret():
    f = Film(210, 110, 18); q = random.Random(12); G = 92; f.put(Art(210, 110).box(0, 0, 210, 110, '#1b1430')); b = Art(210, G, True)
    for y in range(0, G, 6): b.box(0, y, 210, 1, '#140e26'); [b.box(x + (y // 6 % 2) * 7, y, 1, 6, '#140e26') for x in range(0, 210, 14)]
    f.put(b); f.put(Art(210, 18).box(0, 0, 210, 18, '#2c2148').box(0, 0, 210, 1, '#453568'), (0, G)); f.scene((0, 18), shake=lambda t: ((round(t * 24) % 2 - .5) * 2, 0) if 1.5 < t < 2.3 or 3.1 < t < 4.4 else (0, 0))
    frame = Art(40, 54).box(0, 0, 40, 54, '#6d6392').box(3, 3, 34, 51, '#050308'); f.put(frame, (85, G - 54)); leaf = Art(34, 51).box(0, 0, 34, 51, '#4a4358').box(0, 10, 34, 2, '#8b93a8').box(0, 38, 34, 2, '#8b93a8').disc(28, 26, 1, '#ffd23f')
    f.put(leaf, lambda t: (88, G - 51) if t < 3.2 else (88 + (t - 3.2) * 90, G - 51 - (t - 3.2) * 120 + (t - 3.2) ** 2 * 190) if t < 5 else None)
    for i, t0 in enumerate((.6, 1.5, 2.4)): pop(f, ('CLICK', 'CREAK', 'UH OH')[i], t0, 105, 32, '#ffffff', .7)
    for k in range(34):
        side = 1 if k % 2 else -1; t0 = 3.25 + k * .12; v = q.uniform(34, 62); hh = q.uniform(8, 34); n = q.choice((1, 1, 1, 2)); art = strip(*[Art(13, 9).paste(RIGHT if side > 0 else SMALL, -13 * i).double(n) if n > 1 else Art(13, 9).paste(RIGHT if side > 0 else SMALL, -13 * i) for i in range(2)]); yy = G + q.randrange(0, 12) - 9 * n
        f.put(art, lambda t, t0=t0, v=v, hh=hh, yy=yy, side=side, n=n: (99 + side * (t - t0) * v, yy - 14 + min(14, (t - t0) * 40) - leap((t - t0) % .9, .3, .3, hh * .5)) if t0 < t < t0 + 130 / v else None, .1 + k % 4 * .03)
    f.put(DOGRUN, lambda t: (-20 + (t - 6.2) * 62, G + 2) if 6.2 < t < 10.2 else None, .16); f.put(RUN, lambda t: (-46 + (t - 6.5) * 60, G - 10) if 6.5 < t < 11 else None, .2); say(f, 'WHO OPENED IT?!', 7.4, 9.4, 30, 66)
    w1 = words('THERE WAS A SIGN', edge=INKS, font=BIG, k=2, fade=('#ffffff', '#ffb0a0', '#ff5d5d')); f.put(w1, lambda t: ((210 - w1.w) // 2, 10) if 9.8 < t < 17.4 else None); w2 = words('127 BUGS ARE NOW IN PRODUCTION', '#ffe36b', INKS); f.put(w2, lambda t: ((210 - w2.w) // 2, 31) if 11 < t < 17.4 else None)
    f.put(SMALL, lambda t: (108 - max(0, t - 15.6) * 50, G - 9) if t > 12.6 else None, .5); say(f, 'THANK YOU', 13.2, 15.4, 112, G - 10); f.end()
    f.rect(210, 110, '#07050d', lambda t: (0, 0) if t > 17.6 else None); f.save('secret.svg', 'The locked door flies open and a swarm of bugs runs out. There was a sign.')


if __name__ == '__main__':
    for night in (True, False):
        [door(i, night) for i in range(6)]; desk(night); [divider(n, night) for n in (1, 2, 3, 4)]; orb(night); camp(night)
    secret()
