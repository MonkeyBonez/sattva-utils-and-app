"""Three pixel-art designs (A, B, C) for Krishna, Arjuna and the horses, facing the way the final scene does:
the chariot points right, Krishna rides in front and turns back to the left.   python3 characters.py -> character-designs.png
Shapes are planned at 8x and snapped to whole pixels, so curves are smooth but every pixel is a flat color."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Q = 8
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
C = {k: rgb(v) for k, v in dict(ink='01262a', cream='f6efe2', white='fdf8ee', teal='013e41', green='1c7f7c', greenD='12595a', lav='ac8ada', lavD='7f63b5', lavL='cbb5ec',
    gold='ecd0 92'.replace(' ', ''), goldD='b8925a', goldL='fdf0c8', yel='f3d27a', yelD='cf9f4c', yelL='fbe9b4', kr='5b9cc4', krD='3a78a4', krL='86bfdd', ar='c98a5e', arD='a0653f', arL='e0a97c',
    hairK='0b2230', hairA='1f1a22', hairL='2f4a5c', hs='cdbfe0', red='a8505e').items()}
def spline(p, closed=True, n=10):
    P = [np.array(q[:2], float) for q in p]; N = len(P); out = []
    for i in range(N if closed else N-1):
        a, b, c, d = (P[(i-1) % N], P[i], P[(i+1) % N], P[(i+2) % N]) if closed else (P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, N-1)])
        for k in range(n):
            t = k/n; out.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)))
    return out if closed else out+[tuple(P[-1])]
class Art:
    def __init__(s, w, h): s.w, s.h = w, h; s.a = np.zeros((h, w, 4), np.uint8); s.m = None; s.f = 1; s.ox = s.oy = 0
    def at(s, x, y, f=1): s.ox, s.oy, s.f = x, y, f; return s
    def T(s, p): return [(s.ox+s.f*q[0], s.oy+q[1]) for q in p]
    def mask(s, polys=(), dots=()):
        X = [x for p in polys for x, _ in p]+[x+k*r for x, _, r in dots for k in (-1, 1)]; Y = [y for p in polys for _, y in p]+[y+k*r for _, y, r in dots for k in (-1, 1)]
        out = np.zeros((s.h, s.w), bool); x0, y0 = max(0, int(min(X))-2), max(0, int(min(Y))-2); x1, y1 = min(s.w, int(max(X))+3), min(s.h, int(max(Y))+3)
        if x1 <= x0 or y1 <= y0: return out
        im = Image.new('L', ((x1-x0)*Q, (y1-y0)*Q)); d = ImageDraw.Draw(im)
        for p in polys: d.polygon([((x-x0)*Q, (y-y0)*Q) for x, y in p], fill=255)
        for x, y, r in dots: d.ellipse(((x-r-x0)*Q, (y-r-y0)*Q, (x+r-x0)*Q, (y+r-y0)*Q), fill=255)
        out[y0:y1, x0:x1] = np.array(im.resize((x1-x0, y1-y0), Image.BOX)) > 122
        return out
    def put(s, m, col, ol=None):
        if ol:
            g = np.zeros_like(m); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
            s.a[g & ~m] = (*C[ol], 255)
        s.a[m] = (*C[col], 255); s.m = m; return s
    def blob(s, p, col, ol='ink', sm=True): return s.put(s.mask([spline(s.T(p)) if sm else s.T(p)]), col, ol)
    def shade(s, p, col, sm=True):                # paints only inside the last shape
        s.a[s.mask([spline(s.T(p)) if sm else s.T(p)]) & s.m] = (*C[col], 255); return s
    def limb(s, p, col, ol='ink'):                # points are x, y, thickness
        q = s.T(p); W = [r[2] for r in p]; k = max(10, int(max(math.dist(u[:2], v[:2]) for u, v in zip(q, q[1:]))*2)); c = spline(q, False, k); n = (len(c)-1)/(len(p)-1)
        return s.put(s.mask(dots=[(x, y, float(np.interp(i/n, range(len(W)), W))/2) for i, (x, y) in enumerate(c)]), col, ol)
    def line(s, p, col, w=1, sm=True):
        c = spline(s.T(p), False, 16) if sm else s.T(p)
        for (x0, y0), (x1, y1) in zip(c, c[1:]):
            n = int(max(abs(x1-x0), abs(y1-y0))*2)+1
            for i in range(n+1):
                x, y = int(math.floor(x0+(x1-x0)*i/n)), int(math.floor(y0+(y1-y0)*i/n))
                s.a[max(y,0):y+w, max(x,0):x+w] = (*C[col], 255)
        return s
    def px(s, pts, col):
        for x, y in pts:
            X, Y = int(math.floor(s.ox+s.f*x-(1 if s.f < 0 else 0))), int(s.oy+y)
            if 0 <= X < s.w and 0 <= Y < s.h: s.a[Y, X] = (*C[col], 255)
        return s
    def box(s, x0, y0, x1, y1, col): return s.px([(x, y) for x in range(x0, x1+1) for y in range(y0, y1+1)], col)

# ---------- heads: neck base at (0,0), facing +x, flipped with f ----------
def feather(a, x, y, big=1.0, lean=-.35):
    ax, ay, f = a.ox, a.oy, a.f
    def R(p): return [(x+big*(u*math.cos(lean)-v*math.sin(lean)), y+big*(u*math.sin(lean)+v*math.cos(lean))) for u, v in p]
    a.line(R([(0,2),(0,-3)]), 'goldD'); a.blob(R([(0,0),(-3.5,-4),(-4,-9),(0,-14),(4,-9),(3.5,-4)]), 'green'); a.shade(R([(0,0),(1,-14),(8,-10),(6,0)]), 'greenD')
    c = R([(0,-8.5)])[0]; a.put(a.mask(dots=[(ax+f*c[0], ay+c[1], 2.7*big)]), 'cream'); a.put(a.mask(dots=[(ax+f*c[0], ay+c[1], 1.8*big)]), 'lav'); a.put(a.mask(dots=[(ax+f*c[0], ay+c[1], .8*big)]), 'teal')
def head_a(a, who, mood):                          # A: like the painting, a clean side profile
    s, sd, h = ('kr','krD','hairK') if who == 'K' else ('ar','arD','hairA')
    a.blob([(-4,1),(-8,-1),(-9,-8),(-7,-15),(0,-17),(3,-12),(0,-4)], h)
    a.limb([(0,2,6),(0,-3,6)], sd)
    a.blob([(-3,-3),(-3,-9),(-1,-15),(5,-16),(7,-13),(7,-10.5),(10,-7.5),(7.6,-6.3),(8.2,-4.6),(7.2,-3.4),(7,-1),(4,0),(0,-1)], s, sm=False)
    a.shade([(-4,-4),(2,-4),(7,-1.5),(6,2),(-4,2)], sd)
    a.blob([(-3,-3),(-5,-9),(-4,-16),(5,-17),(4,-14),(0,-12),(-1,-7)], h, None)
    if mood == 'low': a.line([(3,-9),(6,-8.4)], 'ink', sm=False); a.line([(3,-12),(6,-13)], 'ink', sm=False); a.px([(6,-4),(7,-4)], sd)
    else: a.px([(2,-10),(3,-10),(3,-9),(6,-10),(6,-9)], 'white'); a.px([(4,-10),(5,-10),(4,-9),(5,-9),(1,-10),(2,-11),(3,-11),(4,-11),(5,-11),(6,-11)], 'ink'); a.line([(2,-13),(6,-14)], 'ink', sm=False); a.px([(6,-4),(7,-4),(5,-5)], sd)
    a.px([(-1,-6),(-1,-5)], 'goldL'); a.px([(-1,-4)], 'gold')
    if who == 'K':
        a.px([(7,-13),(7,-12)], 'goldL')
        feather(a, -3, -22, .95, -.45)
        a.blob([(-7,-15),(7,-16),(9,-22),(5,-20),(2,-27),(-2,-20),(-6,-22)], 'gold', sm=False); a.shade([(-8,-14),(-8,-24),(-3,-22),(-3,-14)], 'goldD', False); a.line([(-6,-16),(6,-17)], 'goldL', sm=False); a.px([(1,-20),(2,-20),(1,-19),(2,-19)], 'lavD')
    else:                                          # pointed helmet with a mail curtain, moustache
        a.blob([(-7,-13),(-9,-6),(-7,0),(-3,1),(-3,-7),(-2,-13)], 'hs'); a.px([(-7,-10),(-5,-9),(-7,-7),(-5,-6),(-6,-4),(-5,-2),(-4,-11)], 'lavD')
        a.blob([(-7,-13),(7,-15),(6,-20),(1,-25),(-5,-20)], 'gold'); a.shade([(-8,-12),(-8,-24),(-1,-24),(-3,-12)], 'goldD'); a.line([(-6,-14),(7,-15.5)], 'cream', sm=False); a.line([(0,-25),(-2,-29),(-6,-31)], 'lavD', 2)
        a.px([(5,-5),(6,-5),(7,-5),(4,-5),(3,-6)], 'hairA')
def head_b(a, who, mood):                          # B: storybook, big head and big eyes
    s, sd, sl, h = ('kr','krD','krL','hairK') if who == 'K' else ('ar','arD','arL','hairA')
    a.blob([(-10,-3),(-13,-10),(-10,-20),(0,-24),(9,-20),(10,-11),(5,-2),(-5,0)], h)
    a.limb([(0,3,6),(0,-2,6)], sd)
    a.blob([(-7,-7),(-6,-15),(2,-18),(10,-14),(11,-8),(8,-2),(3,0),(-3,-1)], s); a.shade([(-8,-5),(0,-2),(6,-1),(8,3),(-8,3)], sd)
    a.blob([(-8,-6),(-9,-14),(-3,-21),(6,-20),(11,-14),(7,-15),(2,-14),(-3,-14),(-6,-10)], h, None); a.line([(-6,-17),(0,-20)], 'hairL')
    for x in (1, 7):
        if mood == 'low': a.px([(x,-8),(x+1,-7),(x+2,-8)], 'ink'); a.px([(x,-12) if x > 3 else (x+2,-12), (x+1,-12)], h); 
        else: a.box(x, -11, x+1, -7, 'ink'); a.px([(x+1,-11)], 'white'); a.px([(x,-7)], 'lav'); a.px([(x,-13),(x+1,-13)], h)
    a.px([(0,-5),(1,-5),(9,-5)], 'lav' if who == 'K' else 'red')
    a.px([(4,-3),(5,-3),(6,-3)] if mood != 'low' else [(4,-3),(5,-4),(6,-3)], 'ink')
    if mood != 'low': a.px([(3,-4),(7,-4)], 'ink')
    a.px([(-7,-6),(-7,-5)], 'goldL')
    if who == 'K':
        a.px([(5,-14),(5,-13),(5,-12)], 'goldL'); feather(a, -5, -20, 1.15, -.4)
        a.blob([(-9,-17),(9,-19),(11,-24),(6,-22),(2,-28),(-2,-22),(-8,-24)], 'gold', sm=False); a.shade([(-10,-16),(-10,-27),(-4,-25),(-4,-16)], 'goldD', False); a.line([(-9,-19),(8,-21)], 'goldL', sm=False); a.px([(2,-21),(3,-21),(2,-20),(3,-20)], 'lavD')
    else:
        a.blob([(-9,-18),(9,-19),(11,-26),(6,-23),(2,-29),(-2,-23),(-8,-25)], 'gold', sm=False); a.shade([(-10,-17),(-10,-27),(-4,-25),(-4,-17)], 'goldD', False); a.px([(1,-22),(2,-22),(1,-21),(2,-21)], 'green'); a.line([(-8,-19),(8,-20)], 'goldL', sm=False)
def head_c(a, who, mood):                          # C: calm and simple, closed eyes, hair tied up
    s, sd, h = ('kr','krD','hairK') if who == 'K' else ('ar','arD','hairA')
    if who == 'K': a.blob([(-3,2),(-9,4),(-10,-6),(-6,-15),(1,-17),(2,-8),(0,0)], h)
    a.limb([(0,3,4.6),(0,-2,4.6)], sd)
    a.blob([(-5,-7),(-4,-13),(1,-15.5),(6,-13),(7,-8),(5.5,-2.5),(2.5,0),(-1,-1),(-4,-3.5)], s); a.shade([(-6,-3),(-1,-4),(1,-1),(3,2),(-6,2)], sd)
    a.blob([(-6,-5),(-7,-12),(-2,-17),(5,-16),(6.6,-12),(3,-13),(-2,-11.5),(-4,-8)], h, None)
    for x in ((1, 5) if True else ()):
        y = -7
        a.px([(x,y),(x+1,y)] + ([(x+2,y),(x-1,y-1)] if x == 1 else []), 'ink')
    a.px([(3,-3),(4,-3)], sd)
    if mood == 'talk': a.px([(3,-3),(4,-3),(3,-2),(4,-2)], 'ink')
    if mood == 'low': a.px([(1,-9),(2,-10),(5,-10),(6,-9)], h)
    if who == 'K':
        a.px([(4,-11),(4,-10)], 'goldL'); a.put(a.mask(dots=[(a.ox-a.f*1, a.oy-19, 3.6)]), h, 'ink'); mood != 'nofeather' and feather(a, -4, -19, 1.05, -.6)
        for i, x in enumerate(range(-6, 7, 2)): a.px([(x, -13-(1 if -4 < x < 5 else 0))], 'white')
    else:
        a.put(a.mask(dots=[(a.ox-a.f*3, a.oy-19, 3.4)]), h, 'ink'); a.px([(-4,-17),(-3,-17),(-2,-17)], 'gold')
        a.line([(-6,-12),(0,-14),(6,-13)], 'green', 2); a.line([(-6,-11),(-10,-8),(-12,-3)], 'green', 2)
HEAD = dict(A=head_a, B=head_b, C=head_c)

# ---------- horses: facing right, ground at y=0, withers about 50 up ----------
def horse_back(a, st, sway=0):
    j = {'A': 0, 'B': 1, 'C': 2}[st]
    a.blob([[(8,-52),(2,-50),(-4,-38),(-4,-22),(0,-12),(3,-20),(5,-34),(11,-46)], [(8,-42),(1,-42),(-5,-32),(-3,-18),(3,-14),(4,-24),(10,-34)], [(9,-52),(0,-56),(-8,-46),(-6+sway*.5,-30),(-12+sway,-16),(0+sway,-22),(2+sway*.4,-36),(10,-46)]][j], 'lav' if st != 'B' else 'lavL')
    if st == 'C': a.line([(7,-51),(0,-52),(-4,-42),(-4+sway*.5,-30),(-8+sway,-19)], 'lavL'); a.line([(8,-48),(2,-46),(-1+sway*.3,-36),(-3+sway*.7,-26)], 'lavD')
def hoof(a, x, y, w, f=0): a.blob([(x-w/2+f,y-4),(x+w/2-.5+f,y-4),(x+w/2+1+f,y),(x-w/2+f,y)], 'teal', sm=False)
def leg(a, pts, col, sock):
    a.limb(pts, col); m = a.m; ys = np.arange(a.h)[:, None]; k = a.oy+pts[-1][1]
    if sock: a.a[m & (ys > k-15)] = (*C[sock], 255); a.a[m & ((ys == int(k-15)) | (ys == int(k-12)))] = (*C['goldL'], 255)
    hoof(a, pts[-1][0]+.5, pts[-1][1]+4, pts[-1][2]+1)
def horse(a, st, near=True, cloth=True, sway=0, nod=0):
    col, sh = ('white', 'hs') if near else ('hs', 'lav')
    if st == 'B':                                  # small sturdy pony
        horse_back(a, st)
        leg(a, [(20,-22,10),(22,-12,7),(22,-4,6)], 'hs', None); leg(a, [(46,-22,9),(44,-12,7),(43,-4,6)], 'hs', None)
        a.blob([(6,-34),(10,-42),(22,-43),(36,-43),(50,-44),(58,-34),(56,-22),(46,-17),(28,-16),(12,-18),(6,-24)], col); a.shade([(4,-20),(20,-19),(46,-20),(60,-26),(58,-10),(6,-10)], sh)
        leg(a, [(13,-28,15),(12,-15,8),(12,-4,6.5)], col, None); leg(a, [(51,-28,14),(53,-15,7.5),(53,-4,6.5)], col, None)
        a.blob([(42,-40),(46,-54),(54,-64),(66,-62),(66,-50),(60,-38),(52,-32)], col, None)
        a.blob([(50,-62),(53,-69),(62,-71),(70,-65),(78,-58),(80,-51),(74,-47),(66,-49),(58,-51)], col); a.shade([(72,-60),(84,-56),(82,-44),(70,-46)], 'hs'); 
        a.blob([(42,-41),(46,-54),(54,-64),(65,-62),(62,-50),(58,-38),(50,-34)], col, None); a.line([(65,-49),(61,-40),(58,-33)], 'ink')
        a.blob([(55,-68),(54,-76),(60,-71)], col); a.shade([(56,-70),(56,-74),(58,-71)], 'lavL')
        a.blob([(62,-72),(56,-76),(48,-70),(43,-58),(39,-46),(44,-42),(49,-50),(54,-60),(60,-66),(66,-66)], 'lavL'); a.line([(56,-73),(49,-64),(45,-54)], 'lav')
        a.blob([(57,-69),(56,-79),(64,-72)], col, sm=False); a.px([(58,-73),(59,-72),(58,-72)], 'lavD')
        a.box(66,-63,68,-59,'ink'); a.px([(68,-63),(67,-63)], 'white'); a.px([(77,-53)], 'lavD'); a.px([(74,-49),(75,-49)], 'lavD'); a.px([(70,-55),(71,-55)], 'lavL')
        a.line([(72,-64),(69,-50)], 'green')
        if cloth: a.blob([(20,-44),(42,-44),(43,-26),(38,-24),(24,-24),(19,-26)], 'green'); a.line([(19,-27),(25,-25),(38,-25),(43,-27)], 'gold', 2); a.px([(24,-31),(29,-31),(34,-31),(39,-31),(26,-36),(37,-36)], 'goldL')
        return a
    slim = st == 'C'; k = .85 if slim else 1
    horse_back(a, st, sway)
    leg(a, [(20,-30,12*k),(22,-22,8*k),(18,-15,5*k),(20,-4,4*k)], 'hs', 'lavD' if not slim else None)
    fore = [(52,-28,9*k),(63,-24,6*k),(66,-19,5*k),(61,-11,4*k)]
    leg(a, fore, 'hs', 'lavD' if not slim else None)
    a.blob([(6,-40),(8,-49),(17,-52),(30,-49),(44,-51),(56,-48),(61,-38),(57,-28),(46,-25),(34,-23 if not slim else -27),(22,-26 if not slim else -29),(11,-28)], col); a.shade([(6,-28),(20,-30),(34,-28),(45,-27),(50,-24),(50,-18),(8,-18)], sh)
    leg(a, [(13,-36,17*k),(15,-26,11*k),(9,-16,5.5*k),(12,-4,4*k)], col, 'lav' if not slim else None)
    leg(a, [(54,-36,12*k),(55,-26,7*k),(55,-16,5.5*k),(55,-4,4*k)], col, 'lav' if not slim else None)
    a.blob([(15,-44),(30,-46),(46,-46),(54,-42),(48,-32),(30,-32),(18,-34)], col, None)
    neck = [(42,-49),(47,-60),(54,-70),(63,-76),(70,-70),(66,-58),(62,-44),(54,-36)] if not slim else [(42,-49),(44,-62),(50,-75),(61,-82),(69,-76),(65,-64),(62,-46),(54,-36)]
    a.blob(neck, col); a.blob([(40,-46),(46,-50),(56,-46),(58,-38),(48,-34)], col, None); a.shade([(66,-70),(62,-58),(61,-47),(67,-47),(72,-60)], sh)
    d = (0 if not slim else -6)+nod
    a.blob([(59,-77+d),(66,-77+d),(72,-71+d),(79,-62+d),(81,-56+d),(78,-52+d),(73,-54+d),(67,-60+d),(61,-65+d)], col, sm=not True)
    a.shade([(62,-62+d),(70,-61+d),(76,-55+d),(72,-50+d),(60,-58+d)], sh); a.shade([(77,-60+d),(83,-60+d),(82,-50+d),(75,-52+d)], 'hs')
    if slim: a.blob([(59,-77+d),(57,-83+d),(61,-87+d),(62,-83+d),(64,-78+d)], col); 
    else: a.blob([(60,-76),(60,-84),(64,-77)], col, sm=False)
    if slim:                                       # mane drawn like the plumes of the icon's feather
        for i, q in enumerate(([(62,-83),(54,-84),(46,-76),(38,-74),(46,-70),(54,-77)], [(54,-79),(46,-74),(41,-64),(32,-62),(42,-57),(49,-67)], [(48,-70),(43,-62),(39,-54),(31,-51),(41,-47),(46,-56)])): a.blob(q, 'lav'); a.line([q[1], q[2], q[3]], 'lavL')
        a.blob([(63,-82),(70,-80),(72,-74),(67,-77)], 'lav')
    else: a.blob([(64,-79),(57,-77),(49,-68),(43,-56),(39,-49),(45,-48),(50,-58),(57,-68),(63,-73),(68,-73)], 'lav'); a.line([(58,-75),(50,-65),(44,-53)], 'lavD'); a.line([(61,-74),(53,-65),(48,-55)], 'lavL')
    a.box(69,-69+d,70,-68+d,'ink'); a.px([(68,-69+d)], 'ink'); a.px([(79,-57+d)], 'lavD'); a.line([(75,-54+d),(77,-55+d)], 'lavD')
    rein = 'green' if near else 'greenD'
    a.line([(75,-65+d),(72,-56+d)], rein, sm=False); a.line([(65,-76+d),(64,-62+d)], rein, sm=False); a.line([(64,-66+d),(73,-59+d)], rein, sm=False)
    a.line([(49,-51),(56,-42),(60,-38)], 'gold'); 
    if not slim: a.line([(46,-50),(53,-39),(59,-32)], 'gold'); a.px([(49,-46),(51,-43),(54,-40),(57,-37)], 'lavD')
    if cloth:
        if slim: a.blob([(20,-51),(42,-50),(44,-34),(31,-28),(18,-35)], 'teal', sm=False); a.line([(18,-36),(31,-30),(44,-35)], 'lav', 2, False)
        else:
            a.blob([(17,-52),(43,-50),(45,-31),(15,-31)], 'green', sm=False); a.line([(15,-33),(45,-33)], 'gold', 2, False); a.line([(17,-50),(15,-34)], 'gold', 2, False)
            for i in range(3): a.box(19, -47+i*5, 21, -45+i*5, 'lav')
            a.px([(x, y) for x in range(25, 43, 4) for y in (-46, -42, -38)], 'goldL')
    return a

# ---------- Krishna riding: hips at (0,0), horse points +x, he turns back to -x ----------
def krishna(a, st, reach=1.0, mood='calm', br=0):
    X, Y = a.ox, a.oy; big = st == 'B'; n = {'A': -25, 'B': -19, 'C': -26}[st]-br
    # shawl blowing behind him, then the leg astride: thigh forward and down, shin straight, toes to the front
    if st != 'B': a.blob([(5,n+6),(12,n+12),(13,-6),(17,2),(10,4),(6,-6),(3,n+14)], 'yel' if st == 'A' else 'lav'); a.shade([(9,n+8),(16,-8),(18,4),(12,4)], 'yelD' if st == 'A' else 'lavD')
    if big: a.limb([(1,-2,11),(9,5,9),(9,12,7)], 'yel'); a.shade([(-3,4),(6,8),(5,15),(-6,10)], 'yelD'); a.limb([(9,15,4.5),(9,18,4.5)], 'kr'); a.blob([(7,18),(12,18),(17,20),(16,22),(7,22)], 'lavD')
    else:
        a.limb([(0,-2,12),(11,6,9.5),(11,14,7.5),(9,20,7)], 'yel'); a.shade([(-6,2),(5,7),(7,16),(5,24),(-8,12)], 'yelD'); a.line([(1,-5),(11,2)], 'yelL'); a.line([(12,8),(12,18)], 'yelL')
        a.line([(6,21),(13,22)], 'gold', 2, False); a.limb([(9,25,4),(9,28,4)], 'kr'); a.blob([(7,28),(12,28),(18,30),(18,32),(7,32)], 'lavD'); a.px([(18,28),(19,29)], 'lavD')
    a.blob([(-7,-6),(6,-7),(8,0),(2,4),(-7,3)], 'yel'); a.shade([(-8,0),(4,1),(8,5),(-8,6)], 'yelD')
    sw = {'A': 9, 'B': 6.5, 'C': 7}[st]
    # arm to the front, holding the reins
    a.limb([(sw-2,n+5,5.5),(sw+4,n+13,4.5),(sw+9,n+14,4)], 'kr' if False else 'krD'); a.put(a.mask(dots=[(X+sw+10, Y+n+14, 2.4)]), 'kr', 'ink')
    a.blob([(-sw,n+4),(-3,n+1),(3,n+1),(sw,n+4),(6,-10),(5,-4),(-6,-4),(-6,-10)] if not big else [(-sw,n+4),(0,n+1),(sw,n+4),(7,-4),(-7,-4)], 'kr'); a.shade([(3,n+2),(11,n+3),(8,0),(3,-2),(4,-12)], 'krD')
    a.line([(-6,-6),(6,-6)], 'gold', 2, False); a.px([(0,-5),(1,-5),(0,-4),(1,-4)], 'lavD')
    if st == 'A':
        a.line([(-5,n+4),(-4,n+12),(1,-9),(5,n+11),(5,n+4)], 'white'); a.px([(-4,n+9),(-2,n+14),(3,n+14),(5,n+8)], 'lav')
        a.line([(6,n+4),(0,n+10),(-6,-7)], 'yel', 2)
    if st == 'B': a.line([(-4,n+4),(0,n+9),(4,n+4)], 'white'); a.px([(-1,n+9),(0,n+9),(0,n+10),(-1,n+10)], 'lav')
    if st == 'C': a.line([(-3,n+3),(0,n+7),(3,n+3)], 'gold'); a.line([(6,n+3),(1,n+12),(-6,-6)], 'lav', 2)
    # open hand held out to Arjuna
    hx, hy = -sw-13+(sw+6)*(1-reach), n+8+(-6-n-8)*(1-reach); hx, hy = round(hx), round(hy)
    a.limb([(-sw+1.5,n+5,5.5),(-sw-3-1.5*(1-reach),n+12+2*(1-reach),4.8),(hx+3,hy+1,3.6)], 'kr'); reach > .6 and a.shade([(-sw+2,n+12),(-sw-4,n+15),(hx,hy+4),(hx+8,hy+3),(-sw+1,n+9)], 'krD')
    a.px([(-sw-1,n+9),(-sw,n+9),(-sw+1,n+8),(-sw+2,n+8)], 'gold');
    if reach <= .6: a.put(a.mask(dots=[(X+hx+2, Y+hy+1, 2.6)]), 'kr', 'ink')
    else: a.blob([(hx+3,hy-1),(hx-1,hy-2),(hx-6,hy-3),(hx-6,hy-1.5),(hx-1,hy+1.5),(hx+3,hy+2.5)], 'krL', sm=False); a.px([(hx-1,hy-4),(hx-1,hy-3)], 'krL'); a.px([(hx+3,hy-1),(hx+3,hy),(hx+3,hy+1)], 'gold')
    a.at(X-1, Y+n+1, -1); HEAD[st](a, 'K', mood); a.at(X, Y)

# ---------- Arjuna: seat at (0,0), facing +x ----------
def bow(a, x, y, ang, L=25):
    f = lambda u, v: (x+u*math.cos(ang)-v*math.sin(ang), y+u*math.sin(ang)+v*math.cos(ang))
    a.line([f(-3,-L), f(-3,L)], 'cream', sm=False); a.limb([(*f(-4,-L),1.8),(*f(0,-L*.86),2),(*f(5,-L*.4),2.8),(*f(2.5,0),3),(*f(5,L*.4),2.8),(*f(0,L*.86),2),(*f(-4,L),1.8)], 'gold'); a.limb([(*f(3.4,-4),3),(*f(2.5,0),3),(*f(3.4,4),3)], 'lavD', None)
def arjuna(a, st, mood, v=None, up=None, hold=None, br=0):
    X, Y = a.ox, a.oy; low = mood == 'low'; big = st == 'B'
    if up is None: up = 0 if low else 1
    if hold is None: hold = up
    n = {'A': -29, 'B': -24, 'C': -29}[st] + round(5*(1-up)) - br; nx = round(5*(1-up)); sw = {'A': 8, 'B': 6.5, 'C': 7}[st]
    top, topD = {'A': ('hs','lavD'), 'B': ('ar','arD'), 'C': ('ar','arD')}[st]; cl, cd = ('white','hs') if st != 'C' else ('lav','lavD')
    if v: top, topD = LOOK[v].get('top', (top, topD)); cl, cd = LOOK[v]['cloth']
    # legs folded: far shin behind, near thigh and knee, foot tucked under
    a.limb([(2,-4,9),(16,-3,7.5),(8,0,6)], cd); a.limb([(-3,-5,11),(11,-7,9),(17,-3,7)], cl); a.shade([(-10,-2),(6,-2),(20,-2),(18,4),(-10,4)], cd); a.limb([(15,-1,5),(4,-1,4.5)], cl); a.limb([(3,-1,4),(-1,-1,4)], 'ar')
    # quiver on his back
    a.limb([(nx-sw-1,n+4,5),(-8,-9,5)], 'greenD'); 
    for i in range(3): a.line([(nx-sw-3+i*2,n+1),(nx-sw-4+i*2,n-4)], 'cream', sm=False); a.px([(nx-sw-4+i*2,n-5),(nx-sw-5+i*2,n-4)], 'lav')
    a.blob([(nx-sw,n+5),(nx-2,n+1),(nx+3,n+1),(nx+sw,n+5),(7,-11),(6,-5),(-7,-5),(-6,-12)], top); a.shade([(nx-sw-1,n+3),(nx-2,n+3),(-2,-10),(-1,-4),(-9,-4)], topD if st != 'A' else 'lav')
    a.line([(-6,-7),(6,-7)], 'gold', 2, False); a.px([(1,-6),(2,-6)], 'lavD')
    if st == 'A': 
        a.px([(nx+x, n+y) for x, y in ((0,7),(3,7),(-3,9),(1,11),(4,11),(-2,13))], 'lavD'); a.line([(nx-4,n+3),(nx+3,n+4)], 'gold', 2)
    if st == 'B': a.line([(nx-6,n+4),(1,n+12),(6,-8)], 'green', 3)
    if v: LOOK[v]['chest'](a, nx, n)
    elif st == 'C': a.line([(nx-6,n+4),(1,n+13),(6,-8)], 'cream', 2)
    skin = 'ar'; sl = 'hs' if st == 'A' else LOOK[v].get('sleeve', 'ar') if v else 'ar'
    L = lambda p, q: p+(q-p)*hold                  # hold 0: the bow has slid out of his loose hand, 1: held up
    bow(a, round(L(25, 22)), round(L(-8, n+12)), L(.95, 0), L(23, 25)); hx, hy = round(L(17, 20)), round(L(-10, n+12))
    a.limb([(nx-3,n+6,6),(L(nx,6),L(-9,n+16),5),(hx,hy,4)], sl)
    if hold < .5: a.blob([(hx-1,hy-2),(hx+4,hy-1),(hx+5,hy+2),(hx+3,hy+2),(hx,hy+2)], skin)
    else: a.put(a.mask(dots=[(X+hx+3, Y+hy, 3)]), skin, 'ink'); a.px([(hx+2,hy-1),(hx+4,hy-1),(hx+2,hy+1),(hx+4,hy+1)], 'arD')
    a.px([(nx-5,n+9),(nx-4,n+9),(nx-3,n+9),(nx-2,n+9)], 'gold')
    
    if v and 'pad' in LOOK[v]: a.blob([(nx-9,n+9),(nx-8,n+4),(nx-3,n+2),(nx+1,n+5),(nx,n+10),(nx-5,n+11)], LOOK[v]['pad']); a.line([(nx-8,n+9),(nx-1,n+9)], 'goldL', sm=False)
    a.at(X+nx+1, Y+n+1+(1 if up < .5 else 0), 1); head_v(a, v, mood) if v else HEAD[st](a, 'A', mood); a.at(X, Y)

# ---------- six Arjunas to go with Krishna C ----------
def head_v(a, v, mood):
    talk = mood.endswith('+talk'); mood = mood.split('+')[0]; h, low = 'hairA', mood == 'low'; s, sd = 'ar', 'arD'
    if v in (2, 5, 7, 8): a.blob([(-3,3),(-10,5),(-11,-5),(-7,-15),(1,-17),(2,-8),(0,1)], h); a.line([(-8,-8),(-8,2)], 'hairL')
    if v == 3: a.blob([(-6,-12),(-9,-4),(-8,3),(-2,4),(-1,-4),(0,-12)], 'goldD'); a.line([(-7,-4),(-2,-3)], 'gold', sm=False); a.line([(-8,0),(-2,1)], 'gold', sm=False)
    if v == 4: a.blob([(-5,-9),(-7,-3),(-4,0),(-1,-5)], h)
    a.limb([(0,3,5.4),(0,-2,5.4)], sd)
    a.blob([(-5,-7),(-4,-13),(1,-15.5),(6,-13),(7,-8),(5.5,-2.5),(2.5,0),(-1,-1),(-4,-3.5)], s); a.shade([(-6,-3),(-1,-4),(1,-1),(3,2),(-6,2)], sd)
    if v == 6: a.shade([(-6,-7),(-3,-6),(0,-4.5),(7,-4.5),(8,3),(-6,3)], h); a.px([(3,-3),(4,-3)], sd)
    if v != 3: a.blob([(-6,-5),(-7,-12),(-2,-17),(5,-16),(6.6,-12),(3,-13),(-2,-11.5),(-4,-8)], h, None)
    if low: a.px([(0,-8),(1,-7),(2,-7),(3,-7),(5,-7),(6,-7)], 'ink'); a.px([(1,-9),(2,-10),(5,-10),(6,-9)], h)
    elif mood == 'blink': a.px([(0,-8),(1,-7),(2,-7),(3,-7),(5,-7),(6,-7)], 'ink'); a.px([(1,-11),(2,-11),(3,-11),(5,-11)], h)
    else: a.px([(1,-8),(1,-7),(5,-8),(5,-7)], 'white'); a.px([(2,-8),(2,-7),(6,-8),(6,-7),(0,-9),(1,-9),(2,-9),(5,-9),(6,-9)], 'ink'); a.px([(1,-11),(2,-11),(3,-11),(5,-11)], h)
    if v in (4,): a.px([(1,-4),(2,-5),(3,-5),(4,-5),(5,-5),(6,-4),(0,-5)], h)
    elif v == 6: a.px([(1,-5),(2,-5),(3,-5),(4,-5),(5,-5)], h)
    elif low: a.px([(3,-3),(4,-3)], sd)
    else: a.px([(3,-3),(4,-3),(5,-4)], sd)
    if talk: a.px([(3,-3),(4,-3),(3,-2),(4,-2)], 'ink')
    a.px([(-4,-5),(-4,-4)], 'goldL')
    bun = lambda: a.put(a.mask(dots=[(a.ox-a.f*3, a.oy-19, 3.4)]), h, 'ink')
    if v == 1: bun(); a.px([(-4,-17),(-3,-17),(-2,-17)], 'gold'); a.line([(-6,-12),(0,-14),(6,-13)], 'green', 2); a.line([(-6,-11),(-10,-8),(-12,-3)], 'green', 2)
    if v in (2, 7): a.blob([(-7,-13),(7,-14),(9,-20),(5,-18),(1,-23),(-3,-18),(-7,-19)], 'gold', sm=False); a.shade([(-8,-12),(-8,-21),(-3,-19),(-3,-12)], 'goldD', False); a.line([(-6,-14),(6,-15)], 'goldL', sm=False); a.px([(1,-17),(2,-17),(1,-16),(2,-16)], 'lavD')
    if v == 3:
        a.limb([(-2,-21,3),(-5,-27,5),(-12,-26,4),(-15,-20,2.5)], 'lav'); a.blob([(-7,-9),(-7,-16),(-1,-21),(5,-18),(7.5,-12),(3,-13),(-2,-12),(-3,-7)], 'gold'); a.shade([(-8,-6),(-8,-18),(-3,-20),(-4,-6)], 'goldD'); a.line([(-2,-13),(3,-14),(7,-13)], 'goldL')
    if v == 4:
        a.blob([(-7,-11),(-9,-17),(-3,-22),(5,-21),(8,-16),(7,-12),(0,-13)], 'lav'); a.shade([(-9,-10),(-10,-20),(-5,-19),(-4,-11)], 'lavD'); a.line([(-5,-19),(1,-16),(7,-14)], 'lavD'); a.line([(-1,-21),(4,-18),(7,-16)], 'lavL')
        a.line([(3,-20),(4,-25),(2,-28)], 'cream', 2); a.px([(3,-17),(4,-17),(3,-16),(4,-16)], 'gold'); a.blob([(-6,-13),(-9,-10),(-11,-2),(-7,-3),(-5,-9)], 'lavD')
    if v in (5, 8): a.line([(-6,-12),(0,-14),(6,-13)], 'gold'); a.px([(4,-13),(4,-12)], 'goldL')
    if v == 6: bun(); a.px([(-4,-17),(-3,-17),(-2,-17)], 'gold')
def sash(col, w=2): return lambda a, nx, n: a.line([(nx-6,n+4),(1,n+13),(6,-8)], col, w)
def armor(a, nx, n):
    a.line([(nx-4,n+3),(nx+4,n+4)], 'goldL', sm=False); a.line([(nx-5,n+9),(6,n+10)], 'goldD', sm=False); a.line([(-4,n+14),(6,n+14)], 'goldD', sm=False); a.px([(nx+2,n+6),(nx+3,n+6),(nx+2,n+7),(nx+3,n+7)], 'lavD')
def vest(a, nx, n): a.line([(nx+2,n+3),(4,-9)], 'goldL', sm=False); a.px([(3,n+10),(3,n+14)], 'gold')
def shawl(a, nx, n): a.line([(nx-6,n+4),(1,n+13),(6,-8)], 'green', 4); a.line([(nx-6,n+5),(0,n+14),(5,-8)], 'greenD'); a.line([(nx-2,n+4),(nx+2,n+8),(nx+5,n+4)], 'gold')
def robe(a, nx, n): a.line([(nx+3,n+3),(0,n+11),(5,-9)], 'cream', 2)
LOOK = {1: dict(name='Archer', cloth=('lav','lavD'), chest=sash('cream')), 2: dict(name='Prince', cloth=('white','hs'), chest=shawl),
        3: dict(name='Warrior in armor', cloth=('lav','lavD'), top=('gold','goldD'), pad='gold', chest=armor), 4: dict(name='Turban and mustache', cloth=('white','hs'), top=('green','greenD'), sleeve='green', chest=vest),
        5: dict(name='Long hair, simple band', cloth=('green','greenD'), chest=sash('lav', 3)), 6: dict(name='Older, with a beard', cloth=('cream','hs'), top=('lav','lavD'), sleeve='lav', chest=robe)}
LOOK[7] = dict(LOOK[3], name='Crown and armor'); LOOK[8] = dict(LOOK[3], name='Simple band and armor')

# ---------- the covered carriage, pointing right: ground at y=0, back at x=0 ----------
def spoked(a, x, y, r):
    ox, oy = a.ox+x, a.oy+y; D = lambda q: a.mask(dots=[(ox, oy, q)])
    a.put(D(r), 'gold', 'ink'); a.a[D(r) & ~D(r-1.2)] = (*C['goldL'], 255); a.put(D(r-4), 'teal')
    for i in range(8): t = .2+i*math.pi/4; a.line([(x, y), (x+math.cos(t)*(r-3.5), y+math.sin(t)*(r-3.5))], 'gold', 2, False)
    a.put(D(4), 'gold', 'ink'); a.put(D(1.5), 'teal')
def carriage_back(a):
    a.blob([(8,-45),(7,-66),(11,-74),(16,-70),(20,-78),(24,-70),(29,-73),(31,-66),(30,-45)], 'gold'); a.blob([(11,-45),(11,-64),(16,-68),(23,-68),(27,-64),(27,-45)], 'lavD', None)
    for x in (13, 88): a.limb([(x,-104,2.4),(x,-46,2.4)], 'goldD')
    a.blob([(19,-46),(18,-60),(22,-66),(30,-66),(34,-60),(33,-46)], 'green')
    for x in (22, 26, 30): a.line([(x,-64),(x,-47)], 'cream', sm=False)
def carriage_front(a):
    a.blob([(1,-38),(96,-38),(116,-44),(136,-47),(136,-41),(118,-35),(102,-24),(92,-20),(10,-20),(4,-26)], 'lav', sm=False); m = a.m; a.shade([(0,-25),(104,-25),(100,-18),(0,-18)], 'lavD', False)
    g = np.zeros_like(m); g[(a.oy-45) % 5::5, (a.ox % 6)::6] = 1; a.a[m & g & (a.a[..., :3] == C['lav']).all(2)] = (*C['goldL'], 255)
    a.blob([(0,-48),(98,-48),(98,-36),(0,-36)], 'gold', sm=False); a.put(a.mask([a.T([(3,-45),(95,-45),(95,-38),(3,-38)])]), 'teal'); m = a.m
    yy, xx = np.mgrid[0:a.h, 0:a.w]; a.a[m & (((xx+yy) % 4 == 0) | ((xx-yy) % 4 == 0))] = (*C['cream'], 255); a.line([(0,-48),(97,-48)], 'goldL', sm=False)
    for x in (4, 95): a.limb([(x,-104,3.2),(x,-48,3.2)], 'gold'); a.line([(x-1,-100),(x-1,-50)], 'goldL', sm=False); a.put(a.mask(dots=[(a.ox+x, a.oy-49, 2.6)]), 'goldD', 'ink')
    a.blob([(-3,-101),(4,-111),(18,-118),(50,-122),(82,-118),(96,-111),(103,-101),(92,-104),(80,-104),(66,-109),(50,-111),(34,-109),(16,-104),(8,-104)], 'lav'); a.shade([(-4,-98),(-4,-108),(8,-108),(20,-109),(50,-115),(80,-109),(104,-108),(104,-98)], 'lavD')
    m = (a.a[..., :3] == C['lav']).all(2) & a.m; g = np.zeros_like(m); g[(a.oy-120) % 4::4, (a.ox % 5)::5] = 1; a.a[m & g] = (*C['goldL'], 255)
    a.limb([(-4,-100,2.5),(7,-105,3.2),(20,-104,3.4),(36,-108.5,3.4),(50,-110,3.4),(64,-108.5,3.4),(80,-104,3.4),(93,-105,3.2),(104,-100,2.5)], 'gold'); a.line([(14,-105),(36,-109.5),(50,-111),(64,-109.5),(84,-105)], 'goldL')
    a.put(a.mask(dots=[(a.ox+50, a.oy-124, 2.6)]), 'gold', 'ink'); spoked(a, 28, -20, 19); spoked(a, 78, -17, 16)
def stage(v, mood, w=480, h=320, x=131, y=259, up=None, hold=None, reach=1, kmood='calm', br=(0, 0), sway=(0, 0), nod=(0, 0)):
    """Carriage, Arjuna v, two horses and Krishna C as one transparent picture."""
    a = Art(w, h); a.at(x+129, y-4); horse(a, 'C', near=False, cloth=False, sway=sway[1], nod=nod[1]); a.at(x, y); carriage_back(a)
    a.at(x+46, y-50); arjuna(a, 'C', mood, v, up, hold, br[0]); a.at(x, y); carriage_front(a)
    hx = x+121; a.at(hx, y); horse(a, 'C', sway=sway[0], nod=nod[0]); a.at(hx+30, y-51); krishna(a, 'C', reach, kmood, br[1]); a.at(hx, y).line([(49,-62-br[1]),(62,-56),(73,-60+nod[0])], 'goldL')
    return Image.fromarray(a.a)
def arjunas():
    Z = 5; W, H = 158*Z+20, 96*Z; out = Image.new('RGB', (2*W+30, 3*H+122*Z+45), C['cream']); d = ImageDraw.Draw(out)
    font = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../Bhagavad-Gita-Verses-iOS-App/Shared/Resources/Fonts/EB_Garamond/EBGaramond-VariableFont_wght.ttf')
    big, small = ImageFont.truetype(font, 60), ImageFont.truetype(font, 34)
    for i in range(6):
        x, y = 15+(i%2)*W, 15+(i//2)*H; d.rounded_rectangle((x, y, x+W-10, y+H-10), 22, fill=mixc('lavL', 'cream', .55) if i in (0, 3, 4) else mixc('green', 'cream', .78))
        d.text((x+22, y+4), str(i+1), C['teal'], big); d.text((x+64, y+26), LOOK[i+1]['name'], C['teal'], small)
        a = Art(158, 84); a.at(30, 70); arjuna(a, 'C', 'low', i+1); a.at(104, 70); arjuna(a, 'C', 'up', i+1)
        im = Image.fromarray(a.a).resize((158*Z, 84*Z), Image.NEAREST); out.paste(im, (x, y+58), im)
    y = 15+3*H; d.rounded_rectangle((15, y, 2*W+5, y+122*Z+10), 22, fill=mixc('teal', 'cream', .55)); d.text((37, y+12), 'Beside your Krishna', C['teal'], small)
    a = Art(320, 120); a.at(208, 116); horse(a, 'C'); a.at(238, 65); krishna(a, 'C'); a.at(0, 2).line(((257,52),(270,58),(281,54)), 'goldL'); base = Image.fromarray(a.a)
    for i in range(6):
        b = Art(60, 70); b.at(20, 64); arjuna(b, 'C', 'up', i+1); base.alpha_composite(Image.fromarray(b.a[2:50, 1:33]), (12+(i%3)*58, 14+(i//3)*52))
    im = base.resize((320*Z, 120*Z), Image.NEAREST); out.paste(im, (20, y+5), im)
    out.save('arjuna-designs.png')

# ---------- the sheet ----------
def panel(st):
    a = Art(330, 118)
    if st == 'B': a.at(208, 107); horse(a, st); a.at(239, 64); krishna(a, st); 
    else: 
        a.at(208, 114); horse(a, st); a.at(238, 63); krishna(a, st)
    d = -6 if st == 'C' else 0; r = {'A': ((258,53),(271,60),(281,59)), 'B': ((256,60),(266,62),(277,56)), 'C': ((257,52),(270,58),(281,54))}[st]; a.at(0,0).line(r, 'goldL')
    y = 100 if st == 'B' else 106; a.at(36, y); arjuna(a, st, 'low'); a.at(116, y); arjuna(a, st, 'up')
    return a
def sheet():
    Z = 5; W, H = 330*Z+60, 118*Z+70; out = Image.new('RGB', (W, 3*H+20), C['cream']); d = ImageDraw.Draw(out)
    font = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../Bhagavad-Gita-Verses-iOS-App/Shared/Resources/Fonts/EB_Garamond/EBGaramond-VariableFont_wght.ttf')
    big, small = ImageFont.truetype(font, 64), ImageFont.truetype(font, 34)
    for i, (st, name) in enumerate((('A', 'Closest to the painting'), ('B', 'Storybook'), ('C', 'Calm and simple'))):
        y = 10+i*H; d.rounded_rectangle((15, y, W-15, y+H-12), 24, fill=mixc('lavL', 'cream', .55) if i % 2 == 0 else mixc('green', 'cream', .78))
        d.text((40, y+8), st, C['teal'], big); d.text((96, y+32), name, C['teal'], small)
        im = Image.fromarray(panel(st).a); im = im.resize((im.width*Z, im.height*Z), Image.NEAREST); out.paste(im, (30, y+48), im)
    out.save('character-designs.png')
def mixc(a, b, k): return tuple(int(x+(y-x)*k) for x, y in zip(C[a], C[b]))
if __name__ == '__main__': sheet(); arjunas()
