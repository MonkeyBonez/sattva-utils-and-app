"""Pixel-art App Store video: Arjuna and Krishna on the chariot.

One 480x320 canvas, enlarged 8x with hard edges:
  header  3840x1646 (21:9, product page)     search  2880x1920 (3:2, search results)
Search is not 3840x2560: Apple's own decoder stops partway through H.264 that big (level 6.0).
Apple's safe area for the header is x 137-343, y 119-202 on this canvas: faces and words stay in it.

  python3 pixel.py stills   -> storyboard.png        python3 pixel.py video -> header.mp4, search.mp4
"""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

W, H, S = 480, 320, 8
FPS, STEP = 30, 2            # drawn at 15 pictures a second, each shown twice
INTRO = 2.0                  # logo for a second, then a second melting into the scene
LEN = INTRO + 22.6
BAYER = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]) / 16 + 1/32
BIG = np.tile(BAYER, (H//4, W//4))
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
INK = rgb('01262a')
def ease(t, a, b):
    x = min(1, max(0, (t-a)/(b-a))); return x*x*(3-2*x)
def mix(a, b, k): return tuple(int(round(x+(y-x)*k)) for x, y in zip(a, b))

# ---------- letters ----------
G = {}
def glyphs(src):
    for block in src.strip('\n').split('\n\n'):
        rows = block.split('\n'); G[rows[0]] = [r.replace(' ', '.') for r in rows[1:]]
FONT = {
'A':'.###.|#...#|#...#|#####|#...#|#...#|#...#','D':'####.|#...#|#...#|#...#|#...#|#...#|####.',
'I':'###|.#.|.#.|.#.|.#.|.#.|###','K':'#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#',
'S':'.####|#....|#....|.###.|....#|....#|####.','T':'#####|..#..|..#..|..#..|..#..|..#..|..#..','W':'#...#|#...#|#...#|#.#.#|#.#.#|##.##|#...#',
'a':'|.|.###.|....#|.####|#...#|.####','b':'#...|#...|###.|#..#|#..#|#..#|###.','c':'|.|.###|#...|#...|#...|.###',
'd':'...#|...#|.###|#..#|#..#|#..#|.###','e':'|.|.##.|#..#|####|#...|.###','f':'.##|#..|###|#..|#..|#..|#..',
'g':'|.|.###|#..#|#..#|#..#|.###|...#|.##.','h':'#...|#...|###.|#..#|#..#|#..#|#..#','i':'#|.|#|#|#|#|#',
'j':'..#|...|..#|..#|..#|..#|..#|..#|##.','k':'#...|#...|#..#|#.#.|##..|#.#.|#..#','l':'#|#|#|#|#|#|#',
'm':'|.|####.|#.#.#|#.#.#|#.#.#|#.#.#','n':'|.|###.|#..#|#..#|#..#|#..#','o':'|.|.##.|#..#|#..#|#..#|.##.',
'p':'|.|###.|#..#|#..#|#..#|###.|#...|#...','r':'|.|#.#|##.|#..|#..|#..','s':'|.|.###|#...|.##.|...#|###.',
't':'.#.|.#.|###|.#.|.#.|.#.|.##','u':'|.|#..#|#..#|#..#|#..#|.###','v':'|.|#...#|#...#|#...#|.#.#.|..#..',
'w':'|.|#...#|#.#.#|#.#.#|#.#.#|.#.#.','x':'|.|#..#|#..#|.##.|#..#|#..#','y':'|.|#..#|#..#|#..#|#..#|.###|...#|.##.',
'.':'|.|.|.|.|.|#','!':'#|#|#|#|#|.|#','?':'.###.|#...#|....#|..##.|..#..|.....|..#..',"'":'#|#|.|.|.|.|.',',':'..|..|..|..|..|.#|.#|#.',' ':'...',
}
def cw(c): return max(len(r) for r in FONT[c].split('|'))
def tw(s): return sum(cw(c)+1 for c in s) - 1
def text(d, x, y, s, col, n=999):
    for i, c in enumerate(s):
        if i >= n: break
        for j, r in enumerate(FONT[c].split('|')):
            for k, p in enumerate(r):
                if p == '#': d.point((x+k, y+j), col)
        x += cw(c)+1

# ---------- helpers ----------
def layer(): 
    im = Image.new('RGBA', (W, H), (0,0,0,0)); return im, ImageDraw.Draw(im)
def outline(im, col=INK):
    a = np.array(im); m = a[..., 3] > 0; o = np.zeros_like(m)
    o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]
    o &= ~m; a[o] = (*col, 255); return Image.fromarray(a)
def sprite(d, x, y, art, pal, flip=False):
    rows = art.strip('\n').split('\n'); w = max(map(len, rows))
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c in pal: d.point((x+(w-1-i if flip else i), y+j), pal[c])
def limb(d, pts, w, col, shade=None):
    r = w/2
    def go(pts, r, col):
        for (x0,y0),(x1,y1) in zip(pts, pts[1:]):
            n = max(1, int(max(abs(x1-x0), abs(y1-y0))*2))
            for i in range(n+1):
                x, y = x0+(x1-x0)*i/n, y0+(y1-y0)*i/n
                d.ellipse((round(x-r), round(y-r), round(x+r-1), round(y+r-1)), fill=col)
    if shade: go(pts, r, shade); go([(x, y-1) for x, y in pts], r-.8, col)
    else: go(pts, r, col)

# ---------- background ----------
NIGHT = ['012f33','013e41','1d5459','466b7c','7678a8','a386d3','c9aee6']
DAWN  = ['9d86cc','ac8ada','bb9fe0','ccb7e6','ddcfea','ebe1e8','f6efe2']
HORIZON = 206
yy, xx = np.mgrid[0:H, 0:W]
SUN = dict(x=284, y0=208, y1=168, r=30, grow=0)       # rises right behind Krishna's head
def sky(sun):
    cols = np.array([mix(rgb(a), rgb(b), sun) for a, b in zip(NIGHT, DAWN)])
    v = np.clip((yy-30)/(HORIZON-30), 0, 1)**1.15*(len(cols)-1)
    sy = SUN['y0'] + (SUN['y1']-SUN['y0'])*sun; r = SUN['r'] + 95*SUN['grow']
    dist = np.hypot(xx-SUN['x'], yy-sy)
    v = np.clip(v + np.clip(1-dist/150, 0, 1)*1.3*sun, 0, len(cols)-1)
    i = np.clip(np.floor(v + (BIG-.5)*.9 + .5).astype(int), 0, len(cols)-1)
    out = cols[i].astype(np.uint8)
    out[dist < r+3] = rgb('f6efe2'); out[dist < r] = mix(rgb('fffaf0'), rgb('f6efe2'), min(1, SUN['grow']*2))
    return out
rnd = random.Random(7)
STARS = [(rnd.randrange(W), rnd.randrange(8, 120), rnd.random()) for _ in range(46)]
ARMY = []
for side in (0, 1):
    for row in range(3):
        for i in range(27):
            x = i*7 + rnd.randrange(4) + (row*3)
            ARMY.append((row, x if side == 0 else W-1-x, rnd.randrange(3), rnd.random(), side))
ARMY.sort(key=lambda a: a[0])
GRASS = [(rnd.randrange(W), rnd.randrange(236, 318), rnd.randrange(3)) for _ in range(120)]

def banner(d, x, y, h, t, col, dark, w=16):
    d.line((x, y-h, x, y), INK)
    for i in range(w):
        o = round(math.sin(t*2*math.pi/1.5 - i*.45)*1.6*(i/w))
        hh = round(9*(1-i/w))
        if hh > 0: d.line((x+1+i, y-h+1+o+i//4, x+1+i, y-h+1+o+i//4+hh), dark if (i//3) % 3 == 2 else col)

def background(t, sun):
    im = Image.fromarray(sky(sun)); d = ImageDraw.Draw(im)
    for x, y, p in STARS:
        if p > sun*1.4 and math.sin(t*2*math.pi/3 + p*20) > -.6: d.point((x, y), mix(rgb('f6efe2'), rgb('ac8ada'), sun))
    # clouds drift a whole loop
    for cx, cy, w in ((70, 70, 60), (330, 92, 74), (410, 52, 48), (190, 40, 44)):
        c = mix(rgb('2f6068'), rgb('e6daf0'), sun); c2 = mix(rgb('5b7690'), rgb('f6efe2'), sun)
        cx += round(math.sin(t*2*math.pi/LEN)*4)
        d.rectangle((cx-w//2, cy, cx+w//2, cy+2), c); d.rectangle((cx-w//3, cy-2, cx+w//4, cy-1), c2); d.rectangle((cx-w//4, cy+3, cx+w//2-9, cy+3), c)
    # hills
    for k, (amp, base, n, s) in enumerate(((12, 192, '33616e', '8f93bd'), (7, 200, '1c5257', '6b8fa0'))):
        c = mix(rgb(n), rgb(s), sun)
        for x in range(W):
            y = base - amp*(.5+.5*math.sin(x/37+k*2)) - amp*.4*math.sin(x/15+k)
            y += 9*math.exp(-((x-240)/60)**2)
            d.line((x, round(y), x, HORIZON), c)
    g = [mix(rgb(a), rgb(b), sun) for a, b in (('17595b','7fa8a4'), ('0d4c4f','669490'), ('064145','4f817e'))]
    d.rectangle((0, HORIZON, W, H), g[0])
    a = np.array(im); v = (yy-HORIZON)/(H-HORIZON)*2.6
    idx = np.clip(np.floor(v+BIG).astype(int), 0, 2); m = yy >= HORIZON
    a[m] = np.array(g)[idx[m]]; im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for row, x, kind, p, side in ARMY:
        if 128 < x < 352: continue
        base = 214 + row*9; c = mix(rgb(('0c4347','07383c','022c30')[row]), rgb(('4d7d80','2f676a','164f53')[row]), sun)
        bob = 1 if math.sin(t*2*math.pi/2 + p*6.3) > .7 else 0
        y = base - 15 - row*2 + bob
        d.rectangle((x-2, y+4, x+2, base+4), c); d.rectangle((x-1, y, x+1, y+3), c); d.point((x, y-1), c)
        if kind == 0: d.line((x+3, y-13, x+3, base), c); d.point((x+3, y-14), mix(c, (246,239,226), .6))
        if kind == 1: d.ellipse((x-4, y+6, x+1, y+12), mix(c, rgb('ac8ada'), .3))
    for x, y, h, r in ((24, 222, 62, 0), (66, 226, 74, 0), (108, 224, 56, 0), (372, 224, 58, 1), (412, 226, 76, 1), (454, 222, 60, 1)):
        c = (rgb('f6efe2'), rgb('bfc3c1')) if r == 0 else (rgb('ac8ada'), rgb('7f63b5'))
        c = [mix(mix(q, rgb('013e41'), .35), q, sun) for q in c]; banner(d, x, y, h, t+x*.013, *c)
    for x, y, k in GRASS:
        c = mix(g[2], INK, .22) if k else mix(g[0], (255,235,190), .25)
        d.line((x, y, x+1+k, y), c)
    return im

# ---------- chariot and horses ----------
GO, GD, GL = rgb('ecd9ac'), rgb('b09a72'), rgb('fdf5e7')
def wheel(d, cx, cy, r, rim, dark, spoke, a=0.0):
    d.ellipse((cx-r, cy-r, cx+r, cy+r), rim); d.ellipse((cx-r+1, cy-r+1, cx+r-1, cy+r-1), outline=GL if rim == GO else rim)
    d.ellipse((cx-r+4, cy-r+4, cx+r-4, cy+r-4), dark)
    for i in range(8):
        x, y = math.cos(a+i*math.pi/4)*(r-4), math.sin(a+i*math.pi/4)*(r-4)
        d.line((cx, cy, round(cx+x), round(cy+y)), spoke, 2)
    d.ellipse((cx-4, cy-4, cx+4, cy+4), rim); d.ellipse((cx-1, cy-1, cx+1, cy+1), dark)

def horse(x, y, t, col, sh, mane, ph, cloth=True):
    im, d = layer()
    nod = round(1.2*math.sin(t*2*math.pi/3 + ph)); P = lambda pts, dy=0: [(x+a, y+b+dy) for a, b in pts]
    sw = round(2*math.sin(t*2*math.pi/2.25 + ph))
    d.polygon(P([(4,-44),(-3,-38),(-7+sw,-22),(-5+sw,-12),(-1+sw,-16),(2,-30),(7,-38)]), mane)
    for lx, back in ((12,1),(43,0)):               # far legs
        d.polygon(P([(lx+4,-24),(lx+10,-24),(lx+8,-12),(lx+8,-1),(lx+4,-1),(lx+4,-12)]), sh)
    d.polygon(P([(4,-43),(12,-47),(28,-44),(42,-47),(52,-44),(55,-33),(50,-24),(40,-21),(24,-20),(12,-21),(4,-27),(2,-36)]), col)
    d.polygon(P([(6,-28),(14,-23),(26,-22),(42,-23),(50,-26),(46,-21),(24,-19),(10,-21)]), sh)
    for lx in (5, 45):                             # near legs
        d.polygon(P([(lx-1,-30),(lx+8,-28),(lx+6,-13),(lx+6,-1),(lx+1,-1),(lx+1,-13)]), col)
        d.rectangle((x+lx+1, y-3, x+lx+6, y), rgb('013e41'))
    d.polygon(P([(39,-45),(46,-58),(53,-68),(60,-69),(62,-62),(57,-50),(54,-36),(46,-33)], nod), col)
    d.polygon(P([(52,-68),(60,-71),(66,-66),(73,-56),(74,-52),(70,-49),(66,-51),(60,-57),(54,-59)], nod), col)
    d.polygon(P([(67,-53),(73,-55),(74,-52),(70,-49)], nod), rgb('d9c3dc'))
    d.polygon(P([(54,-69),(56,-76),(59,-70)], nod), col)
    d.polygon(P([(53,-71),(47,-66),(41,-55),(36,-46),(41,-45),(47,-54),(54,-64)], nod), mane)
    d.rectangle((x+62, y-64+nod, x+63, y-63+nod), INK); d.point((x+72, y-54+nod), INK)
    d.line(P([(58,-57),(64,-66)], nod), rgb('1c7f7c')); d.line(P([(63,-55),(69,-60)], nod), rgb('1c7f7c'))   # bridle
    d.line(P([(41,-46),(45,-34),(44,-22)]), GO, 2)                                                           # harness
    if cloth: d.polygon(P([(14,-46),(30,-44),(31,-33),(15,-34)]), rgb('1c7f7c')); d.line(P([(15,-33),(31,-32)]), GO, 2)
    d.polygon(P([(56,-75),(54,-82),(58,-84),(60,-77)], nod), rgb('ac8ada'))
    return outline(im)

def chariot_back(t, sun):
    im, d = layer()
    wheel(d, 232, 222, 19, rgb('93866b'), rgb('012f33'), rgb('93866b'))
    d.rectangle((160, 92, 161, 206), GD); d.point((160, 91), GL); d.rectangle((159, 89, 162, 91), GO)
    d.polygon([(156, 178),(158, 175),(165, 175),(167, 178),(167, 206),(156, 206)], rgb('7f63b5'))
    im = outline(im); d = ImageDraw.Draw(im)
    for i in range(34):                            # Arjuna's flag
        o = round(math.sin(t*2*math.pi/1.5 - i*.3)*2.4*(i/34)); hh = 17 - i//2 if i < 26 else max(0, 17-i//2-(i-26))
        x = 158 - i; y = 94 + o + i//5
        d.line((x, y, x, y+hh), rgb('f6efe2') if i % 9 < 6 else rgb('ac8ada')); d.point((x, y-1), INK); d.point((x, y+hh+1), INK)
    return im
def chariot_front(t):
    im, d = layer()
    d.line((284, 214, 356, 206), GD, 3)
    d.polygon([(152,200),(284,200),(292,190),(294,178),(299,176),(300,190),(292,208),(280,217),(164,217),(154,210)], rgb('ac8ada'))
    d.polygon([(158,211),(286,211),(280,217),(164,217)], rgb('7f63b5'))
    d.line((152,200,284,200), GO, 2); d.line((284,200,292,190), GO, 2); d.line((292,190,295,177), GO, 2); d.ellipse((293,172,299,178), GO); d.point((295,174), GL)
    d.line((164,217,280,217), GO, 2)
    for x in range(166, 282, 12):
        d.point((x, 206), GL); d.point((x-1, 207), GO); d.point((x+1, 207), GO); d.point((x, 208), GO); d.point((x, 207), rgb('fdf5e7'))
    wheel(d, 208, 224, 21, GO, rgb('013e41'), GO)
    return outline(im)

# ---------- people ----------
HEAD_A = """
........gg.......
.......grrg......
...g...grrg...g..
...gg.gGrrGg.gg..
...gggggggggggg..
...GgGrgGGgrGgG..
..hhhhhhhhhhhhh..
..hhhhhhhsssshs..
.hhhhhhsssssssss.
.hhhhhssbbbssbbs.
.hhhdsss1221s121.
.hhhdsss3443s343.
.hhgdssssssssdss.
.hhgddsssssssddss
.hhhhddssssssss..
..hhhhdsss5555s..
...hhhhddsssss...
....hh..dddd.....
"""
HEAD_K = """
.................
.................
.................
...........g.....
..........ggg....
...g...g.ggrgg.g.
...gggggggrrggg..
...GgGrgGGgrGgG..
..hhhhhhhhhhhhh..
..hhhhhhhsssshs..
.hhhhhhsssssysss.
.hhhhhssbbbsybbs.
.hhhdsss1221s121.
.hhhdsss3443s343.
.hhgdssssssssdss.
.hhgddsssssssddss
.hhhhddss6ssss6..
.hhhhhdsss5555s..
..hhhhhddsssss...
..hhhh..dddd.....
"""
A = dict(s=rgb('c98a5e'), d=rgb('a0653f'), h=rgb('1c2126'))
KP = dict(s=rgb('5b9cc4'), d=rgb('35709a'), h=rgb('0b2230'))
def face(base, eyes, mouth):
    p = dict(base, g=GO, G=GD, r=rgb('8f6bc8'), b=base['h'], y=rgb('ffd65a'), q=rgb('1c7f7c'), p=rgb('c9a040'), t=rgb('2b4fa8'), T=rgb('f0d060'))
    w, k, s = (250,246,236), INK, base['s']
    p.update({'1': w, '2': k, '3': w, '4': k})
    if eyes == 'shut': p.update({'1': s, '2': s, '3': base['h'], '4': base['h']})
    if eyes == 'down': p.update({'1': s, '2': s, '3': base['h'], '4': base['h']})
    p['5'] = rgb('4a2038') if mouth else mix(base['d'], INK, .35)
    p['6'] = s if mouth else p['5']
    return p

def arjuna(t, up, talk, blink, bow, pray=None):
    """up: 0 slumped, 1 upright. bow: 0 slipped down, 1 held."""
    im, d = layer(); s, sh = A['s'], A['d']; br = round(.5+.5*math.sin(t*2*math.pi/3))
    hx, hy = 181 + round(5*(1-up)), 153 + round(7*(1-up)) + br*(up > .5)
    cx = 186 + round(3*(1-up)); top = hy+17
    cl, cd = rgb('e9e4f2'), rgb('b3a9cf')
    d.polygon([(168,201),(172,191),(186,187),(204,189),(212,196),(212,202),(168,202)], cl)
    d.polygon([(172,202),(186,196),(206,198),(212,202)], cd); d.line((186,190,206,195), cd); d.line((180,193,200,199), cd)
    d.polygon([(cx-9,top+2),(cx+7,top+1),(cx+9,top+9),(197,192),(177,192),(cx-9,top+10)], s)
    d.polygon([(cx-9,top+2),(cx-4,top+2),(182,192),(177,192),(cx-10,top+9)], sh)
    d.polygon([(cx-9,top+2),(cx-3,top+1),(198,188),(196,192),(190,190)], rgb('1c7f7c'))          # sash
    d.rectangle((177,189,198,191), GO); d.line((cx-4,top+2,cx+6,top+3), GO); d.point((cx+1,top+4), rgb('8f6bc8'))
    im = outline(im); l2, d2 = layer()
    # bow
    if bow < 1:
        a = 1-bow; bx, by = 214 + round(2*a), 176 + round(18*a); ang = -.25 + 1.75*a
    else: bx, by, ang = 214, 176, -.25
    pts = []
    for i in range(41):
        u = (i-20)/20; X, Y = 7*math.cos(u*1.5)-(2 if abs(u) > .85 else 0), 27*u
        pts.append((bx+X*math.cos(ang)-Y*math.sin(ang), by+X*math.sin(ang)+Y*math.cos(ang)))
    d2.line([pts[0], pts[-1]], (240,232,214)); 
    for p, q in zip(pts, pts[1:]): d2.line([p, q], GO, 3)
    d2.line([pts[17], pts[23]], rgb('7f63b5'), 3)
    if pray is not None:                           # bow slung on his back, quiver of arrows
        l2, d2 = layer(); d2.line((172,198,193,160), GO, 3); d2.line((172,198,166,196), GO, 2); d2.line((193,160,199,161), GO, 2); d2.line((166,195,198,162), rgb('fdf5e7'))
        base = outline(l2); base.alpha_composite(im); im = base; l2, d2 = layer()
    im.alpha_composite(outline(l2)); l3, d3 = layer()
    # near arm: resting in the lap, or holding the bow
    sx, sy = cx-4, top+6
    hand = (217, 176) if bow >= 1 else (round(204+13*max(0, bow*1.6-.6)), round(191-15*max(0, bow*1.6-.6)))
    if pray: hand = (208, 183)
    el = (round((sx+hand[0])/2-3), round(max(sy, hand[1])+4 if bow >= .8 else 190))
    limb(d3, [(sx,sy), el, hand], 6, s, sh); d3.rectangle((sx-3, sy+3, sx+2, sy+4), GO)
    if pray:                                       # palms together
        d3.polygon([(205,185),(204,180),(208,171),(211,170),(212,174),(211,184)], s); d3.line((208,182,210,172), sh); d3.line((205,185,210,185), GO)
    else: d3.ellipse((hand[0]-3, hand[1]-3, hand[0]+2, hand[1]+2), s)
    im.alpha_composite(outline(l3)); l4, d4 = layer()
    d4.rectangle((hx+6, hy+16, hx+11, hy+20), sh)
    sprite(d4, hx, hy, HEAD_A, face(A, 'shut' if blink else ('down' if up < .4 else 'open'), talk))
    im.alpha_composite(outline(l4)); return im

def krishna(t, raise_, talk, blink, stand=False, ride=False):
    im, d = layer(); s, sh = KP['s'], KP['d']; br = round(.5+.5*math.sin(t*2*math.pi/3+1.5))
    hx, hy = 254, 150 + br; top = hy+19; cx = 263
    y1, y2, y3 = rgb('f3d88f'), rgb('cda95f'), rgb('fdf5e7')
    if ride:                                       # astride the horse, one leg down its side
        d.polygon([(251,190),(274,189),(289,199),(290,207),(280,209),(252,209)], y1); d.polygon([(252,209),(256,204),(282,205),(280,209)], y2)
        d.line((258,195,280,200), y3); d.polygon([(280,204),(290,204),(286,221),(279,221)], y1); d.line((280,206,279,219), y2)
        d.polygon([(278,220),(287,220),(294,222),(297,218),(297,224),(292,227),(278,226)], rgb('7f63b5'))
    elif stand:
        d.polygon([(253,189),(273,189),(277,204),(277,222),(264,222),(263,206),(261,222),(249,222),(250,204)], y1)
        d.polygon([(268,190),(273,190),(277,204),(277,222),(271,222)], y2); d.line((263,194,263,220), y2); d.line((257,196,254,216), y3); d.polygon([(259,190),(266,190),(264,210),(261,210)], y3)
    else:
        d.polygon([(238,196),(248,189),(264,187),(278,191),(283,202),(238,202)], y1)
        d.polygon([(238,202),(246,198),(264,196),(278,202)], y2); d.line((246,193,264,191), y3); d.line((250,198,272,193), y2)
    d.polygon([(cx-7,top+1),(cx+9,top+2),(cx+10,top+9),(273,192),(253,192),(cx-9,top+9)], s)
    d.polygon([(cx+4,top+2),(cx+9,top+2),(cx+10,top+9),(273,192),(268,192)], sh)
    d.rectangle((252,189,273,191), GO); d.rectangle((258,190,262,195), rgb('8f6bc8'))
    for i in range(11):                            # garland
        a = math.pi*i/10; px, py = cx+round(7*math.cos(a)), top+2+round(13*math.sin(a))
        d.rectangle((px, py, px+1, py+1), (rgb('fdf5e7'), rgb('ac8ada'), rgb('1c7f7c'))[i % 3])
    d.polygon([(cx+5,top+1),(cx+10,top+2),(281,190),(284,200),(279,200)], y1); d.line((cx+9,top+4,281,196), y2)
    im = outline(im)
    if ride:                                       # whip over the shoulder
        lw, dw = layer(); w = [(268,186),(276,172),(283,160),(290,153),(299,151),(307,155),(312,163)]
        dw.line(w[:3], rgb('7f63b5'), 2); dw.line(w[2:], GO); im.alpha_composite(outline(lw))
    l3, d3 = layer(); limb(d3, [(cx+7,top+6),(278,186),(269,186)] if ride else [(cx+7,top+6),(276,188),(281,191)], 6, s, sh); d3.rectangle((cx+5,top+9,cx+10,top+10), GO); im.alpha_composite(outline(l3))
    l3, d3 = layer(); sx, sy = cx-5, top+6
    hand = (round(248-10*raise_), round(192-17*raise_)); el = (round(252-3*raise_), round(189-1*raise_))
    limb(d3, [(sx,sy), el, hand], 6, s, sh); d3.rectangle((sx-3, sy+3, sx+2, sy+4), GO)
    if ride: hand = (round(256-21*raise_), round(195-11*raise_)); el = (250, 190); d3.rectangle((0,0,W,H), (0,0,0,0)); limb(d3, [(sx,sy), el, hand], 6, s, sh); d3.rectangle((sx-3, sy+3, sx+2, sy+4), GO)
    hx2, hy2 = hand
    if ride and raise_ > .5:                       # open hand held out
        pl = mix(s, (255,235,235), .35); d3.polygon([(hx2+2,hy2-3),(hx2-4,hy2-4),(hx2-12,hy2-3),(hx2-12,hy2-2),(hx2-5,hy2+1),(hx2+2,hy2+2)], s)
        d3.line((hx2-11,hy2-3,hx2-1,hy2-3), pl); d3.line((hx2-4,hy2-5,hx2-6,hy2-7), s); d3.line((hx2+2,hy2-3,hx2+2,hy2+2), GO)
        raise_ = -1
    if raise_ > .5:                                # open palm
        pl = mix(s, (255,235,235), .35)
        d3.rectangle((hx2-3, hy2-5, hx2+2, hy2), pl); d3.rectangle((hx2-3, hy2-10, hx2+2, hy2-5), s)
        d3.line((hx2-1,hy2-10,hx2-1,hy2-6), sh); d3.line((hx2+1,hy2-10,hx2+1,hy2-6), sh); d3.point((hx2-3, hy2-10), (0,0,0,0)); d3.line((hx2+3, hy2-3, hx2+4, hy2-5), s)
        d3.line((hx2-3, hy2+2, hx2+2, hy2+2), GO)
    elif raise_ >= 0: d3.ellipse((hx2-3, hy2-3, hx2+2, hy2+2), s)
    im.alpha_composite(outline(l3)); l4, d4 = layer()
    d4.rectangle((hx+5, hy+18, hx+10, hy+22), sh)
    sw = round(.6*math.sin(t*2*math.pi/3)); fx, fy = hx+20+sw, hy+5           # peacock feather
    d4.line((hx+13, hy+11, fx-2, fy+3), rgb('c9a040')); d4.polygon([(fx-4,fy+1),(fx-3,fy-5),(fx+1,fy-9),(fx+5,fy-8),(fx+5,fy-3),(fx+2,fy+3),(fx-2,fy+5)], rgb('1c7f7c'))
    d4.ellipse((fx-2, fy-6, fx+4, fy), rgb('f6efe2')); d4.ellipse((fx-1, fy-5, fx+3, fy-1), rgb('ac8ada')); d4.ellipse((fx, fy-4, fx+2, fy-2), rgb('013e41'))
    sprite(d4, hx, hy, HEAD_K, face(KP, 'shut' if blink else 'open', talk), flip=True)
    im.alpha_composite(outline(l4)); return im

# ---------- the scene ----------
# who, lines, first letter, gone
TALK = [('A', ["I'm so anxious, Krishna."], 1.2, 3.9), ('A', ["What if it all goes wrong?"], 4.1, 6.7),
        ('K', ["Arjuna, do what is", "yours to do."], 7.1, 9.7), ('K', ["Act without attachment", "to the outcome."], 10.0, 13.9),
        ('A', ["Then I'll do my part."], 14.6, 16.9)]
CPS = 21
def bubble(im, who, lines, t0, t1, t):
    if not t0-.15 <= t < t1: return
    d = ImageDraw.Draw(im); w = max(map(tw, lines))+16; h = len(lines)*11+9
    cx = (206 if who == 'A' else 250) - (20 if STAGE == 'driver' and who == 'A' else 0)
    if STAGE == 'painting': cx = 285 if who == 'A' else 200
    if STAGE == 'final': cx = 192 if who == 'A' else 262
    x = max(139, min(341-w, cx-w//2)); y = 145-h + (2 if t < t0 else 0) + {'driver': -5, 'ground': 18, 'painting': -11, 'final': -11 if who == 'A' else 0}.get(STAGE, 0)
    paper, edge = (rgb('fdf7ea'), INK) if who == 'A' else (rgb('eadff8'), INK)
    d.rounded_rectangle((x+1, y+2, x+w+1, y+h+2), 4, fill=mix(INK, rgb('7f63b5'), .3)); d.rounded_rectangle((x, y, x+w, y+h), 4, fill=paper, outline=edge)
    tx = (194 if who == 'A' else 256) + ({'A': -24, 'K': 12}[who] if STAGE == 'driver' else 0)
    if STAGE == 'final': tx = 182 if who == 'A' else 277
    if STAGE == 'painting': tx = 250 if who == 'A' else 204
    for i in range(5): d.line((tx-4+i, y+h+i, tx+4-i, y+h+i), paper); d.point((tx-5+i, y+h+i), edge); d.point((tx+5-i, y+h+i), edge)
    n = int((t-t0)*CPS)
    for i, s in enumerate(lines): text(d, x+(w-tw(s))//2+1, y+6+i*11, s, INK, n); n -= len(s)
def speaking(who, t):
    return any(w == who and a <= t < a+sum(map(len, l))/CPS and int((t-a)*7.5) % 2 == 0 for w, l, a, b in TALK)
STAGE = 'final'
ARJUNA = 5                   # which Arjuna from characters.py, for STAGE 'final'
def flip(im, dx): return move(im.transpose(Image.FLIP_LEFT_RIGHT), dx, 0)
def rider_horse(dx, dy, t, ph, col, sh, mane, sock, cloth):
    im, d = layer(); n = round(1.2*math.sin(t*2*math.pi/3+ph)); 
    up = lambda y: 8 if y < 238 else (4 if y < 246 else 0)                    # long legs: the body sits 8 higher
    hd = lambda x, a: 6 if a and x < 160 else (3 if a and x < 172 else 0)     # head reaches forward
    P = lambda q, a=None: [(x+dx-hd(x, a is not None), y+dy-(8 if a is not None else up(y))+(a or 0)) for x, y in q]
    sw = round(2*math.sin(t*2*math.pi/2.25+ph)); hoof = rgb('013e41'); band = GL
    d.polygon(P([(222,209),(229,212),(234+sw//2,226),(233+sw,244),(229+sw,250),(228+sw,236),(224,222)]), mane)
    def leg(q, k, c):                              # q: outline, k: height where the painted stocking starts
        l, e = layer(); e.polygon(P(q), c); a = np.array(l); m = a[..., 3] > 0; b = yy-dy
        for lo, hi, cc in ((k, 400, sock), (k, k+2, band), (k+4, k+5, band), (max(y for _, y in q)-3, 400, hoof)): a[m & (b >= lo) & (b < hi)] = (*cc, 255)
        im.alpha_composite(Image.fromarray(a))
    leg([(196,230),(206,230),(204,242),(199,254),(193,254),(197,241)], 240, sh)
    leg([(176,230),(185,230),(184,242),(188,254),(182,254),(179,242)], 240, sh)
    d.polygon(P([(152,214),(158,206),(172,208),(196,210),(214,206),(224,211),(228,222),(223,233),(206,235),(184,237),(166,236),(155,230)]), col)
    d.polygon(P([(158,231),(168,233),(186,234),(208,232),(223,228),(222,234),(206,236),(184,238),(166,237)]), sh)
    leg([(208,226),(225,222),(222,236),(219,242),(223,254),(216,254),(212,243),(213,236)], 240, col)
    leg([(163,230),(174,232),(172,242),(171,254),(165,254),(166,242)], 240, col)
    d.polygon(P([(154,226),(163,234),(152,240),(147,238)]), col); d.polygon(P([(147,237),(153,240),(152,247),(147,247)]), sock); d.line(P([(147,238),(152,241)]), band); d.rectangle((146+dx,246+dy,152+dx,249+dy), hoof)
    d.polygon(P([(151,222),(146,206),(148,191),(156,183),(166,186),(173,197),(177,210),(166,230)], n), col)
    d.polygon(P([(155,181),(165,182),(174,191),(181,207),(174,210),(168,198),(159,188)], n), mane)
    d.polygon(P([(159,182),(150,181),(142,190),(133,204),(133,209),(138,212),(145,209),(152,202),(159,197)], n), col)
    d.polygon(P([(133,204),(136,202),(141,209),(138,212),(133,209)], n), rgb('d9c3dc')); d.polygon(P([(149,183),(149,174),(154,181)], n), col); d.polygon(P([(155,182),(157,174),(159,183)], n), col)
    d.rectangle((140+dx,181+dy+n,141+dx,182+dy+n), INK); d.point((129+dx,198+dy+n), INK)
    for q in ([(141,192),(148,203)], [(149,184),(152,201)], [(138,201),(143,209)]): d.line(P(q, n), sock)
    for i in range(9): d.point((149+dx+i*2, 204+dy+n-round(abs(i-3)*.2)+i), GO); d.point((152+dx+i*2, 211+dy+i), sock); d.point((153+dx+i*2, 211+dy+i), GO)
    if cloth:
        d.polygon(P([(174,208),(209,210),(214,235),(170,231)]), GO); d.polygon(P([(176,210),(207,211),(211,232),(173,229)]), rgb('1c7f7c'))
        d.polygon(P([(200,211),(207,211),(211,232),(203,231)]), rgb('f6efe2'))
        for i in range(4): d.ellipse((202+dx+i//2, 204+dy+i*5, 206+dx+i//2, 207+dy+i*5), rgb('7f63b5'))
        for i in range(6):
            for j in range(4):
                x, y = 178+i*4+(j%2)*2, 205+j*5
                if x < 199: d.point((x+dx, y+dy), GL)
    return outline(im)
def carriage_back():
    im, d = layer()
    for x in (252, 331): d.line((x, 160, x, 206), GD)
    d.polygon([(318,206),(318,186),(322,180),(327,183),(331,177),(335,183),(339,182),(340,206)], GO); d.polygon([(321,206),(321,188),(325,184),(331,182),(337,186),(337,206)], rgb('7f63b5'))
    im = outline(im); l, d = layer()               # striped cushion
    d.rounded_rectangle((309, 187, 326, 208), 6, fill=rgb('1c7f7c'))
    for x in (312, 317, 322): d.line((x, 189, x, 208), rgb('f6efe2'))
    im.alpha_composite(outline(l)); return im
def carriage_front(t):
    im, d = layer()
    d.polygon([(210,213),(228,213),(247,223),(338,223),(333,238),(250,238),(236,232),(216,222)], LAV2); d.polygon([(240,234),(336,231),(333,238),(250,238)], rgb('7f63b5')); 
    for x in range(224, 334, 5):
        for y in (219, 224, 229): 
            if im.getpixel((x+(y%2)*2, y))[3] : d.point((x+(y%2)*2, y), GL)
    d.rectangle((246, 204, 340, 223), GO); d.rectangle((249, 208, 337, 219), rgb('013e41'))
    for y in range(208, 220):
        for x in range(249, 338):
            if (x+y) % 4 == 0 or (x-y) % 4 == 0: d.point((x, y), rgb('f6efe2'))
    d.line((246,204,340,204), GL); d.rectangle((264,205,266,222), GD)
    im = outline(im); l, d = layer()
    for x in (246, 265, 339): d.rectangle((x-1, 162, x, 204), GO); d.point((x-1, 170), GL); d.rectangle((x-2, 201, x+1, 203), GD)
    im.alpha_composite(outline(l)); l, d = layer()   # the domed canopy with scalloped arches
    d.ellipse((250, 143, 336, 189), LAV2); a = np.array(l); a[162:] = 0; l = Image.fromarray(a); d = ImageDraw.Draw(l)
    for j, y in enumerate(range(146, 160, 4)):
        for x in range(254+(j%2)*3, 334, 6):
            if l.getpixel((x, y))[3]: d.point((x, y), GL); d.point((x, y+1), rgb('7f63b5'))
    d.polygon([(238,165),(244,158),(250,157),(256,162),(264,166),(264,158),(250,154)], GO); d.polygon([(348,165),(342,158),(336,157),(331,160),(330,166),(336,154)], GO)
    d.ellipse((262, 151, 334, 191), GO); d.ellipse((265, 154, 331, 194), GD); d.ellipse((266, 156, 330, 196), (0,0,0,0)); a = np.array(l); a[167:] = 0
    l = Image.fromarray(a); d = ImageDraw.Draw(l); d.line((292,142,292,144), GO); d.ellipse((290,138,294,142), GO)
    im.alpha_composite(outline(l)); l, d = layer(); wheel(d, 264, 239, 16, GO, rgb('013e41'), GO, .2); im.alpha_composite(outline(l)); l, d = layer(); wheel(d, 312, 236, 19, GO, rgb('013e41'), GO, .2)
    im.alpha_composite(outline(l)); return im
LAV2 = rgb('ac8ada')
def move(im, dx, dy):
    o = Image.new('RGBA', im.size, (0,0,0,0)); o.paste(im, (dx, dy)); return o
def reins(x0, y0, x1, y1):
    im, d = layer()
    for k in (0, 3):
        pts = [(x0+(x1-x0)*i/20, y0+k+(y1-y0)*i/20 + 7*math.sin(math.pi*i/20)) for i in range(21)]
        d.line([(round(x), round(y)+1) for x, y in pts], INK); d.line([(round(x), round(y)) for x, y in pts], GL)
    return im
def shadow(x0, x1, y):
    sh, d = layer(); d.ellipse((x0, y-6, x1, y+6), (*INK, 90)); a = np.array(sh)
    a[..., 3] = np.where((a[..., 3] > 0) & (BIG < .5), 255, 0); return Image.fromarray(a)
def final_cast(ch, t):
    wave = lambda per, ph=0: math.sin(t*2*math.pi/per+ph); calm = 1-ease(t, 16.2, 16.9)
    slip, lift = ease(t, .5, 1.15), ease(t, 13.9, 14.7); up = 1-ease(t, .6, 1.2) + .6*ease(t, 7.2, 7.9) + .4*ease(t, 13.7, 14.3)
    mood = 'low' if .9 < t < 7.6 else ('blink' if min(abs(t-k) for k in (.45, 9.4, 12.2, 13.8, 16.6)) < .08 else 'up')
    return ch.stage(ARJUNA, mood+('+talk' if speaking('A', t) else ''), up=up, hold=1-slip+lift, reach=ease(t, 6.9, 7.4)-ease(t, 13.8, 14.4),
        kmood='nofeather' if t > 17 else ('talk' if speaking('K', t) else 'calm'), br=(int(wave(3) > .2 and calm > .5), int(wave(3, 2) > .2 and calm > .5)),
        sway=(round(2.5*wave(3)), round(2.5*wave(3, 2))), nod=(int(wave(4) > .55 and calm > .5), int(wave(4, 1.8) > .55)))
def scene(t):
    sun = ease(t, 7.2, 13); up = .45*ease(t, 7.0, 7.8)+.55*ease(t, 13.6, 14.4); bow = 1-ease(t, .2, .9) if t < 5 else ease(t, 13.8, 14.8)
    SUN['grow'] = ease(t, 17.1, 18.8) if STAGE == 'final' else 0
    im = background(t, sun).convert('RGBA')
    st = STAGE; kr = ease(t, 7.0, 7.5)-ease(t, 13.7, 14.3); add = im.alpha_composite
    K = krishna(t, kr, speaking('K', t), 5.2 < t % 6 < 5.35, st != 'driver'); A_ = arjuna(t, up, speaking('A', t), 2.9 < t % 4.5 < 3.05, bow)
    far = horse(302, 243, t, rgb('cfc6de'), rgb('a493c6'), rgb('8874b4'), 1.7, False); near = horse(292, 247, t, rgb('fbf7f0'), rgb('cdbfe0'), rgb('b59ddc'), 0)
    if st == 'final':        # carriage pointing right, Krishna in front turning back
        import characters
        add(shadow(134, 336, 258)); add(final_cast(characters, t))
    elif st == 'painting':   # after the painting: Krishna rides in front and turns back, Arjuna sits in a covered carriage
        lift = ease(t, 7.6, 8.4)
        add(shadow(140, 344, 254)); add(rider_horse(-9, -5, t, 1.7, rgb('cfc6de'), rgb('a493c6'), rgb('8874b4'), rgb('7f63b5'), False)); add(carriage_back())
        a_ = arjuna(t, max(up, .3)*1.0 if lift < .5 else 1, speaking('A', t), 2.9 < t % 4.5 < 3.05, 0, lift > .5)
        add(flip(move(a_, 0, 9), 2)); add(carriage_front(t)); add(rider_horse(0, 0, t, 0, rgb('fbf7f0'), rgb('cdbfe0'), rgb('b59ddc'), LAV2, True))
        add(move(flip(krishna(t, kr, speaking('K', t), 5.2 < t % 6 < 5.35, False, True), -28), 0, -5))
        l, d = layer(); d.line((181,185,162,192,137,198), INK, 3); d.line((181,185,162,192,137,198), GL); add(l)
    elif st == 'stand':        # Krishna stands at the front with the reins, Arjuna has sunk down on the floor
        add(shadow(150, 384, 252)); add(move(chariot_back(t, sun), 0, 8)); add(move(far, 6, 6)); add(move(K, 0, 0)); add(move(A_, -4, 11))
        add(move(chariot_front(t), 0, 8)); add(move(near, 6, 6)); add(reins(283, 191, 357, 196))
    elif st == 'driver':     # Krishna low on the driver's ledge, Arjuna above him on the warrior's seat
        add(shadow(126, 390, 246)); add(move(chariot_back(t, sun), -26, 0)); add(move(far, 16, 0))
        l, d = layer(); d.rectangle((140, 190, 188, 200), rgb('7f63b5')); d.rectangle((140, 188, 188, 190), GO); add(outline(l))
        add(move(A_, -26, -12)); l, d = layer(); d.rectangle((254, 213, 298, 218), rgb('7f63b5')); d.line((254, 213, 298, 213), GO, 2); add(outline(l))
        add(move(chariot_front(t), -26, 0)); add(move(K, 14, 12)); add(move(near, 16, 0)); add(reins(297, 204, 367, 189))
    else:                    # both on the ground: Arjuna kneels, Krishna stands before him, chariot behind
        add(shadow(222, 440, 238)); add(move(chariot_back(t, sun), 70, -14)); add(move(far, 70, -14)); add(move(chariot_front(t), 70, -14)); add(move(near, 70, -14))
        add(shadow(160, 224, 239)); add(shadow(238, 290, 240)); add(move(K, 0, 17)); add(move(A_, -2, 36))
    for b in TALK: bubble(im, *b, t)
    im = im.convert('RGB')
    return im if t <= 17 else (outro(im, t) if STAGE == 'final' else ending(im, t))

# ---------- the ending: the sun fills the sky with the icon's cream, then the feather ----------
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(HERE, '../../../../Bhagavad-Gita-Verses-iOS-App/Bhagavad Gita Verses App/Assets.xcassets/AppIcon.appiconset/Sattvic-Fringe-A-Light.png')
CREAM, TEAL, LAV = rgb('f6efe2'), rgb('013e41'), rgb('ac8ada')
def feather(h):
    im = Image.open(ICON).convert('RGB').crop((140, 100, 870, 945)); w = round(h*730/845)
    a = np.array(im).astype(float); full = np.stack([((a-c)**2).sum(2) for c in np.array([CREAM, TEAL, LAV], float)]).argmin(0)
    cover = [np.array(Image.fromarray(np.where(full == i, 255, 0).astype(np.uint8)).resize((w, h), Image.BOX)) for i in range(3)]
    ink = cover[1].astype(int)+cover[2] > 105                              # a little under half keeps thin strokes
    return np.where(ink, np.where(cover[2] > cover[1], 2, 1), 0)
FEATHER = feather(62)
def logo_mask(i):
    m = np.zeros((H, W), bool); h, w = FEATHER.shape; m[117:117+h, 240-w//2:240-w//2+w] = FEATHER == i; return m
def sdf(m):                                        # how far inside (+) or outside (-) each pixel is
    from scipy.ndimage import distance_transform_edt as edt
    return edt(m)-edt(~m)
def outro(im, t):
    """Zoom into Krishna's peacock feather against the sun, then turn it into the app's logo."""
    from characters import Art, spline, C
    p = ease(t, 17.0, 19.0); z = 4.7**p; big, lean = 1.05*z, -.6-.12*p
    F0 = (289.0, 157.0); tx, ty = F0[0]+(240-F0[0])*p, F0[1]+(147-F0[1])*p              # the feather's middle, before and during
    sx = np.clip(np.floor(F0[0]+(np.arange(W)+.5-tx)/z).astype(int), 0, W-1); sy = np.clip(np.floor(F0[1]+(np.arange(H)+.5-ty)/z).astype(int), 0, H-1)
    a = np.array(im)[sy][:, sx]; a[BIG < ease(t, 18.2, 19.1)] = CREAM                     # everything but the feather melts away
    bx, by = tx+(285-F0[0])*z, ty+(164-F0[1])*z
    def R(q): return [(bx-big*(u*math.cos(lean)-v*math.sin(lean)), by+big*(u*math.sin(lean)+v*math.cos(lean))) for u, v in q]
    art = Art(W, H); body = art.mask([spline(R([(0,0),(-3.5,-4),(-4,-9),(0,-14),(4,-9),(3.5,-4)])), R([(-.28,2.6),(.28,2.6),(.45,-1),(-.45,-1)])])
    half = art.mask([spline(R([(0,0),(1,-14),(8,-10),(6,0)]))]) & body; c = R([(0,-8.5)])[0]; disc = lambda r: art.mask(dots=[(c[0], c[1], r*big)])
    k = min(1, max(0, (t-19.1)/2)); green, dark = mix(C['green'], TEAL, k), mix(C['greenD'], TEAL, k)
    g = body.copy(); g[1:] |= body[:-1]; g[:-1] |= body[1:]; g[:, 1:] |= body[:, :-1]; g[:, :-1] |= body[:, 1:]
    if k <= 0:
        a[g] = mix(INK, C['greenD'], p); a[body] = green; a[half] = dark; a[disc(2.7)] = CREAM; a[disc(1.8)] = LAV; a[disc(.8)] = TEAL
    elif k >= 1: a[logo_mask(1)] = TEAL; a[logo_mask(2)] = LAV
    else:
        along = np.clip(((xx-205)+(182-yy))/125, 0, 1)                                  # 0 at the quill, 1 at the tip
        kk = np.clip(k*3.2-(1-along)*2.2, 0, 1); kk = kk*kk*(3-2*kk); near = lambda f: np.clip(f, -5, 5)
        blend = lambda m, q: near(sdf(m))*(1-kk)+near(q)*kk > 0
        teal, lav = blend(g, sdf(logo_mask(1))), blend(disc(1.8), sdf(logo_mask(2))); gap = near(sdf(disc(2.7)))*(1-kk)+near(sdf(logo_mask(2))+1)*kk > 0
        from scipy.ndimage import label
        parts, _ = label(teal, np.ones((3, 3))); size = np.bincount(parts.ravel()); size[0] = 0; teal &= (parts == size.argmax()) | logo_mask(1)      # no stray dots
        a[teal] = green; a[teal & half] = dark; a[gap] = CREAM; a[lav] = LAV; a[sdf(disc(.8)) > 14*k] = TEAL
    k = ease(t, 21.0, 21.6)
    if k > 0:
        l = Image.new('L', (60, 9), 0); text(ImageDraw.Draw(l), 0, 0, 'Sattvic', 255); n = tw('Sattvic')
        l = np.array(l.crop((0, 0, n, 9)).resize((n*2, 18), Image.NEAREST)); x, y = 240-n, 186; a[y:y+18, x:x+n*2][(l > 0) & (BIG[:18, :n*2] < k)] = TEAL
    return Image.fromarray(a)
def ending(im, t):
    a = np.array(im); rad = 30 + 290*ease(t, 17.0, 18.0)**1.5; d = np.hypot(xx-240, yy-174)
    a[d < rad+5] = rgb('fffaf0'); a[d < rad] = CREAM
    k = ease(t, 17.8, 18.9); h, w = FEATHER.shape; x0, y0 = 240-w//2, 117
    ys, xs = np.mgrid[0:h, 0:w]; show = (h-ys)/h*.7 + BIG[:h, :w]*.3 < k      # grows from the quill up
    for i, c in ((1, TEAL), (2, LAV)): 
        m = (FEATHER == i) & show; a[y0:y0+h, x0:x0+w][m] = c
    im = Image.fromarray(a); k = ease(t, 18.6, 19.2)
    if k > 0:
        l = Image.new('L', (60, 9), 0); text(ImageDraw.Draw(l), 0, 0, 'Sattvic', 255); n = tw('Sattvic')
        l = np.array(l.crop((0, 0, n, 9)).resize((n*2, 18), Image.NEAREST)); a = np.array(im); x, y = 240-n, 186
        a[y:y+18, x:x+n*2][(l > 0) & (BIG[:18, :n*2] < k)] = TEAL; im = Image.fromarray(a)
    return im
def frame(T):
    t = T-INTRO                                     # the last picture is the same logo, so the loop has no seam
    if t >= 0: return scene(t)
    logo = np.array(scene(22.6)); k = t+1
    return Image.fromarray(np.where((BIG < k)[..., None], np.array(scene(t)), logo) if k > 0 else logo)
def crop(im, kind):
    big = im.resize((W*S, H*S), Image.NEAREST)
    return big if kind == 'search' else big.crop((0, 457, 3840, 457+1646))

def stills():
    ts = (0.0, 1.5, 2.0, 5.2, 8.0, 10.8, 14.6, 18.0, 20.0, 21.9); sheet = Image.new('RGB', (2*970+10, 5*426+10), (24,20,32))
    for i, t in enumerate(ts): sheet.paste(crop(frame(t), 'header').resize((960, 412), Image.LANCZOS), (10+(i%2)*970, 10+(i//2)*426))
    sheet.save('storyboard.png')
def seats():
    global STAGE
    sheet = Image.new('RGB', (2*834+10, 3*700+10), (24,20,32)); keep = STAGE
    for j, STAGE in enumerate(('stand', 'driver', 'ground')):
        for i, t in enumerate((6.0, 12.6)): sheet.paste(scene(t).crop((137, 90, 343, 263)).resize((824, 692), Image.NEAREST), (10+i*834, 10+j*700))
    
        l = Image.new('RGB', (13, 15), CREAM); ld = ImageDraw.Draw(l); ld.rectangle((0,0,12,14), outline=INK)
        for y, row in enumerate(('..#..|.##..|..#..|..#..|..#..|..#..|.###.', '.###.|#...#|....#|..##.|.#...|#....|#####', '.###.|#...#|....#|..##.|....#|#...#|.###.')[j].split('|')):
            for x, c in enumerate(row):
                if c == '#': ld.point((4+x, 4+y), INK)
        sheet.paste(l.resize((65, 75), Image.NEAREST), (18, 18+j*700))
    sheet.save('seating-ideas.png'); STAGE = keep
def painting():
    global STAGE
    keep, STAGE = STAGE, 'painting'; sheet = Image.new('RGB', (1940, 2*832+30), (24,20,32))
    for i, t in enumerate((6.0, 12.6)): sheet.paste(scene(t).crop((0, 57, 480, 263)).resize((1920, 824), Image.NEAREST), (10, 10+i*834))
    sheet.save('painting-idea.png'); STAGE = keep
def choices():
    from characters import LOOK, C
    from PIL import ImageFont
    global STAGE, ARJUNA
    keep, STAGE = (STAGE, ARJUNA), 'final'; Z = 4; w, h = 214*Z, 186*Z; sheet = Image.new('RGB', (2*w+30, 4*(h+70)+10), CREAM); d = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(os.path.join(HERE, '../../../../Bhagavad-Gita-Verses-iOS-App/Shared/Resources/Fonts/EB_Garamond/EBGaramond-VariableFont_wght.ttf'), 48)
    for j, (ARJUNA, name) in enumerate(((2, 'Prince'), (5, 'Simple band'), (7, 'Crown and armor'), (8, 'Simple band and armor'))):
        d.text((14, 6+j*(h+70)), name, TEAL, font)
        for i, t in enumerate((6.0, 12.6)): sheet.paste(scene(t).crop((130, 77, 344, 263)).resize((w, h), Image.NEAREST), (10+i*(w+10), 68+j*(h+70)))
        crop(scene(12.6), 'header').resize((1920, 823), Image.LANCZOS).save(f'final-{ARJUNA}.png')
    sheet.save('arjuna-in-scene.png'); STAGE, ARJUNA = keep
def raw(i): return frame(i/FPS).tobytes()
def video():
    procs = {}
    for k, h in (('header', 1646), ('search', 2560)):
        procs[k] = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
          '-vf', ('scale=3840:2560:flags=neighbor,crop=3840:1646:0:457' if k == 'header' else 'scale=2880:1920:flags=neighbor') + ',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
          '-c:v','libx264','-preset','fast','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart', k+'.mp4'], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(6) as pool:
        for b in pool.imap(raw, range(0, int(LEN*FPS), STEP), chunksize=4):
            for p in procs.values():
                for _ in range(STEP): p.stdin.write(b)
    for p in procs.values(): p.stdin.close(); p.wait()
if __name__ == '__main__': {'stills': stills, 'seats': seats, 'painting': painting, 'choices': choices, 'video': video}[sys.argv[1]]()
