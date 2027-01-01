"""The banner: a game that plays itself. Run this file to draw it again."""
from kit import *

W, H, T, G = 210, 92, 69, 74
INKS = '#1c1420'


def block(hit=False):
    a = Art(12, 12).box(0, 0, 12, 12, '#7a4a2c' if hit else '#f2a428'); a.box(1, 1, 10, 10, '#a9693f' if hit else '#ffd23f')
    for x, y in ((1, 1), (10, 1), (1, 10), (10, 10)): a.dot(x, y, '#5a3420')
    return a if hit else a.paste(words('?', INKS, font=BIG), 4, 3)


def mug(): return Art(12, 12).sprite(['...W..W.....', '..W..W......', '...W..W.....', 'wwwwwwww....', 'whhhhhhwww..', 'wwwwwwww.ww.', 'wgwwwwgw..w.', 'wwwwwwww.ww.', 'wggggggwww..', 'wwwwwwww....', '.WWWWWW.....'])


def signpost(lines, c='#f4f1e8', board='#a9693f', edge='#6e4226', legs=10):
    t = [words(l, c) for l in lines]; w = max(a.w for a in t) + 8; h = 7 * len(t) + 3; a = Art(w, h + legs)
    for x in (w // 4, w * 3 // 4): a.box(x, h, 2, legs, edge)
    a.box(0, 0, w, h, edge); a.box(1, 1, w - 2, h - 2, board)
    for i, l in enumerate(t): a.paste(l, (w - l.w) // 2, 3 + i * 7)
    return a


CURSOR = Art(8, 11).sprite(['k.......', 'kk......', 'kwk.....', 'kwwk....', 'kwwwk...', 'kwwwwk..', 'kwwwwwk.', 'kwwwkkkk', 'kwkwwk..', 'kk.kwwk.', '....kk..'])


def banner(name, c, night):
    f = Film(W, H, T); q = random.Random(4)
    score = [(0, 0)]; hx = 60
    earn = lambda t, n: score.append((t, n))

    def pop(text, t0, x, y, colour='#ffffff', stay=.8, up=9, drift=0, edge=INKS, font=TINY):
        a = words(text, colour, edge, font); f.put(a, lambda t: (min(max(x - a.w / 2 + (t - t0) * drift, 2), W - a.w - 2), y - up * min(1, (t - t0) / stay * 1.6)) if t0 <= t < t0 + stay else None)

    def say(text, t0, t1, x, y): b = bubble(text); f.put(b, lambda t: (x, y - b.h + (1 if t < t0 + .08 else 0)) if t0 <= t < t1 else None)

    def burst(t0, x, y, r, seed=1, drift=0):
        b = boom(r, seed); f.put(b, lambda t: (x - r - 3 + drift * (t - t0), y - r - 3) if t0 <= t < t0 + .5 else None, frame=lambda t: (t - t0) * 10)

    # ---------------------------------------------------------------- 1. The forest
    go = Road((0, 0), (4.5, 0), (5.1, 62), (11.7, 62), (12.1, 135), (15.5, 135), (16.1, 72), (18.5, 72), (18.9, 0), (21, 0)); end = 21.0
    near = lambda tm, dx, y, a=0, b=end, own=0: lambda t: (lambda x: (x, y) if -90 < x < W + 4 and a <= t < b else None)(hx + dx + go(tm) - go(t) + own * (tm - t))
    f.scene((0, end), shake=lambda t: (((t * 24) % 2 - .5) * 1.6, 0) if 11.75 < t < 12.0 else (0, 0))
    f.put(sky(W, H, c['sky']))
    if night: f.put(stars(W, 46, 46, 3)); m = Art(24, 24).disc(11, 11, 10, '#fff3cf'); [m.disc(x, y, r, '#e4d3a4') for x, y, r in ((8, 8, 2), (14, 13, 3), (7, 15, 1))]; f.put(m, (166, 32))
    else: f.put(Art(28, 28).disc(13, 13, 13, '#fff0b3').disc(13, 13, 10, '#ffe36b').disc(13, 13, 8, '#ffd23f'), (164, 30))
    cl = Art(W, 30, True)
    for x, y, w in ((16, 8, 22), (92, 20, 16), (150, 4, 26), (196, 22, 18)): cl.box(x, y, w, 3, c['cloud'][1]); cl.box(x + 3, y - 2, w - 8, 3, c['cloud'][0]); cl.box(x + 6, y - 4, w - 15, 2, c['cloud'][0])
    f.roll(cl, 4, lambda t: go(t) * .05 + t * 1.2)
    f.roll(mountains(W, 46, [(24, 8, 1.1), (66, 18, 1.2), (108, 4, 1.0), (152, 16, 1.1), (190, 10, 1.0)], *c['far'], 8), 30, lambda t: go(t) * .12)
    f.roll(mountains(W, 34, [(6, 12, 1.2), (48, 5, 1.1), (96, 14, 1.3), (138, 4, 1.0), (180, 11, 1.2)], *c['mid'], 4), 42, lambda t: go(t) * .25)
    h = Art(W, 30, True)
    for x in range(W):
        y = 13 + round(3 * math.sin(x * math.tau / W * 2) + 2 * math.sin(x * math.tau / W * 5)); h.box(x, y, 1, 30 - y, c['hill']); h.dot(x, y, c['hill2'])
    for i in range(19): pine(h, i * 11 + q.randrange(6), 17 + q.randrange(6), q.choice((9, 11, 13)), *c['pine2'])
    f.roll(h, 48, lambda t: go(t) * .5)
    tr = Art(W, 40, True)
    for x in (8, 22, 58, 104, 116, 130, 176, 192): pine(tr, x, 39, q.choice((20, 24, 28)), *c['pine'])
    f.roll(tr, G - 38, lambda t: go(t) * .75)
    f.roll(meadow(W, c), G - 5, go)

    sign = signpost(['DEFINITELY', 'NOT A TRAP'], board=c['log'][0], edge=c['log'][1]); f.put(sign, near(17.95, 0, G - sign.h))
    pit = Art(34, 20)
    for y in range(20): a = '#140c1c' if y < 12 else '#0b0712'; pit.box(0, y, 34, 1, a); pit.box(0, y, 2 + (y * 5 % 3 == 0), 1, c['soil2']); pit.box(32 - (y * 7 % 3 == 0), y, 3, 1, c['soil2'])
    f.put(pit, near(18.9, -6, G - 2))

    name_art = words('MANISH PATIL', edge=c['edge'], font=BIG, k=3, fade=c['name'])
    f.put(name_art, lambda t: ((W - name_art.w) // 2, 9 - max(0, t - 4.35) ** 2 * 190) if t < 5 else None)
    ps = words('PRESS START', '#ffffff', c['edge']); px = (W - ps.w) // 2
    f.put(ps, lambda t: (px, 42) if (t < 3.5 and t % 1 < .64) or (3.5 <= t < 4.3 and t % .17 < .085) else None)
    f.put(CURSOR, lambda t: (196 - 86 * min(1, max(0, t - 1.9) / 1.2), 96 - 50 * min(1, max(0, t - 1.9) / 1.2) + (1 if 3.45 < t < 3.6 else 0) + max(0, t - 4) * 70) if 1.9 < t < 4.8 else None)
    say('WOOF!', 4.15, 4.9, 48, 62)

    jumps = [(7.0, .42, 17), (8.5, .38, 15), (9.22, .34, 13), (10.55, .34, 13)]
    up = lambda t: max(leap(t, *j) for j in jumps)
    f.put(log(c), near(7.0, 0, G - 6))
    for i, (dx, y) in enumerate(((-26, 52), (-12, 40), (4, 34), (20, 40), (34, 52))):
        tc = 7.0 + dx / 62 * .55; f.put(COIN, near(7.0, dx * 1.0 + 2, y, 0, go.when(go(7.0) + dx - 4)), .5); earn(go.when(go(7.0) + dx - 4), 50)
    f.put(BUGWALK, near(8.84, 0, G - 9, 0, 8.84, 14), .2); f.put(BUGFLAT, near(8.84, 0, G - 3, 8.84, 10)); pop('+100', 8.84, 86, 58); earn(8.84, 100)
    f.put(block(), near(10.55, 0, 29, 0, 10.55)); f.put(block(True), lambda t: (hx + go(10.55) - go(t), 29 - leap(t, 10.64, .09, 4)) if 10.55 <= t < 15 else None)
    f.put(mug(), lambda t: (hx + go(10.55) - go(t), 29 - min(1, (t - 10.55) / .25) * 12) if 10.55 <= t < 11.0 else ((lambda k: (hx + 1 + (go(10.55) - go(11.0)) * (1 - k), 17 + 30 * k * k - 22 * k * (1 - k)))((t - 11.0) / .6) if 11.0 <= t < 11.6 else None))
    for i, tm in enumerate((12.75, 13.3, 13.75, 14.15, 14.5, 14.85)):
        f.put(BUGWALK, near(tm, 10, G - 9, 0, tm, 10), .2)
        f.put(BUGSPIN, lambda t, tm=tm, i=i: (hx + 12 + (t - tm) * (50 + i * 14), G - 12 - 130 * (t - tm) + 150 * (t - tm) ** 2) if tm <= t < tm + .9 else None, .14)
        pop(('+200', '+400', '+800', '+1600', '+3200', '+9999')[i], tm, 84 + i * 4, 50 - i * 2, ('#ffffff', '#fff0b3', '#ffe36b', '#ffc04d', '#ff9a3d', '#ff6f6f')[i], .55); earn(tm, (200, 400, 800, 1600, 3200, 9999)[i])
    dog = lambda t: 38 - 10 * min(1, max(0, t - 12) / 1.5) + 10 * min(1, max(0, t - 15.6)) if t < 19 else 38
    wait = lambda t: t < 4.5 or 18.75 < t < 19.95
    f.put(DOGSIT, lambda t: (dog(t), G - 9) if wait(t) else None, .5)
    f.put(DOGRUN, lambda t: (dog(t), G - 9 - max(leap(t, 7.37, .36, 13), leap(t, 9.25, .25, 6))) if 4.5 <= t <= 18.75 else None, .32)
    f.put(DOGRUN, lambda t: (38 + (t - 19.95) * 46, G - 9 - 50 * (t - 19.95) + 120 * (t - 19.95) ** 2) if t >= 19.95 else None, .2)
    ghost = lambda o, k: lambda t: (hx - o - ((t * 12) % 2 > 1), G - 22) if 11.95 < t < 15.9 and int(t * 12) % 3 != k else None
    f.put(strip(*[Art(12, 22).paste(RUN, -12 * i).filled('#ff9a3d') for i in range(4)]), ghost(8, 0), .22)
    f.put(strip(*[Art(12, 22).paste(RUN, -12 * i).filled('#ffd23f') for i in range(4)]), ghost(4, 1), .22)
    f.put(IDLE, lambda t: (hx, G - 21) if t < 4.5 else None, 2.4)
    f.put(RUN, lambda t: (hx, G - 22) if 4.5 <= t and (t < 11.95 or 15.9 <= t < 18.7) and up(t) <= 0 else None, .5)
    f.put(RUN, lambda t: (hx, G - 22) if 11.95 <= t < 15.9 or 18.7 <= t < 19.3 else None, .2)
    f.put(LEAP, lambda t: (hx, G - 20 - up(t)) if up(t) > 0 else None)
    f.put(CHEER, lambda t: (hx - 3, G - 23 + max(0, t - 19.55) ** 2 * 190) if 19.3 <= t < 20.3 else None, .25)
    say('UH OH', 19.3, 19.9, 70, 50)
    big = words('COFFEE!', edge=INKS, font=BIG, k=2, fade=('#ffffff', '#ffe36b', '#ff9a3d', '#f2553d')); f.put(big, lambda t: ((W - big.w) // 2 + 14, 12) if 11.6 < t < 12.7 and (t > 11.95 or t * 24 % 4 < 2) else None); earn(11.6, 500)
    for i in range(7): f.rect(22 + i * 5 % 14, 1, '#ffffff', lambda t, i=i: (W - ((t * (330 + i * 30) + i * 61) % (W + 60)), 20 + i * 7) if 12 < t < 15.6 else None, 'opacity=".55"')
    f.end()

    # ---------------------------------------------------------------- 2. The mine
    a0, b0 = 21.0, 32.6; cx = 84
    ride = Road((a0, 0), (22.5, 0), (23.3, 104), (29, 118), (b0, 130))
    far = int(ride(b0)) + W + 20
    gap = (ride(29.0) + 2, ride(29.0) + 64)
    top = lambda x: 66 - 8 * math.sin(x * .021) * min(1, x / 160) - 4 * math.sin(x * .049) * min(1, x / 160)
    f.scene((a0, b0), shake=lambda t: (0, ((t * 24) % 2 - .5) * 2) if 21.95 < t < 22.2 or 30.0 < t < 30.3 else (0, 0))
    f.put(Art(W, H).box(0, 0, W, H, '#150f26'))
    wall = Art(W, H, True); q.seed(8)
    for _ in range(46): x, y = q.randrange(W), q.randrange(H); wall.disc(x, y, q.randrange(4, 10), '#1d1534', q.randrange(3, 6))
    for _ in range(30): x, y = q.randrange(W), q.randrange(H); wall.box(x, y, q.randrange(3, 8), 1, '#2a1f49')
    f.roll(wall, 0, lambda t: ride(t) * .2)
    sp = Art(W, H, True)
    for i in range(15):
        x = i * 14 + q.randrange(6); n = q.randrange(8, 22)
        for y in range(n): k = (n - y) * 5 // n; sp.box(x - k, y, 2 * k + 1, 1, '#2f2352'); sp.box(x - k, y, 1, 1, '#44336f')
    for i in range(7):
        x = i * 30 + q.randrange(12); col = q.choice((('#5dc8e0', '#a5f0ff', '#2f7fa8'), ('#c56bd6', '#f3b2ff', '#7c3c9c'), ('#7ddc6a', '#d1ffb8', '#3d9150')))
        for dx, n in ((-4, 7), (0, 13), (4, 9)):
            for y in range(n): k = min(y // 2, 2); sp.box(x + dx - k, H - 20 - n + y, 2 * k + 1, 1, col[0]); sp.dot(x + dx - k, H - 20 - n + y, col[1]); sp.dot(x + dx + k, H - 20 - n + y, col[2])
        sp.box(x - 9, H - 20, 20, 20, '#2f2352')
    f.roll(sp, 0, lambda t: ride(t) * .45)
    rail = Art(far, 62)
    for x in range(far):
        if gap[0] <= x <= gap[1]: continue
        y = round(top(x)) - 34; rail.box(x, y, 1, 1, '#d5dbea'); rail.box(x, y + 1, 1, 1, '#7c86a0')
        if x % 6 < 3: rail.box(x, y + 2, 1, 2, '#8a5a35')
        if x % 26 < 3: rail.box(x, y + 4, 1, 62, '#5f3d28'); rail.dot(x, y + 4, '#8a5a35')
        if x % 26 == 13: rail.line(x, y + 4, x - 11, y + 16, '#4a2f22'); rail.line(x, y + 4, x + 11, y + 16, '#4a2f22')
    for x in (gap[0] - 2, gap[1] + 1): rail.box(x, round(top(x)) - 38, 2, 9, '#e2483f')
    f.put(rail, lambda t: (-ride(t), 34))
    here = lambda tm, dx, y, a=a0, b=b0: lambda t: (lambda x: (x, y) if -70 < x < W + 4 and a <= t < b else None)(cx + dx + ride(tm) - ride(t))
    for i in range(13):
        tm = 23.9 + i * .36 + (i > 8) * 1.6
        if 28.3 < tm < 29.7: continue
        xx = ride(tm) + cx; f.put(GEM, here(tm, 6, top(xx) - 30 - 5 * (i % 3 == 1), a0, tm)); earn(tm, 250)
    for i, dx in enumerate((-20, 0, 20)): f.put(GEM, here(29.0, dx + 24, (20, 12, 20)[i], a0, 29.0 + dx / 118 + .12)); earn(29.0 + dx / 118 + .12, 250)
    duck = Art(40, 34); duck.box(8, 0, 1, 20, '#8a5a35'); duck.box(31, 0, 1, 20, '#8a5a35'); duck.box(4, 20, 32, 9, '#6e4226').box(5, 21, 30, 7, '#a9693f').paste(words('DUCK!', '#fff6c2'), 11, 22)
    duck.sprite(['...yyy...', '..yykyYY.', '..yyyyY..', 'y.yyyy...', 'yyyyyyy..', '.yyyyyy..'], 15, 14); f.put(duck, here(26.6, 0, 0))
    say('QUACK', 26.1, 27.0, 92, 15)
    beast = strip(*[Art(13, 9).paste(BUGWALK, -13 * i).flipped().double(4) for i in range(2)])
    bx = lambda t: -58 + 62 * min(1, max(0, t - 24.4) / 1.4) + 5 * math.sin(t * 3)
    bd = 29.0 + (cx - 30) / 118
    by = lambda t: top(ride(t) + bx(t) + 26) - 35 if t < bd else top(ride(bd) + bx(bd) + 26) - 35 + 190 * (t - bd - .2) ** 2 * (t > bd + .2)
    f.put(beast, lambda t: (bx(min(t, bd)) - (40 * (t - bd - .2) if t > bd + .2 else 0), by(t)) if 24.4 < t < bd + .95 else None, .2)
    tag = words('LEGACY CODE', '#ffb0a0', INKS); f.put(tag, lambda t: (max(2, bx(t) + 4), by(t) - 9) if 24.7 < t < 26 or 27.2 < t < bd else None)
    say('NOM NOM', 27.3, 28.5, 40, 24); pop('NOOOO!', bd + .25, 34, 60, '#ff9a8a', 1.0, 24, font=BIG); earn(bd + .6, 5000)
    cart = Art(30, 15); cart.box(1, 0, 28, 2, '#aab3c8'); cart.box(2, 2, 26, 8, '#6b748e'); cart.box(4, 4, 22, 1, '#8b93a8'); cart.box(3, 10, 24, 1, '#454c63')
    for x in (8, 21): cart.disc(x, 11, 3, INKS); cart.disc(x, 11, 1, '#aab3c8')
    full = [Art(30, 29).paste(Art(12, 13).sprite(HEAD + BODY[:5]), 5, 2).paste(Art(9, 7).paste(DOGHEAD, -9 * i), 18, 8).paste(cart, 0, 14) for i in range(2)]
    ay = lambda t: top(ride(t) + cx + 14) - leap(t, 29.05, .46, 24)
    f.put(CHEER, lambda t: (cx + 2, -24 + (t - 21.5) * 150) if 21.5 < t < 21.95 else None, .2); f.put(DOGRUN, lambda t: (cx + 14, -12 + (t - 21.62) * 160) if 21.62 < t < 22.0 else None, .2)
    f.put(cart, lambda t: (cx, ay(t) - 14) if t < 22 else None); f.put(strip(*full), lambda t: (cx, ay(t) - 28 + (1 if 22 <= t < 22.2 else 0)) if t >= 22 else None, .22)
    pop('THUD', 22.0, cx + 15, 34, '#ffe36b', .5); say('WHEEE!', 23.3, 24.3, cx + 16, 36)
    f.end()

    # ---------------------------------------------------------------- 3. The city
    a1, b1 = b0, 46.6; vx = 62; R = 82
    run = Road((a1, 96), (b1, 96)); city = (['#0c0a26', '#1a1242', '#341a5c', '#5f2470', '#a03a78', '#e0647a'] if night else ['#3b3f8f', '#6a52a8', '#a860a8', '#e07898', '#ff9f82', '#ffcf8a'])
    f.scene((a1, b1), shake=lambda t: (0, ((t * 24) % 2 - .5)) if 40.2 < t < 40.5 else (0, 0)); f.put(sky(W, R, city))
    if night: f.put(stars(W, 34, 30, 9))
    sun = Art(40, 40).disc(19, 19, 18, '#ff8a6a' if night else '#ffe9a0')
    for y in (22, 26, 29, 32, 34, 36): [sun.clear(x, y) for x in range(40)]
    f.put(sun, (150, 26))

    def blocks(seed, lo, hi, body, lit, step):
        r = random.Random(seed); a = Art(W, 70, True); x = 0
        while x < W:
            w = min(r.randrange(*step), W - x); h = r.randrange(lo, hi); w = W - x if W - x - w < 6 else w; a.box(x, 70 - h, w, h, body); a.box(x, 70 - h, w, 1, lit[2]); a.box(x + w // 2, 66 - h, 1, 4, body)
            for yy in range(70 - h + 3, 68, 4):
                for xx in range(x + 2, x + w - 2, 3):
                    if r.random() < .42: a.box(xx, yy, 1, 2, r.choice(lit[:2]))
            x += w
        return a
    f.roll(blocks(2, 22, 50, '#2a1c52' if night else '#8a5a9c', ('#6a4a8c', '#8a5fa0', '#3a2868') if night else ('#c48ab8', '#e0a8c0', '#a070ac'), (10, 20)), R - 74, lambda t: run(t) * .15)
    f.roll(blocks(5, 14, 36, '#170f33' if night else '#54407c', ('#ffd76b', '#5dc8e0', '#2c1e55') if night else ('#ffe3a0', '#ffc27a', '#6a5496'), (14, 26)), R - 72, lambda t: run(t) * .4)
    street = Art(W, 16, True); street.box(0, 0, W, 2, '#8b86a8' if not night else '#4b4470'); street.box(0, 2, W, 14, '#3a3454' if not night else '#1f1a35')
    for x in range(0, W, 30): street.box(x, 9, 16, 1, '#ffe36b')
    f.roll(street, R - 6, run)
    by1 = lambda tm, dx, y, a=a1, b=b1: lambda t: (lambda x: (x, y) if -80 < x < W + 4 and a <= t < b else None)(vx + dx + run(tm) - run(t))

    def board(title, colour, pic, tm):
        t = words(title, colour); w = max(t.w + 14, 62); a = Art(w, 64)
        for x in (12, w - 14): a.box(x, 36, 2, 28, '#5b5478')
        a.box(0, 0, w, 37, colour); a.box(1, 1, w - 2, 35, '#120c26'); a.paste(t, (w - t.w) // 2, 28)
        f.put(a, by1(tm, -10, 12)); f.put(pic, by1(tm, -10 + (w - pic.w // getattr(pic, 'n', 1)) // 2, 15), .8)
    disc = []
    for i in range(4):
        a = Art(22, 22).disc(10, 10, 9, '#2b2440').disc(10, 10, 6, '#3c3358').disc(10, 10, 3, '#1ed760').disc(10, 10, 0, '#120c26'); k = i * math.pi / 2 + .6; [a.dot(10 + math.cos(k) * r, 10 + math.sin(k) * r, '#cfc6ee') for r in (5, 6, 7, 8)]; disc.append(a)
    face = []
    for eyes, mouth in (('o', ['.......', '#.....#', '.#####.']), ('O', ['..###..', '..#.#..', '..###..']), ('-', ['.......', '.#####.', '#.....#']), ('o', ['.......', '#######', '.......'])):
        a = Art(22, 22).disc(10, 10, 9, '#ffd23f'); [a.box(x, 7, 2, {'o': 2, 'O': 3, '-': 1}[eyes], INKS) for x in (6, 13)]; [a.dot(7 + i, 12 + j, INKS) for j, row in enumerate(mouth) for i, ch in enumerate(row) if ch == '#']; a.box(0, 0, 4, 1, '#5dff9a').box(0, 0, 1, 4, '#5dff9a').box(17, 0, 4, 1, '#5dff9a').box(20, 0, 1, 4, '#5dff9a').box(0, 20, 4, 1, '#5dff9a').box(0, 17, 1, 4, '#5dff9a').box(17, 20, 4, 1, '#5dff9a').box(20, 17, 1, 4, '#5dff9a'); face.append(a)
    lap = []
    for i in range(4):
        a = Art(34, 22); a.disc(16, 10, 14, '#5a5478', 8).disc(16, 10, 9, '#120c26', 4); k = i * math.pi / 2; a.box(15 + math.cos(k) * 12, 9 + math.sin(k) * 6, 3, 2, '#ff4d4d'); lap.append(a)
    stick = []
    for i in range(2):
        a = Art(26, 22).box(2, 14, 22, 6, '#6b4ad0').box(2, 14, 22, 1, '#9c80f2').box(18, 12, 3, 2, '#ffd23f'); a.line(10, 13, 8 if i else 12, 5, '#cfc6ee'); a.disc(7 if i else 12, 3, 3, '#ff5d7a'); stick.append(a)
    pot = []
    for i in range(2):
        a = Art(24, 22); [a.box(11 - w, 2 + y, 2 * w + 1, 1, ('#d9793f', '#e89556')[(y + i) % 3 == 0]) for y, w in enumerate((4, 3, 3, 4, 6, 7, 8, 8, 8, 7, 6, 5))]; a.box(2, 14, 19, 2, '#9a8f7a').box(9, 16, 5, 4, '#6e6455'); pot.append(a)
    for x in ((34.4, 'SPINDLE', '#1ed760', disc), (36.2, 'FER', '#ffd23f', face), (38.0, 'BEAT THE LAP', '#ff5d5d', lap), (39.8, 'RK8 ARCADE', '#a78bff', stick), (41.6, 'CHAAK POTTERY', '#ff9f5d', pot)): board(x[1], x[2], strip(*x[3]), x[0])
    ramp = Art(40, 20)
    for x in range(40): k = round((x / 39) ** 1.6 * 18); ramp.box(x, 20 - k, 1, k, ('#e2483f', '#f4f1e8')[x // 5 % 2])
    f.put(ramp, by1(45.25, -2, R - 20)); f.put(signpost(['SPACE', 'THIS WAY'], board='#2f8f5b', edge='#1f5f40', legs=18), by1(44.9, -34, R - 42))
    cam = Art(10, 46).box(4, 8, 2, 38, '#8b93a8').box(0, 0, 10, 9, '#3b4258').disc(4, 4, 2, '#8bcbf0'); f.put(cam, by1(42.75, 30, R - 46))
    baddie = Art(12, 13).sprite([r[::-1] for r in BUG], 0, 5); baddie.box(7, 8, 5, 2, INKS)
    foe = car(body=dict(CAR_INK, r='#7d4fc9', R='#53308f', f='#ab84ec'), driver=baddie)
    fx = lambda t: -50 + 56 * min(1, max(0, t - 35.6) / 1.2) + 4 * math.sin(t * 2.4) - max(0, t - 40.1) ** 2 * 70
    f.put(foe, lambda t: (fx(t), R - 22) if 35.6 < t < 41.4 else None, .16)
    say('GIVE BACK THE COFFEE!', 36.9, 38.5, 20, 65); say('OUT OF MEMORY', 39.9, 41.2, 10, 65); burst(40.0, 30, 64, 7, 3, -14); burst(40.3, 20, 66, 5, 5, -20); earn(40.2, 4040)
    lift = lambda t: 0 if t < 45.25 else min(18, (t - 45.25) * 46) if t < 45.63 else 18 + (t - 45.63) * 95
    f.put(car(), lambda t: (vx + max(0, t - 45.6) * 26, R - 22 - lift(t) - (1 if t * 4 % 2 < .3 else 0)) if t < 46.5 else None, .16)
    say('WOOF!', 38.7, 39.7, 50, 66)
    f.rect(W, H, '#ffffff', lambda t: (0, 0) if 42.75 <= t < 42.87 or 42.95 <= t < 43.0 else None)
    snap = Art(64, 50).box(0, 0, 64, 50, '#ffffff').box(4, 4, 56, 34, '#7a5fc0'); snap.paste(Art(28, 17).paste(car(), -4, 0).double(2), 4, 4); snap.paste(words('BEST DOG EVER', INKS), 6, 42); snap.box(0, 0, 64, 1, '#d5d0e2')
    f.put(snap.around(INKS), lambda t: (112, 10 + 90 * max(0, 1 - (t - 43.0) / .22) ** 2) if 43.0 <= t < 44.75 else None); earn(42.8, 777)
    f.end()

    # ---------------------------------------------------------------- 4. Space
    a2, b2 = b1, 61.0
    f.scene((a2, b2), shake=lambda t: ((round(t * 24) % 3 - 1) * 1.5, (round(t * 24) % 2 - .5) * 2) if 56.9 < t < 58.3 or 58.5 < t < 59.3 or 55.0 < t < 55.2 else (0, 0))
    f.put(sky(W, H, ['#05040f', '#090719', '#100b26', '#190f35', '#221343']))
    f.roll(stars(W, H, 46, 21, ('#6d6a9c', '#8a86bd'), True), 0, lambda t: (t - a2) * 9); f.roll(stars(W, H, 24, 22, wrap=True), 0, lambda t: (t - a2) * 32)
    pl = Art(54, 34).disc(24, 17, 14, '#d98a5f').disc(20, 13, 9, '#eba877')
    for x in range(54): y = 17 + (x - 27) * .22; [pl.dot(x, y + j, '#ffe3b8') for j in (0, 1) if not 14 < x < 34]; pl.dot(x, y + 2, '#c9a27a')
    f.put(pl, lambda t: (150 - (t - a2) * 5, 8))
    ry = lambda t: 38 + 9 * math.sin((t - a2) * 1.5) if t < 52.6 else 38 + 9 * math.sin((52.6 - a2) * 1.5) * max(0, 1 - (t - 52.6)) - leap(t, 53.35, .5, 20) + leap(t, 54.3, .45, 20) - leap(t, 55.9, .4, 8)
    rx = lambda t: -46 + 62 * (1 - (1 - min(1, (t - a2) / 1.4)) ** 2) + max(0, t - 60.2) ** 2 * 400 - (5 if 56.9 < t < 58.3 else 0)
    ship = rocket(); ship.disc(9, 13, 3, INK['s']); ship.box(6, 10, 2, 7, INK['h']); ship.box(8, 10, 2, 2, INK['h']); ship = ship.turned()
    # the window after the turn: put the driver the right way up
    ship.disc(26, 9, 4, '#34406e').disc(26, 9, 3, '#8bcbf0'); ship.box(24, 7, 5, 2, INK['h']).box(23, 8, 2, 3, INK['h']).box(25, 9, 4, 3, INK['s']).dot(27, 9, INK['e'])
    flame = strip(*[Art(9, 14).paste(FIRE, -9 * i).turned() for i in range(2)])
    f.put(flame, lambda t: (rx(t) - 12, ry(t) + 5), .12); f.put(ship, lambda t: (rx(t), ry(t)))
    small = strip(*[Art(13, 9).paste(BUGWALK, -13 * i) for i in range(2)])
    for i, (tm, y) in enumerate(((48.3, 0), (48.9, 0), (49.45, 0), (49.95, 0), (50.4, 0))):
        ty = ry(tm) + 9; ex = 150 - i * 7; f.put(small, lambda t, tm=tm, ty=ty, ex=ex: (ex + (tm - t) * 62, ty - 5 + 5 * math.sin((tm - t) * 4)) if tm - 1.4 < t < tm else None, .18)
        ts = tm - (ex - 56) / 330; f.put(Art(12, 2).box(0, 0, 12, 2, '#7dffb0').box(6, 0, 6, 1, '#ffffff'), lambda t, ts=ts, ty=ty: (56 + (t - ts) * 330, ty) if ts <= t < ts + (150 - 56) / 330 and 56 + (t - ts) * 330 < ex + 4 else None)
        burst(tm, ex + 6, ty, 9, i); pop('+500', tm + .1, ex + 6, ty - 8, '#ffe36b', .6); earn(tm, 500)
    warn = Art(W, 23).box(0, 0, W, 23, '#c22f3d').box(0, 4, W, 15, '#1c0a14'); wt = words('WARNING! BIG BUG', '#ff6a5d', font=BIG)
    for x in range(-4, W, 8): [warn.line(x, y0, x + 3, y0 + 3, '#ffd23f', 2) for y0 in (0, 19)]
    warn.box(0, 4, W, 15, '#1c0a14'); warn.paste(wt, (W - wt.w) // 2, 8); f.put(warn, lambda t: (0, 34) if 50.9 < t < 52.3 and (t - 50.9) % .36 < .26 else None)
    boss = []
    for i in range(2):
        a = Art(62, 58); p, pd = '#8a4fc4', '#5b2f94'
        for j, (x, y) in enumerate(((24, 46), (36, 48), (48, 45))): a.line(x, y, x - 4 + i * 3, y + 9, pd, 2); a.line(x - 4 + i * 3, y + 9, x - 8 + i * 3, y + 9, pd, 2)
        a.disc(38, 28, 21, '#a12a3c', 20).disc(37, 26, 19, '#d8403f', 17); a.line(38, 8, 42, 47, '#701a30', 2)
        for x, y, r in ((27, 18, 3), (49, 20, 4), (31, 34, 4), (50, 35, 3), (40, 15, 2), (25, 27, 2)): a.disc(x, y, r, '#701a30')
        a.disc(15, 27, 12, pd).disc(14, 26, 11, p); a.line(10, 15, 5, 5 + i, pd, 2); a.line(18, 14, 17, 4 + i, pd, 2); a.disc(5, 4 + i, 2, '#ffd23f'); a.disc(17, 3 + i, 2, '#ffd23f')
        for x in (6, 15): a.disc(x + 2, 24, 3, '#ffffff'); a.box(x + 1, 24, 2, 2, '#e02f3a')
        a.line(4, 18, 9, 21, INKS, 2); a.line(20, 18, 15, 21, INKS, 2)
        a.box(7, 31, 13, 5 if i else 2, INKS); [a.box(x, 31, 1, 2 if i else 1, '#ffffff') for x in (8, 11, 14, 17)]
        boss.append(a)
    zx = lambda t: 214 - 74 * (1 - (1 - min(1, max(0, t - 51.6) / 1.1)) ** 2) + (2 * math.sin(t * 40) if 56.9 < t < 58.5 else 0); zy = lambda t: 19 + 5 * math.sin((t - 51.6) * 2.1)
    f.put(strip(*boss), lambda t: (zx(t), zy(t)) if 51.6 < t < 58.6 else None, .5)
    f.put(strip(*[b.filled('#ffffff') for b in boss]), lambda t: (zx(t), zy(t)) if (56.95 < t < 58.6 and t * 24 % 4 < 2) or any(k <= t < k + .07 for k in (53.1, 54.0, 54.7)) else None, .5)
    for text, t0, y in (('NULL', 52.95, 40), ('404', 53.85, 26), ('UNDEFINED', 54.55, 41)):
        a = words(text, '#ff9a8a', '#701a30', BIG); hit = text == 'UNDEFINED'; f.put(a, lambda t, t0=t0, y=y, hit=hit: (146 - (t - t0) * 190, y) if t0 <= t < t0 + (.5 if hit else 1.1) else None)
    burst(55.03, 54, 46, 8, 2); pop('OUCH', 55.05, 46, 34, '#ff9a8a', .6)
    for k in (53.1, 54.0, 54.7): f.put(Art(12, 2).box(0, 0, 12, 2, '#7dffb0').box(6, 0, 6, 1, '#ffffff'), lambda t, k=k: (56 + (t - k + .28) * 330, ry(k - .28) + 9) if k - .28 <= t < k else None); pop('0', k, 146, 24, '#c3c7dd', .5)
    say('WORKS ON MY MACHINE', 55.3, 56.5, 96, 22)
    f.put(bubble('SUDO WOOF!', '#a12a3c'), lambda t: (50, 24 - (t < 56.28)) if 56.2 <= t < 57.1 else None)
    for hh, col in ((19, '#2f9e68'), (13, '#7dffb0'), (7, '#ffffff')):
        f.rect(150, hh, col, lambda t, hh=hh: (rx(t) + 39, ry(t) + 9.5 - hh / 2 * (.8 + .2 * (round(t * 24) % 2)), min(1, max(.02, (t - 56.95) / .25)), .8 + .2 * (round(t * 24) % 2)) if 56.95 < t < 58.45 else None)
    for i, (t0, x, y, r) in enumerate(((58.45, 160, 30, 12), (58.6, 182, 46, 14), (58.75, 150, 52, 11), (58.9, 176, 26, 16), (59.1, 166, 42, 22))): burst(t0, x, y, r, i)
    f.rect(W, H, '#ffffff', lambda t: (0, 0) if 58.5 <= t < 58.6 or 59.1 <= t < 59.2 else None)
    bar = Art(84, 12).box(0, 6, 84, 6, INKS).box(1, 7, 82, 4, '#4a1a2a').paste(words('THE BIG BUG', '#ffffff'), 19, 0); f.put(bar, lambda t: (63, 76) if 52.5 < t < 58.7 else None)
    f.rect(82, 4, '#ff5d5d', lambda t: (64, 83, max(.001, 1 if t < 53.1 else .985 if t < 54 else .97 if t < 56.95 else .97 * (1 - (t - 56.95) / 1.5)), 1) if 52.5 < t < 58.6 else None)
    earn(59.1, 50000); win = words('BUG FIXED!', edge=INKS, font=BIG, k=3, fade=('#ffffff', '#fff0b3', '#ffd23f', '#ff9a3d')); f.put(win, lambda t: ((W - win.w) // 2, 32 if t > 59.55 else 32 - 60 * (1 - (t - 59.3) / .25)) if t > 59.3 else None)
    f.end()

    # ---------------------------------------------------------------- 5. The moon
    f.scene((b2, T)); f.put(Art(W, H).box(0, 0, W, H, '#07061a')); f.put(stars(W, 74, 70, 31))
    earth = Art(40, 40).disc(19, 19, 17, '#2f7fd6').disc(16, 16, 13, '#4b9cf0')
    for x, y, r, s in ((12, 12, 5, 4), (17, 20, 4, 6), (28, 14, 4, 5), (27, 27, 5, 3)): earth.disc(x, y, r, '#5cc46a', s)
    for x, y, w in ((7, 9, 8), (18, 26, 11), (22, 10, 9)): earth.box(x, y, w, 1, '#ffffff')
    f.put(earth, (160, 26)); m = Art(W, 22)
    for x in range(W): y = round(2 * math.sin(x * .05) + 1.5 * math.sin(x * .13)) + 4; m.box(x, y, 1, 22, '#a9a7bd'); m.box(x, y, 1, 1, '#d8d6e6')
    for x, y, r in ((20, 14, 6), (92, 15, 8), (160, 13, 6), (196, 17, 5), (58, 18, 4)): m.disc(x, y, r, '#8582a0', 2); m.disc(x, y + 1, r - 2, '#9694ae', 1)
    f.put(m, (0, 70)); f.put(rocket(), (18, 36))
    flag = []
    for i in range(2): a = Art(26, 30).box(2, 0, 1, 30, '#d8d6e6'); [a.box(3 + x, 1 + ((x + i * 4) // 4) % 2, 1, 12, '#4fb548') for x in range(20)]; a.paste(words('M', '#ffffff', font=BIG), 10, 4); flag.append(a)
    f.put(strip(*flag), (128, 43), .6)
    helm = lambda art, n, x, y, r: strip(*[(lambda a: ([a.dot(x + math.cos(k / 30 * math.tau) * r, y + math.sin(k / 30 * math.tau) * r, '#bfe6ff') for k in range(30)], a)[1])(Art(art.w // n + 4, art.h + 4).paste(Art(art.w // n, art.h).paste(art, -art.w // n * i), 2, 4)) for i in range(n)])
    up_, calm = helm(CHEER, 2, 11, 9, 8), helm(IDLE, 4, 8, 9, 8)
    f.put(up_, lambda t: (84, 46 - abs(math.sin((t - b2) * 2.6)) * 12) if t < 65.1 else None, .5); f.put(calm, lambda t: (87, 48) if t >= 65.1 else None, 2)
    dg = helm(DOGSIT, 2, 13, 6, 6); f.put(dg, lambda t: (58, 61 - (abs(math.sin((t - b2) * 3.1)) * 9 if t < 65.1 else 0)), .5)
    for i in range(22):
        x, v, o = q.randrange(W), q.uniform(16, 30), q.uniform(0, 3); f.rect(2, 2 if i % 2 else 1, q.choice(('#ff6f91', '#ffd23f', '#5dc8e0', '#86d95c', '#a78bff')), lambda t, x=x, v=v, o=o: (x + 5 * math.sin(t * 2 + o), -4 + ((t - b2) * v + o * 30) % 84) if t < 66.5 and (t - b2) * v + o * 30 < 84 * 2 else None)
    f.put(win, lambda t: ((W - win.w) // 2, 8 - max(0, t - 64.7) ** 2 * 160) if t < 65.3 else None)
    new = words('2 NEW BUGS FOUND', '#ff8a7a', INKS, BIG); f.put(new, lambda t: ((W - new.w) // 2, 12) if t > 65.3 and (t > 65.9 or t * 24 % 6 < 3) else None)
    for o in (0, 18): f.put(BUGWALK, lambda t, o=o: (212 + o - (t - 64.2) * 24, 64), .22)
    say('WOOF?', 65.7, 66.8, 70, 58)
    f.end()

    # ---------------------------------------------------------------- The score and the curtain
    f.scene((5.2, b2)); total = lambda t: sum(n for k, n in score if k <= t); k = words('0', edge=INKS).w
    digits = strip(*[words(str(i), '#ffffff', INKS) if i != 1 else Art(5, 7).paste(words('1', '#ffffff', INKS)) for i in range(10)])
    f.put(COIN, (4, 3), .6)
    for i in range(6): f.put(digits, (13 + i * 4, 3), frame=lambda t, i=i: total(t) // 10 ** (5 - i) % 10)
    for i in range(3): f.put(HEART, lambda t, i=i: (W - 12 - i * 9, 4) if t < 55.03 or i < 1 else None)
    for a, b, s in ((5.2, 20.6, 'LEVEL 1: FRESH AIR'), (21.0, 32.2, 'LEVEL 2: LEGACY CODE'), (32.7, 46.2, 'LEVEL 3: NIGHT SHIFT' if night else 'LEVEL 3: OVERTIME'), (46.7, 61, 'LEVEL 4: PRODUCTION')):
        w = words(s, '#ffffff', INKS); f.put(w, lambda t, a=a, w=w: ((W - w.w) // 2, 3 - 12 * max(0, 1 - (t - a) / .3)) if a <= t < a + 3 else None)
    f.end()
    hole = []; r = 24  # a see-through disc in a black sheet
    for y in range(-r, r): x = round((r * r - (y + .5) ** 2) ** .5); hole.append((x, y))
    k = 9; path = 'M-90000-90000H90000V90000H-90000Z' + f'M{hole[0][0]*k} {-r*k}' + ''.join(f'H{x*k}V{(y+1)*k}' for x, y in hole) + ''.join(f'H{-x*k}V{y*k}' for x, y in hole[::-1]) + 'Z'
    for at_, x0, y0, x1, y1 in ((a0, 74, 78, cx + 14, 50), (b0, cx + 14, 46, vx + 22, 66), (b1, 90, 20, 30, 46), (T, 96, 60, 0, 0)):
        last = at_ == T; s, e = at_ - .62, min(at_ + .55, T); f.scene((s, e))
        f.wrap(f'<path fill="#07050d" fill-rule="evenodd" d="{path}"/>', lambda t: (lambda z: (x0, y0, z, z))(max(.004, 1 - (t - s) / .5)) if t < at_ - .1 else ((lambda z: (x1, y1, z, z))(max(.004, (t - at_) / .5)) if t >= at_ and not last else None))
        f.rect(W, H, '#07050d', lambda t: (0, 0) if at_ - .14 <= t < at_ + .02 else None); f.end()
    f.save(name, 'Manish Patil. A pixel game that plays itself: a run through the forest, a mine cart, a night drive, and a space fight against a giant bug.')


if __name__ == '__main__':
    banner('game-dark.svg', NIGHT, True); banner('game-light.svg', DAY, False)
