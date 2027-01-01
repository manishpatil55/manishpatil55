"""The inventory, the high scores and the arcade buttons. Run this file to draw them again."""
from kit import *
INKS = '#1c1420'

LOOK = lambda night: dict(back='#171029', panel='#241a3f', line='#4b3b78', slot='#1b1332', text='#f4f1e8', soft='#a99fcf', hot='#ffd23f') if night else \
    dict(back='#f3e2c2', panel='#fff6e0', line='#a9693f', slot='#f0d9ae', text='#3a2438', soft='#8f6a4e', hot='#e2483f')


def icons():
    """Ten things to carry, each 18 by 18. All drawn for this page."""
    o = {}
    a = Art(18, 18)
    for x0, y0, x1, y1 in ((3, 15, 14, 15), (14, 11, 14, 15), (4, 11, 14, 11), (4, 7, 4, 11), (4, 7, 11, 7), (11, 3, 11, 7)): a.line(x0, y0, x1, y1, '#3f9c5a', 3)
    a.box(9, 1, 7, 5, '#57c274').box(13, 2, 1, 2, INKS).box(16, 4, 2, 1, '#e2483f').box(5, 12, 2, 1, '#ffd23f').box(9, 12, 2, 1, '#ffd23f').box(6, 8, 2, 1, '#ffd23f'); o['PYTHON'] = a
    a = Art(18, 18)
    for y in range(16): h = 7 if y < 8 else 7 - (y - 8) * 7 // 8; a.box(9 - h, 1 + y, 2 * h, 1, '#3b82d6'); a.box(9, 1 + y, h, 1, '#2a62a8')
    a.paste(words('TS', '#ffffff'), 5, 5); o['TYPESCRIPT'] = a
    a = Art(18, 18).box(3, 2, 12, 14, '#ffe08a').box(1, 1, 16, 3, '#f2b93c').box(1, 14, 16, 3, '#f2b93c').box(1, 3, 16, 1, '#c98a24').paste(words('JS', INKS), 6, 7); o['JAVASCRIPT'] = a
    a = Art(18, 18).box(7, 11, 4, 7, '#8a5a35').box(6, 10, 6, 2, '#b57a48').disc(8, 6, 5, '#e2483f').disc(8, 7, 3, '#ff9a3d').disc(8, 8, 1, '#ffe36b').box(8, 0, 1, 2, '#e2483f'); o['PYTORCH'] = a
    a = Art(18, 18)
    for y in range(5): a.box(9 - 2 * y - 1, 1 + y, 4 * y + 2, 1, '#c9b8ff')
    for x in range(8): a.box(1 + x, 5 + x // 2, 1, 8, '#8a63e0'); a.box(16 - x, 5 + x // 2, 1, 8, '#5f3fb0')
    o['THREE.JS'] = a
    a = Art(18, 18).disc(8, 8, 8, '#1f9c86'); a.line(10, 3, 5, 9, '#ffffff', 2).line(5, 9, 11, 9, '#ffffff', 1).line(11, 9, 7, 14, '#ffffff', 2); o['FASTAPI'] = a
    a = Art(18, 18)
    for k in range(3):
        for i in range(60): q = i / 60 * math.tau; x, y = 8 * math.cos(q), 3 * math.sin(q); r = k * math.pi / 3; a.dot(8.5 + x * math.cos(r) - y * math.sin(r), 8.5 + x * math.sin(r) + y * math.cos(r), '#35b6d9')
    a.disc(8, 8, 1, '#ffd23f'); o['REACT'] = a
    a = Art(18, 18).box(8, 9, 2, 9, '#6b748e').box(4, 0, 10, 11, '#2f8f5b').box(4, 0, 10, 1, '#57c274').paste(words('GO', '#ffffff'), 5, 3); o['GO'] = a
    a = Art(18, 18).line(5, 3, 5, 14, '#8b93a8', 2).line(12, 5, 12, 8, '#8b93a8', 2).line(12, 8, 6, 11, '#8b93a8', 2); [a.disc(x, y, 2, '#f2683c') for x, y in ((5, 3), (5, 15), (12, 4))]; o['GIT'] = a
    a = Art(18, 18).paste(Art(12, 12).sprite(['...W..W.....', '..W..W......', '...W..W.....', 'wwwwwwww....', 'whhhhhhwww..', 'wwwwwwww.ww.', 'wgwwwwgw..w.', 'wwwwwwww.ww.', 'wggggggwww..', 'wwwwwwww....', '.WWWWWW.....']).around(INKS), 2, 3); o['COFFEE'] = a
    return o


SAYS = {'PYTHON': 'FRIENDLY SNAKE. HATES TABS AND SPACES MIXED', 'TYPESCRIPT': 'TYPESCRIPT SHIELD. BLOCKS MOST UNDEFINEDS', 'JAVASCRIPT': 'JAVASCRIPT SCROLL. POWERFUL, A BIT CURSED',
        'PYTORCH': 'TORCH. KEEPS THE MODELS AND THE LAPTOP WARM', 'THREE.JS': 'ADDS ONE DIMENSION TO ANY PROBLEM', 'FASTAPI': 'LIGHTNING. ANSWERS BEFORE YOU ASK',
        'REACT': 'TINY ATOM. RENDERS TWICE TO BE SURE', 'GO': 'A SIGN. IT SAYS GO. SO I WENT', 'GIT': 'TIME MACHINE. ALSO WHERE THE BLAME IS', 'COFFEE': 'FOUND IN A YELLOW BLOCK. DO NOT LET THE CAT SEE'}


def inventory(night):
    c = LOOK(night); n = len(SAYS); each = 2.4; f = Film(210, 98, n * each); a = Art(210, 98).box(0, 0, 210, 98, c['back']).box(3, 3, 204, 92, c['line']).box(4, 4, 202, 90, c['panel'])
    a.paste(words('INVENTORY', c['text'], font=BIG), 9, 8); w = words('10 OF 10 SLOTS', c['soft']); a.paste(w, 200 - w.w, 10); places = []
    for i, k in enumerate(SAYS):
        x, y = 9 + (i % 5) * 39, 19 + (i // 5) * 29; a.box(x, y, 36, 26, c['line']).box(x + 1, y + 1, 34, 24, c['slot']); places.append((x, y))
    a.box(9, 78, 192, 13, c['slot']); f.put(a)
    sel = Art(40, 30)
    for x, y, w_, h in ((0, 0, 40, 2), (0, 28, 40, 2), (0, 0, 2, 30), (38, 0, 2, 30)): sel.box(x, y, w_, h, c['hot'])
    f.put(sel, lambda t: (lambda i: (places[i][0] - 2, places[i][1] - 2))(int(t / each) % n) if t % .6 < .48 else None)
    for i, (k, pic) in enumerate(icons().items()):
        x, y = places[i]; f.put(pic, lambda t, i=i, x=x, y=y: (x + 9, y + 1 - (abs(math.sin((t - i * each) * 5.2)) * 4 if i * each <= t < (i + 1) * each else 0)))
        t_ = words({'TYPESCRIPT': 'TYPED JS', 'JAVASCRIPT': 'JS'}.get(k, k), c['text']); f.put(t_, (x + (36 - t_.w) // 2, y + 19)); s = words(SAYS[k], c['text']); assert s.w < 188, (k, s.w)
        f.put(s, lambda t, i=i, s=s: (12, 82) if i * each <= t < (i + 1) * each else None)
    f.save(f'inventory-{"dark" if night else "light"}.svg', 'My inventory: ' + ', '.join(SAYS))


ROWS = [('FER, ON FACES IT NEVER SAW', '86%', .86, '#57c274'), ('FER, MY FIRST TRY', '57%', .57, '#f2a428'), ('FINDING HELMETS, OUT OF 1', '0.95', .95, '#5dc8e0'), ('RANDOM NUMBERS A DRIVER STARTS AS', '3,986', 1, '#a78bff'), ('MUGS SAVED FROM THE CAT', '0', 0, '#e2483f')]


def scores(night):
    f = Film(210, 92, 16); case, hi = ('#3b2a6e', '#5b45a0') if night else ('#c24b3c', '#e8735e'); a = Art(210, 92).box(0, 0, 210, 92, case).box(0, 0, 210, 2, hi).box(5, 5, 200, 82, '#07050f').box(6, 6, 198, 80, '#0d0a1c')
    for y in range(6, 86, 2): a.box(6, y, 198, 1, '#100c22')
    f.put(a); h = words('HIGH SCORES', '#ffd23f', font=BIG); f.put(h, lambda t: ((210 - h.w) // 2, 10))
    for i, (name, value, part, col) in enumerate(ROWS):
        y = 23 + i * 12; t0 = .8 + i * 1.1; n_ = words(str(i + 1), col); l = words(name, '#e9e4ff'); v = words(value, col)
        on = lambda q: lambda t, t0=t0, q=q: q if t < .25 or t >= t0 else None  # the first picture is the finished board
        f.put(n_, on((12, y))); f.put(l, on((20, y))); f.put(v, lambda t, t0=t0, v=v, y=y: (198 - v.w, y) if t < .25 or t > t0 + .8 else None)
        f.rect(186, 2, '#241c48', on((12, y + 7)))
        if part: f.rect(186, 2, col, lambda t, t0=t0, part=part, y=y: (12, y + 7, part if t < .25 else max(.001, part * min(1, (t - t0) / .8)), 1) if t < .25 or t >= t0 else None)
    f.put(RUN, lambda t: (-14 + (t - 6.6) * 46, 64) if t > 6.6 and t < 11.6 else None, .4); f.put(DOGRUN, lambda t: (-36 + (t - 6.6) * 46, 77) if 6.6 < t < 12 else None, .25)
    p = words('INSERT COFFEE TO CONTINUE', '#ffffff', INKS); f.put(p, lambda t: ((210 - p.w) // 2, 45) if t > 12.2 and t % .8 < .5 else None)
    f.save(f'scores-{"dark" if night else "light"}.svg', 'High scores. FER on faces it never saw: 86%. My first try: 57%. Finding helmets: 0.95 mAP50. Random numbers a driver starts as: 3,986. Mugs saved from the cat: 0.')


BUTTONS = [('PORTFOLIO', '#57c274', '#2f8f5b'), ('RESUME', '#ffd23f', '#c98a24'), ('EMAIL', '#ff7a6b', '#b8383c'), ('LINKEDIN', '#6fb4ff', '#2f6fc0'), ('INSTAGRAM', '#f08ad0', '#a8468c')]


def button(i, night):
    name, top, side = BUTTONS[i]; f = Film(50, 24, 7.5); t_ = words(name, INKS); down = lambda t: 3 if i * 1.5 + .3 < t < i * 1.5 + .75 else 0
    f.put(Art(50, 24).box(3, 20, 44, 3, INKS).box(2, 9, 46, 12, INKS).box(3, 10, 44, 11, side)); cap = Art(48, 16).box(1, 0, 46, 16, INKS).box(0, 1, 48, 14, INKS).box(1, 1, 46, 14, top).box(2, 1, 44, 1, '#ffffff').paste(t_, (48 - t_.w) // 2, 6)
    f.put(cap, lambda t: (1, 2 + down(t))); f.save(f'button{i + 1}.svg', name.title(), corners=False)


if __name__ == '__main__':
    for night in (True, False): inventory(night); scores(night)
    for i in range(5): button(i, True)
