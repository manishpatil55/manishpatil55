"""The snake in pixel mode. Every day with activity on GitHub grows something in the garden, and the snake eats it all.
The workflow runs this file twice a day:  python3 snake.py <user> <folder>   (needs GITHUB_TOKEN)
For a test without the network:           python3 snake.py <saved answer.json> <folder>"""
import heapq, json, sys, urllib.request
from kit import *

INKS, C, W, H, Y0 = '#1c1420', 7, 420, 124, 60
ASK = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}'
LEVEL = {'FIRST_QUARTILE': 1, 'SECOND_QUARTILE': 2, 'THIRD_QUARTILE': 3, 'FOURTH_QUARTILE': 4}
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()


def calendar(source):
    if source.endswith('.json'): answer = json.load(open(source))
    else:
        r = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': ASK, 'variables': {'u': source}}).encode(), {'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'], 'Content-Type': 'application/json'})
        answer = json.load(urllib.request.urlopen(r, timeout=30))
    return answer['data']['user']['contributionsCollection']['contributionCalendar']


def route(food, n):
    """A way past all the food, from the left edge to the right one, that never crosses the snake itself."""
    path = [(x, 3) for x in range(-7, -1)]; left = dict(food); eaten = []; size = 5.0
    inside = lambda c: -2 <= c[0] <= n + 1 and -1 <= c[1] <= 7
    def reach(start, body):
        far, back, todo = {start: 0}, {}, [(0, start)]
        while todo:
            d, c = heapq.heappop(todo)
            for s in ((1, 0), (0, 1), (0, -1), (-1, 0)):
                m = (c[0] + s[0], c[1] + s[1])
                if inside(m) and m not in far and m not in body: far[m] = d + 1; back[m] = c; heapq.heappush(todo, (d + 1, m))
        return far, back
    def go(goal, back):
        way = []
        while goal != path[-1]: way.append(goal); goal = back[goal]
        for c in way[::-1]:
            path.append(c)
            if c in left: eaten.append((len(path) - 1, c, left.pop(c)))
    while left:
        body = set(path[-math.ceil(size + len(eaten) / 2):-1]); far, back = reach(path[-1], body); first = min(x for x, _ in left)
        near = [c for c in left if c in far]
        if not near: far, back = reach(path[-1], set()); near = [c for c in left if c in far]
        go(min(near, key=lambda c: (far[c] + 1.4 * (c[0] - first), c)), back)
    far, back = reach(path[-1], set(path[-12:-1])); goal = (n + 1, 3)
    if goal not in far: far, back = reach(path[-1], set())
    go(goal, back); path += [(x, 3) for x in range(n + 2, n + 10)]
    return path, eaten


CROPS = {1: ['.......', '.ll.ll.', '.lgllg.', '..glg..', '...g...', '...g...'], 2: ['..m.m..', '..mMm..', '..mMm..', '...g...', '.l.g.l.', '..lgl..'],
         3: ['...g...', '..lgl..', '.rrlrr.', '.rLrrr.', '.rrrLr.', '..rrr..', '...R...'], 4: ['...g...', '..gg...', '.yYLYy.', 'yyLLYyO', 'yyLYYyO', 'yyYYYyO', '.yYYyO.']}
CROP_INK = dict(INK, m='#ff7fb0', M='#ffd0e2', y='#ffb02e', Y='#ffd23f', O='#d97a1c')


def garden(cal, folder, night):
    weeks = cal['weeks']; n = len(weeks); x0 = (W - n * C) // 2; food, days = {}, {}
    for x, w in enumerate(weeks):
        for d in w['contributionDays']:
            days[x, d['weekday']] = d
            if d['contributionCount']: food[x, d['weekday']] = d
    path, eaten = route(food, n); step = min(.19, 58 / len(path)); start = .9; at = lambda i: start + i * step
    out = at(len(path) - 1); size = min(5 + len(eaten) / 2, 24); again = out + max(2.6, size * step - .6); T = round(again + 4.4, 1)
    px = lambda c: (x0 + c[0] * C + 3, Y0 + c[1] * C + 3); c = NIGHT if night else DAY; f = Film(W, H, T); q = random.Random(7)
    grass, grass2, tuft = ('#2c6a43', '#276040', '#3f8a4f') if night else ('#8fd257', '#84c74e', '#a9e072'); soil, soil2, rim = ('#4d3247', '#442b3f', '#35213a') if night else ('#b57a4c', '#a96f43', '#8b5233')

    # the land behind the garden
    a = Art(W, H).paste(sky(W, 50, c['sky']))
    if night: a.paste(stars(W, 30, 60, 5))
    a.paste(mountains(W, 30, [(30, 8, 1.2), (78, 15, 1.3), (126, 4, 1.1), (176, 14, 1.2), (224, 7, 1.1), (272, 16, 1.3), (318, 3, 1.1), (366, 13, 1.2), (404, 8, 1.1)], *c['far'], 5), 0, 14)
    for x in range(W): y = 36 + round(2 * math.sin(x * .045) + 1.5 * math.sin(x * .11)); a.box(x, y, 1, 14, c['hill'])
    for i in range(36): pine(a, 4 + i * 12 + q.randrange(7), 45 + q.randrange(3), q.choice((9, 12, 15)), *(c['pine'] if i % 3 else c['pine2']))
    a.box(0, 45, W, H - 45, grass)
    for _ in range(420): a.box(q.randrange(W), q.randrange(46, H), q.choice((2, 3, 5)), 1, grass2)
    for _ in range(130): x, y = q.randrange(W), q.randrange(47, H); a.box(x, y, 1, 2, tuft); a.dot(x + 1, y + 1, tuft)
    for x in range(-2, W, 14): a.box(x, 42, 2, 8, '#8a6a52' if night else '#e8cfa6').box(x + 2, 43, 12, 1, '#7a5a48' if night else '#d4b688').box(x + 2, 46, 12, 1, '#7a5a48' if night else '#d4b688')
    for _ in range(46):
        x, y = q.randrange(W), q.choice((q.randrange(49, 53), q.randrange(119, 123))); k = q.choice(c['flower']); a.box(x - 1, y, 3, 1, k).box(x, y - 1, 1, 3, k).dot(x, y, '#ffe36b')
    a.box(x0 - 3, Y0 - 3, n * C + 5, 7 * C + 5, rim)
    for (x, y), d in days.items(): X, Y = x0 + x * C, Y0 + y * C; a.box(X, Y, C - 1, C - 1, soil if (x + y) % 2 else soil2); a.box(X + (x * 5 + y * 3) % 4, Y + (x + y * 2) % 5, 2, 1, rim)
    months = [int(w['contributionDays'][0]['date'][5:7]) for w in weeks]
    for x, m in enumerate(months):
        if (x == 0 or m != months[x - 1]) and months[x:x + 3] == [m] * 3: a.paste(words(MONTHS[m - 1], '#9fc9a8' if night else '#3f7a34'), x0 + x * C, Y0 + 7 * C + 5)
    f.put(a)
    if night: f.put(Art(20, 20).disc(9, 9, 8, '#fff3cf').disc(7, 7, 2, '#e4d3a4').disc(12, 11, 2, '#e4d3a4'), (354, 3))
    else: f.put(Art(22, 22).disc(10, 10, 9, '#ffe36b').disc(10, 10, 7, '#ffd23f'), (354, 3))
    cl = Art(30, 7).box(0, 4, 30, 3, c['cloud'][1]).box(4, 2, 20, 3, c['cloud'][0]).box(9, 0, 10, 3, c['cloud'][0])
    for y, v, o in ((5, 3.1, 40), (14, 2.2, 250), (2, 2.6, 330)): f.put(cl, lambda t, y=y, v=v, o=o: ((o + t * v) % (W + 40) - 35, y))

    # what grows, until it is eaten; it comes back when the farmer passes
    back = lambda x: again + .5 + (1 - (x - x0) / (n * C)) * 2.5
    gone = {cell: at(i) for i, cell, _ in eaten}; best = max(food.values(), key=lambda d: d['contributionCount'], default=None)
    for cell, d in food.items():
        X, Y = px(cell); lv = LEVEL.get(d['contributionLevel'], 1); pic = Art(7, 7).sprite(CROPS[lv], ink=CROP_INK); t1, t2 = gone[cell] - .03, back(X); pc = f.pc; k = f'c{cell[0]}_{cell[1]}'
        f.css.append(f'.{k}{{animation-name:{k}}}@keyframes {k}{{0%,{pc(t1):.3f}%{{transform:scale(1)}}{pc(t1) + .002:.3f}%,{pc(t2):.3f}%{{transform:scale(0)}}{pc(t2 + .25):.3f}%{{transform:scale(1.35)}}{pc(t2 + .45):.3f}%,100%{{transform:scale(1)}}}}')
        f.body.append(f'<g transform="translate({X} {Y + 3})"><g class="a {k}"><g transform="translate(-3 -6)">{f.picture(pic)}</g></g></g>')
        if lv == 4:
            star = Art(3, 3).box(1, 0, 1, 3, '#ffffff').box(0, 1, 3, 1, '#ffffff'); f.put(star, lambda t, X=X, Y=Y, t1=t1: (X + 2, Y - 5) if t < t1 and (t + X) % 1.6 < .3 else None)

    # the snake: every piece follows the same road, a little later than the one before it
    points = [path[0]] + [b for a_, b, c_ in zip(path, path[1:], path[2:]) if (b[0] - a_[0], b[1] - a_[1]) != (c_[0] - b[0], c_[1] - b[1])] + [path[-1]]; index = []; i = 0
    for p in points:
        while path[i] != p: i += 1
        index.append(i)
    key = lambda p: 'transform:translate({}px,{}px)'.format(*px(p)); road = f'0%{{{key(points[0])}}}' + ''.join(f'{f.pc(at(i)):.3f}%{{{key(p)}}}' for i, p in zip(index, points)) + f'100%{{{key(points[-1])}}}'
    turn = lambda i: {(1, 0): 0, (0, 1): 90, (-1, 0): 180, (0, -1): 270}[(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1])]
    spin, now = ['0%{transform:rotate(0deg)}'], 0
    for i in index[:-1]:
        new = turn(i); d = (new - now + 180) % 360 - 180; spin.append(f'{f.pc(at(i) - .04):.3f}%{{transform:rotate({now}deg)}}'); now += d; spin.append(f'{f.pc(at(i) + .04):.3f}%{{transform:rotate({now}deg)}}')
    spin.append(f'100%{{transform:rotate({now}deg)}}'); lump, was = ['0%{transform:scale(1)}'], 0
    for i, *_ in eaten:
        t = at(i)
        if t - was > .5: lump.append(f'{f.pc(t):.3f}%{{transform:scale(1)}}{f.pc(t + .12):.3f}%{{transform:scale(1.5)}}{f.pc(t + .34):.3f}%{{transform:scale(1)}}'); was = t
    f.css.append(f'.road{{animation-name:road}}@keyframes road{{{road}}}.spin{{animation-name:spin}}@keyframes spin{{{"".join(spin)}}}.lump{{animation-name:lump}}@keyframes lump{{{"".join(lump)}100%{{transform:scale(1)}}}}')
    skin = [Art(7, 7).disc(3, 3, 3, INKS).disc(3, 3, 2, k).box(2, 2, 2, 1, hi) for k, hi in (('#8a4fc4', '#b584ea'), ('#8a4fc4', '#b584ea'), ('#6f38a8', '#9a63d4'), ('#ffd23f', '#fff0b3'))]; thin = Art(5, 5).disc(2, 2, 2, INKS).disc(2, 2, 1, '#8a4fc4')
    count = int(size * 2)
    for k in range(count, 0, -1):
        lag = k * step / 2; grown = (k / 2 - 5) * 2; late = f'style="animation-delay:{lag - T:.3f}s"'; pic = thin if k > count - 3 else skin[k % 4]; r = pic.w // 2
        piece = f'<g class="a road" {late}><g class="a lump" {late}><g transform="translate(-{r} -{r})">{f.picture(pic)}</g></g></g>'
        if grown > 0:
            born = at(eaten[min(math.ceil(grown), len(eaten)) - 1][0]) + lag; f.n += 1; name = f'b{f.n}'; f.css.append(f'.{name}{{animation-name:{name}}}@keyframes {name}{{0%,{f.pc(born):.3f}%{{visibility:hidden}}{f.pc(born) + .002:.3f}%,100%{{visibility:visible}}}}'); piece = f'<g class="a {name}">{piece}</g>'
        f.body.append(piece)
    heads = []
    for mouth, tongue in ((0, 0), (0, 1), (1, 0)):
        h = Art(17, 11).disc(6, 5, 5, INKS).disc(6, 5, 4, '#8a4fc4').box(3, 2, 4, 1, '#b584ea')
        for y in (1, 7): h.box(7, y, 3, 3, '#ffffff').box(9, y + 1, 1, 1, INKS).box(8, y + 1, 2, 1, INKS)
        if mouth: h.box(9, 4, 3, 3, '#e2483f').box(11, 4, 1, 3, INKS)
        if tongue: h.box(12, 5, 3, 1, '#ff5d7a').dot(15, 4, '#ff5d7a').dot(15, 6, '#ff5d7a')
        heads.append(h)
    bites = [at(i) for i, *_ in eaten]; gape = lambda t: 2 if any(-.24 < t - b < .02 for b in bites) else 1 if t % 1.9 < .3 else 0
    gap = Art(19 * 3, 11); [gap.paste(h, 19 * i) for i, h in enumerate(heads)]; cls = f.track(lambda t: (-19 * gape(t), 0), step=True)
    crown = Art(7, 9).sprite(['y.....', 'yy....', 'yYy...', 'yr....', 'yYy...', 'yy....', 'y.....'], 0, 1, CROP_INK); king = next((at(i) for i, _, d in eaten if d is best), 0); kcls = f.track(lambda t: (0, 0) if t >= king else None)
    f.body.append(f'<g class="a road" style="animation-delay:{-T:g}s"><g class="a spin" style="animation-delay:{-T:g}s"><svg x="-6" y="-5" width="17" height="11" viewBox="0 0 17 11"><g class="{cls}">{f.picture(gap)}</g></svg><g class="{kcls}"><g transform="translate(-5 -4)">{f.picture(crown)}</g></g></g></g>')
    for i, cell, d in eaten:
        X, Y = px(cell); big = d['contributionCount'] >= 10; w = words(f"+{d['contributionCount']}", ('#ffffff', '#ffd0e2', '#ffb0a0', '#ffe36b')[LEVEL.get(d['contributionLevel'], 1) - 1], INKS); t0 = at(i)
        f.put(w, lambda t, X=X, Y=Y, t0=t0, w=w: (min(max(X - w.w // 2, 2), W - w.w - 2), Y - 8 - 9 * min(1, (t - t0) / .5)) if t0 <= t < t0 + 1.1 else None)
        if d is best: b = boom(10, 4); f.put(b, lambda t, X=X, Y=Y, t0=t0: (X - 13, Y - 13) if t0 <= t < t0 + .5 else None, frame=lambda t, t0=t0: (t - t0) * 10)

    # the farmer and the dog run along the fence after the snake, then plant it all again
    def head(t):
        k = (t - start) / step
        if k <= 0: return px(path[0])[0]
        if k >= len(path) - 1: return px(path[-1])[0]
        i = int(k); return px(path[i])[0] + (px(path[i + 1])[0] - px(path[i])[0]) * (k - i)
    fps = 24; x, run, log_ = 26.0, 0, []
    for i in range(int(T * fps) + 2):
        t = i / fps
        if t < again: goal, v = min(max(head(t) - 14, 26), W - 46), 74
        else: goal, v = 26, (W - 46) / 3.1
        gap_ = goal - x
        if abs(gap_) > 16 or (t >= again and abs(gap_) > 2): run = 1 if gap_ > 0 else -1
        elif abs(gap_) < 3 or gap_ * run < 0: run = 0
        x += max(-v / fps, min(v / fps, gap_)) if run else 0; log_.append((x, run))
    me = lambda t: log_[max(0, min(int(t * fps + .5), len(log_) - 1))]; feet = 54; mirror = lambda s: (lambda o: o)(strip(*[Art(s.w // s.n, s.h).paste(s, -(s.w // s.n) * i).flipped() for i in range(s.n)])); face = lambda t: 1 if head(t) > me(t)[0] + 6 else -1
    for art, side, y, beat in ((RUN, 1, 22, .34), (mirror(RUN), -1, 22, .34)): f.put(art, lambda t, side=side, y=y: (me(t)[0], feet - y) if me(t)[1] == side else None, beat)
    for art, side in ((IDLE, 1), (mirror(IDLE), -1)): f.put(art, lambda t, side=side: (me(t)[0], feet - 21) if me(t)[1] == 0 and face(t) == side else None, 2.4)
    for art, side, d in ((DOGRUN, 1, -19), (mirror(DOGRUN), -1, 15)): f.put(art, lambda t, side=side, d=d: (me(t)[0] + d, feet - 7) if me(t)[1] == side else None, .28)
    for art, side, d in ((DOGSIT, 1, -19), (mirror(DOGSIT), -1, 15)): f.put(art, lambda t, side=side, d=d: (me(t)[0] + d, feet - 7) if me(t)[1] == 0 and face(t) == side else None, .5)
    can = Art(11, 8).box(3, 2, 6, 6, '#8b93a8').box(3, 2, 6, 1, '#c3c9da').line(0, 1, 3, 4, '#8b93a8').box(9, 3, 2, 1, '#6b748e').box(10, 3, 1, 4, '#6b748e').box(9, 6, 2, 1, '#6b748e'); f.put(can, lambda t: (me(t)[0] - 8, feet - 13) if again < t < T - .6 else None)
    for k in range(5): f.rect(1, 2, '#8fd0ff', lambda t, k=k: (me(t)[0] - 9 - k, feet - 11 + ((t * 2.2 + k * .2) % 1) * 20) if again < t < T - .9 else None)

    def say(text, t0, stay):
        b = bubble(text); X = min(max(me(t0)[0] + 9, 3), W - b.w - 3); f.put(b, lambda t: (X, feet - 24 - b.h + (t < t0 + .08)) if t0 <= t < t0 + stay else None)
    if eaten:
        say('SNAKE!', .7, 1.2); said = [.7]; lines = iter(('HEY! I MADE THAT!', 'THAT WAS A HARD ONE!', 'LEAVE ME ONE!', 'IT KEEPS GROWING!'))
        say(f"NOT THE {best['contributionCount']}!", king - .9, 1.9)
        for b in bites:
            if all(abs(b - s_) > 5 for s_ in said + [king]) and b < out - 4:
                line = next(lines, None)
                if line: say(line, b + .2, 1.7); said.append(b)
        say('BACK TO WORK', out + .2, 1.9)
    burp = bubble('BURP', '#8a4fc4'); f.put(burp, lambda t: (W - 40, Y0 + 4) if out - .1 < t < out + 1.3 else None)

    # the score, from the real calendar
    total = cal['totalContributions']; size_ = len(str(total)); done = lambda t: sum(d['contributionCount'] for i, _, d in eaten if at(i) <= t) if t < again + .5 else 0
    l1 = words('EATEN', '#ffffff', INKS, BIG); f.put(l1, (5, 4)); digits = strip(*[Art(7, 9).paste(words(str(i), '#ffe36b', INKS, BIG), i == 1) for i in range(10)])
    for i in range(size_): f.put(digits, (8 + l1.w + i * 6, 4), frame=lambda t, i=i: done(t) // 10 ** (size_ - 1 - i) % 10)
    f.put(words(f'OF {total} THIS YEAR', '#ffffff', INKS), (13 + l1.w + size_ * 6, 6))
    if best: b = words(f"BEST DAY {best['contributionCount']}", '#ffe36b', INKS); f.put(b, (W - 5 - b.w, 6))
    if night:
        for k in range(8): f.rect(1, 1, '#e8ff8a', lambda t, k=k: (40 + k * 47 + 9 * math.sin(t * .7 + k), 54 + 5 * math.sin(t * 1.1 + k * 2)) if (t * .8 + k * .37) % 1 < .6 else None)
    f.save(os.path.join(os.path.abspath(folder), f'pixel-snake-{"dark" if night else "light"}.svg'), f'A pixel snake eats {total} contributions out of a garden, while a farmer and a dog run after it')
    return T


if __name__ == '__main__':
    cal = calendar(sys.argv[1]); os.makedirs(sys.argv[2], exist_ok=True)
    for night in (True, False): print(f'{garden(cal, sys.argv[2], night)} seconds')
