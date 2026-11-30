#!/usr/bin/env python3
# Eigene Produkt-Symbole (64x64, flach mit leichter Schattierung)
import json, math, random

def svg(body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' + body + '</svg>'

def hl(cx, cy, rx, ry, op=.35, rot=-30):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{op}" transform="rotate({rot} {cx} {cy})"/>'

def leaf(x, y, l, w, ang, c, vein=None):
    # Blatt als Pfad, Spitze in Richtung ang (Grad)
    a = math.radians(ang)
    ex, ey = x + l*math.cos(a), y + l*math.sin(a)
    nx, ny = -math.sin(a)*w, math.cos(a)*w
    mx, my = (x+ex)/2, (y+ey)/2
    p = f'<path d="M{x:.1f} {y:.1f} Q{mx+nx:.1f} {my+ny:.1f} {ex:.1f} {ey:.1f} Q{mx-nx:.1f} {my-ny:.1f} {x:.1f} {y:.1f}Z" fill="{c}"/>'
    if vein:
        p += f'<path d="M{x:.1f} {y:.1f} L{ex:.1f} {ey:.1f}" stroke="{vein}" stroke-width="1.2" stroke-linecap="round" opacity=".6"/>'
    return p

def stem(x1, y1, x2, y2, c="#6b4a2b", w=3):
    return f'<path d="M{x1} {y1} Q{(x1+x2)/2+2} {(y1+y2)/2} {x2} {y2}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'

def ball(cx, cy, r, c, d, h=True):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
    s += f'<path d="M{cx-r*.2} {cy+r} A{r} {r} 0 0 0 {cx+r} {cy-r*.15} A{r*1.05} {r*1.05} 0 0 1 {cx-r*.2} {cy+r}Z" fill="{d}" opacity=".55"/>'
    if h: s += hl(cx-r*.38, cy-r*.4, r*.28, r*.16)
    return s

def dots(cx, cy, r, n, c, rr=.9, seed=1):
    random.seed(seed); s = ''
    for i in range(n):
        a = random.random()*6.283; d = r*math.sqrt(random.random())
        s += f'<circle cx="{cx+d*math.cos(a):.1f}" cy="{cy+d*math.sin(a):.1f}" r="{rr}" fill="{c}"/>'
    return s

I = {}

# ---------- Zitrus ----------
def citrus(c, d, r=20, cx=32, cy=35, flat=1.0, leafc="#3f9b3a", pores="#00000022"):
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*flat}" fill="{c}"/>'
    s += f'<ellipse cx="{cx+3}" cy="{cy+3}" rx="{r-3}" ry="{r*flat-3}" fill="{d}" opacity=".35"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="{r-1}" ry="{r*flat-1}" fill="{c}" opacity=".55"/>'
    s += dots(cx, cy, r*.8, 14, pores, .8)
    s += hl(cx-r*.4, cy-r*flat*.45, r*.3, r*.15)
    if leafc: s += leaf(cx+1, cy-r*flat+1, 13, 5, -35, leafc, "#2d6e2a")
    s += f'<circle cx="{cx}" cy="{cy-r*flat+1.5}" r="1.8" fill="#6d8a2a"/>'
    return svg(s)
I["orangen"] = citrus("#ff9a1f", "#e06a00")
I["mandarinen"] = citrus("#ff8a1a", "#d95f00", r=18, cy=37, flat=.82)
I["clementinen"] = citrus("#ffa53a", "#e57c0a", r=15, cy=38, flat=.9)
I["grapefruit"] = citrus("#ffc35a", "#f08a4b", r=22, cy=34, leafc=None)
# Blutorange: halbiert
s = '<circle cx="32" cy="34" r="22" fill="#ff8a1f"/><circle cx="32" cy="34" r="19" fill="#fff3e0"/><circle cx="32" cy="34" r="17" fill="#c81d3a"/>'
for k in range(8):
    a = k*math.pi/4
    s += f'<path d="M32 34 L{32+16*math.cos(a-.33):.1f} {34+16*math.sin(a-.33):.1f} A16 16 0 0 1 {32+16*math.cos(a+.33):.1f} {34+16*math.sin(a+.33):.1f}Z" fill="#e0344f" stroke="#fff3e0" stroke-width="1.4"/>'
s += '<circle cx="32" cy="34" r="2.5" fill="#fff3e0"/>' + hl(22, 22, 5, 2.5, .3)
I["blutorangen"] = svg(s)
def lemon(c, d, leafc="#3f9b3a"):
    s = f'<path d="M10 34 Q12 30 16 28 Q24 16 34 16 Q46 16 52 28 Q56 30 56 34 Q56 38 52 40 Q46 52 34 52 Q22 52 16 40 Q12 38 10 34Z" fill="{c}"/>'
    s += f'<path d="M20 44 Q30 52 40 50 Q50 46 54 36 Q50 50 34 52 Q22 52 16 40Z" fill="{d}" opacity=".45"/>'
    s += dots(33, 34, 13, 14, "#00000020", .8) + hl(25, 25, 7, 3)
    if leafc: s += leaf(46, 20, 12, 4.5, -60, leafc, "#2d6e2a")
    return svg(s)
I["zitronen"] = lemon("#ffe03a", "#e8b800")
I["limetten"] = lemon("#7cc63b", "#4f9a1f", leafc=None)

# ---------- Steinobst ----------
def stone(c, d, crease="#00000030", r=19, leafon=True, bloom=None, oval=1.0, cy=36):
    s = f'<ellipse cx="32" cy="{cy}" rx="{r}" ry="{r*oval}" fill="{c}"/>'
    s += f'<path d="M32 {cy-r*oval} Q{32+r} {cy} {32+r*.2} {cy+r*oval} Q{32+r*1.05} {cy+r*.2} 32 {cy-r*oval}Z" fill="{d}" opacity=".5"/>'
    s += f'<path d="M31 {cy-r*oval+2} Q{26} {cy} 30 {cy+r*oval-2}" stroke="{crease}" stroke-width="1.6" fill="none"/>'
    if bloom: s += f'<ellipse cx="32" cy="{cy}" rx="{r}" ry="{r*oval}" fill="{bloom}" opacity=".25"/>'
    s += hl(24, cy-r*oval*.45, r*.28, r*.15)
    s += stem(32, cy-r*oval+1, 34, cy-r*oval-6)
    if leafon: s += leaf(34, cy-r*oval-4, 14, 5, -20, "#4caf3f", "#2f7a28")
    return svg(s)
I["pfirsiche"] = stone("#ffb07a", "#e8485a")
I["nektarinen"] = stone("#ff6a4a", "#c8232f", crease="#00000025")
I["aprikosen"] = stone("#ffb23a", "#f07a1a", r=16, cy=38)
I["zwetschgen"] = stone("#5b3a8c", "#2e1a52", crease="#ffffff30", r=15, oval=1.3, leafon=False, bloom="#c9d4ff")
I["pflaumen"] = stone("#9c2a5a", "#5a1235", crease="#ffffff30", r=17, leafon=True, bloom="#ffc9e0")

# ---------- Beeren / Trauben ----------
def bunch(c, d, r=5.2, rows=((3,0),(4,1),(3,2),(2,3),(1,4)), top=18):
    s = stem(32, top-2, 35, top-10, "#7a5a2a", 2.5) + leaf(35, top-8, 12, 5, -15, "#5aa847", "#3a7a2c")
    for ri, (n, k) in enumerate(rows):
        y = top + 4 + k*r*1.7
        for j in range(n):
            x = 32 + (j-(n-1)/2)*r*2
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/><circle cx="{x+1.2:.1f}" cy="{y+1.2:.1f}" r="{r*.75:.1f}" fill="{d}" opacity=".45"/><circle cx="{x-1.6:.1f}" cy="{y-1.6:.1f}" r="1.3" fill="#fff" opacity=".55"/>'
    return svg(s)
I["weisse trauben"] = bunch("#b9dc6a", "#7fae35")
I["trauben"] = bunch("#7a3f9c", "#3f1a5a")
def drupe(c, d, cx=32, cy=36, rx=12, ry=15, hull="#4caf3f"):
    s = ''
    random.seed(3)
    pts = []
    for yy in range(-ry+3, ry-1, 4):
        w = rx*math.sqrt(max(0, 1-(yy/ry)**2))
        xx = -w+3
        while xx <= w-2:
            pts.append((cx+xx, cy+yy)); xx += 4.2
    for (x, y) in pts:
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{c}"/><circle cx="{x-.8:.1f}" cy="{y-.8:.1f}" r=".9" fill="#fff" opacity=".5"/>'
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{d}"/>' + s
    s += leaf(cx, cy-ry+1, 9, 3.5, -150, hull) + leaf(cx, cy-ry+1, 9, 3.5, -30, hull) + leaf(cx, cy-ry+1, 8, 3, -90, hull)
    return svg(s)
I["himbeeren"] = drupe("#e8365a", "#a8183a")
I["brombeeren"] = drupe("#3a1f4a", "#1a0a24", hull="#4a9a3a")
def blue():
    s = ''
    for (x, y, r) in ((22, 40, 11), (42, 41, 11), (32, 26, 11)):
        s += ball(x, y, r, "#4a6fc4", "#24397a")
        s += f'<path d="M{x-3} {y-r+2} l3 3 l3 -3" stroke="#1d2c5a" stroke-width="1.6" fill="none"/>'
        s += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r}" fill="#c8d8ff" opacity=".18"/>'
    return svg(s)
I["heidelbeeren"] = blue()
def currant():
    s = '<path d="M14 14 Q30 16 50 50" stroke="#5a7a2a" stroke-width="2" fill="none"/>'
    for (x, y) in ((22, 22), (30, 28), (37, 35), (43, 42), (49, 50), (26, 33), (34, 44), (18, 30)):
        s += f'<path d="M{x} {y} Q{x-2} {y-4} {x-1} {y-8}" stroke="#5a7a2a" stroke-width="1.2" fill="none"/>' if False else ''
        s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="#e0203a"/><circle cx="{x+1}" cy="{y+1}" r="4" fill="#9a0d22" opacity=".45"/><circle cx="{x-1.8}" cy="{y-1.8}" r="1.4" fill="#fff" opacity=".7"/>'
    s += leaf(14, 14, 16, 6, 200, "#4caf3f", "#2f7a28")
    return svg(s)
I["johannisbeeren"] = currant()
def raisins():
    s = ''
    random.seed(7)
    for (x, y) in ((20, 44), (32, 46), (44, 44), (26, 36), (38, 36), (32, 27), (16, 50), (48, 50)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5.5" fill="#6a3a1f" transform="rotate({random.randint(-30,30)} {x} {y})"/>'
        s += f'<path d="M{x-4} {y-1} q2 2 4 0 q2 -2 4 0" stroke="#3a1a0a" stroke-width="1.1" fill="none"/>'
        s += f'<circle cx="{x-2}" cy="{y-2}" r="1" fill="#fff" opacity=".35"/>'
    return svg(s)
I["rosinen"] = raisins()

# ---------- Weitere Früchte ----------
def melon():
    s = ball(32, 36, 22, "#d8e8a0", "#a8c060")
    for k in (-14, -6, 2, 10):
        s += f'<path d="M{32+k} 14.5 Q{32+k*1.6} 36 {32+k} 57.5" stroke="#b5c97a" stroke-width="1.5" fill="none"/>'
    s += stem(32, 15, 34, 9, "#7a8a3a")
    return svg(s)
I["honigmelone"] = melon()
s = '<path d="M14 30 Q14 14 32 14 Q50 14 50 30 L50 34 Q50 54 32 54 Q14 54 14 34Z" fill="#f2a43a"/><path d="M18 30 Q18 18 32 18 Q46 18 46 30 L46 34 Q46 50 32 50 Q18 50 18 34Z" fill="#ff7a3a"/><ellipse cx="32" cy="34" rx="7" ry="11" fill="#ff9a5a"/>'
s += dots(32, 34, 6, 18, "#2a1a10", 1.3, 4) + '<path d="M14 30 Q14 14 32 14 Q50 14 50 30" stroke="#6aa23a" stroke-width="3" fill="none"/>'
I["papaya"] = svg(s)
s = '<circle cx="32" cy="36" r="20" fill="#5a2a5a"/><circle cx="32" cy="36" r="16" fill="#f2c23a"/>' + dots(32, 36, 13, 22, "#2a1a10", 1.6, 9) + dots(32, 36, 13, 10, "#ffe48a", 1.2, 5) + '<path d="M14 28 Q20 16 32 16" stroke="#7a3a7a" stroke-width="3" fill="none" opacity=".6"/>'
I["passionsfrucht"] = svg(s)
s = '<path d="M32 12 Q36 18 40 22 Q52 30 50 42 Q48 54 32 54 Q16 54 14 42 Q12 30 24 22 Q28 18 32 12Z" fill="#6a2a5a"/><path d="M32 54 Q48 54 50 42 Q52 30 40 22 Q46 34 42 46 Q38 52 32 54Z" fill="#3a1030" opacity=".5"/>' + hl(24, 32, 5, 3) + stem(32, 13, 33, 7, "#5a7a2a")
I["feigen"] = svg(s)
s = ''
for (x, y, a) in ((24, 30, -25), (40, 34, 20), (30, 46, -5)):
    s += f'<ellipse cx="{x}" cy="{y}" rx="13" ry="7" fill="#7a4220" transform="rotate({a} {x} {y})"/><ellipse cx="{x-2}" cy="{y-2}" rx="7" ry="2" fill="#fff" opacity=".25" transform="rotate({a} {x} {y})"/><path d="M{x-8} {y} q8 3 16 0" stroke="#4a220a" stroke-width="1" fill="none" transform="rotate({a} {x} {y})"/>'
I["datteln"] = svg(s)
def lychee():
    s = ''
    for (x, y) in ((24, 38), (42, 36)):
        s += ball(x, y, 12, "#e04a5a", "#9a1a2a")
        s += dots(x, y, 10, 22, "#7a0f1a", 1.1, x)
    s += stem(24, 26, 32, 14, "#6b4a2b", 2) + stem(42, 24, 32, 14, "#6b4a2b", 2) + leaf(32, 14, 12, 4, -60, "#4caf3f")
    return svg(s)
I["litschi"] = lychee()
s = '<path d="M32 10 Q50 20 50 36 Q48 52 32 56 Q16 52 14 36 Q14 20 32 10Z" fill="#e8d29a"/><path d="M32 10 Q40 30 32 56 M32 10 Q22 30 32 56 M32 10 Q50 30 46 46 M32 10 Q14 30 18 46" stroke="#c8ae6a" stroke-width="1.3" fill="none"/>'
s += '<path d="M32 30 Q44 34 44 42 Q42 52 32 52 Q22 52 20 42 Q20 34 32 30Z" fill="#ffa21a"/>' + hl(27, 37, 4, 2.2, .5) + '<path d="M32 10 Q50 20 50 36 Q49 44 44 50 Q48 38 40 26 Z" fill="#c8ae6a" opacity=".55"/>'
I["physalis"] = svg(s)
s = ball(32, 38, 19, "#ff8a1a", "#d85a00") + '<path d="M32 20 L22 16 L28 24 L18 26 L30 27 Z M32 20 L42 16 L36 24 L46 26 L34 27Z" fill="#5a7a2a"/><circle cx="32" cy="22" r="3" fill="#4a6a1a"/>'
I["kaki"] = svg(s)
s = ball(32, 38, 19, "#d8283a", "#8a0f1a") + '<path d="M26 20 L28 13 L31 18 L32 11 L34 18 L37 13 L38 20 Z" fill="#b81c2c"/><path d="M26 20 L38 20 L37 23 L27 23Z" fill="#8a0f1a"/>'
I["granatapfel"] = svg(s)
s = '<path d="M32 14 Q42 14 44 24 Q54 32 52 42 Q48 56 32 56 Q16 56 12 42 Q10 32 20 24 Q22 14 32 14Z" fill="#f2d23a"/><path d="M52 42 Q48 56 32 56 Q44 50 46 38 Q46 30 44 24 Q54 32 52 42Z" fill="#c8a020" opacity=".5"/>'
s += hl(24, 30, 6, 3) + '<ellipse cx="32" cy="36" rx="20" ry="20" fill="#e8f0c0" opacity=".12"/>' + stem(32, 15, 33, 8) + leaf(33, 10, 13, 5, -20, "#4caf3f", "#2f7a28")
I["quitten"] = svg(s)

# ---------- Tomaten ----------
def tom(cx, cy, r, c="#e8352a", d="#a0150f", calyx=True):
    s = ball(cx, cy, r, c, d)
    if calyx:
        pts = ' '.join(f'{cx+r*.55*math.cos(a):.1f},{cy-r*.62+r*.55*math.sin(a)*.5:.1f}' for a in [i*math.pi/2.5 for i in range(5)])
        for i in range(5):
            a = i*2*math.pi/5 - math.pi/2
            s += leaf(cx, cy-r*.7, r*.55, r*.16, math.degrees(a), "#3e8e2e")
        s += f'<circle cx="{cx}" cy="{cy-r*.7}" r="{r*.12:.1f}" fill="#2e6e1e"/>'
    return s
I["cherrytomaten"] = svg(tom(22, 42, 10) + tom(42, 42, 10) + tom(32, 26, 10))
s = '<path d="M10 14 Q32 10 54 16" stroke="#3e8e2e" stroke-width="2.5" fill="none"/>'
for (x, y) in ((16, 30), (32, 34), (48, 30), (24, 48), (40, 48)):
    s += f'<path d="M{x} {y-8} L{x} 14" stroke="#3e8e2e" stroke-width="1.6"/>'
for (x, y) in ((16, 30), (32, 34), (48, 30), (24, 48), (40, 48)):
    s += tom(x, y, 8.5)
I["rispentomaten"] = svg(s)
s = '<path d="M10 36 Q10 18 22 17 Q27 14 32 17 Q37 14 42 17 Q54 18 54 36 Q54 54 32 54 Q10 54 10 36Z" fill="#e8352a"/><path d="M22 17 Q16 36 22 53 M32 17 L32 54 M42 17 Q48 36 42 53" stroke="#b8201a" stroke-width="1.6" fill="none" opacity=".6"/>'
s += '<path d="M54 36 Q54 54 32 54 Q48 48 50 34 Q50 24 42 17 Q54 18 54 36Z" fill="#a0150f" opacity=".45"/>' + hl(19, 26, 5, 2.6)
for i in range(5):
    a = i*2*math.pi/5 - math.pi/2
    s += leaf(32, 18, 10, 3, math.degrees(a), "#3e8e2e")
I["fleischtomaten"] = svg(s)

# ---------- Wurzeln / Knollen ----------
def root(c, d, top="#4caf3f", l=40, w=9, ang=60, cx=24, cy=16, lines="#00000025"):
    a = math.radians(ang); ex, ey = cx+l*math.cos(a), cy+l*math.sin(a)
    nx, ny = -math.sin(a)*w, math.cos(a)*w
    s = f'<path d="M{cx+nx:.1f} {cy+ny:.1f} Q{cx+nx*1.1+(ex-cx)*.4:.1f} {cy+ny*1.1+(ey-cy)*.4:.1f} {ex:.1f} {ey:.1f} Q{cx-nx*1.1+(ex-cx)*.4:.1f} {cy-ny*1.1+(ey-cy)*.4:.1f} {cx-nx:.1f} {cy-ny:.1f} Q{cx-(ex-cx)*.08:.1f} {cy-(ey-cy)*.08:.1f} {cx+nx:.1f} {cy+ny:.1f}Z" fill="{c}"/>'
    s += f'<path d="M{cx-nx*.2:.1f} {cy-ny*.2:.1f} Q{cx-nx*.9+(ex-cx)*.45:.1f} {cy-ny*.9+(ey-cy)*.45:.1f} {ex:.1f} {ey:.1f} Q{cx-nx*1.1+(ex-cx)*.4:.1f} {cy-ny*1.1+(ey-cy)*.4:.1f} {cx-nx:.1f} {cy-ny:.1f}Z" fill="{d}" opacity=".45"/>'
    for t in (.3, .5, .7):
        px, py = cx+(ex-cx)*t, cy+(ey-cy)*t
        s += f'<path d="M{px+nx*.5*(1-t):.1f} {py+ny*.5*(1-t):.1f} l{nx*.4:.1f} {ny*.4:.1f}" stroke="{lines}" stroke-width="1.4" stroke-linecap="round"/>'
    for k in (-50, -90, -130):
        s += leaf(cx, cy, 15, 3.5, ang+180+(k+90)*.6, top)
    return svg(s)
I["pastinaken"] = root("#f1e2b8", "#c8b07a", top="#6aaa3a")
def roundroot(c, d, cx=32, cy=38, r=16, tip="#fff", leaves="#3e8e2e", stems=None, tail=True):
    s = ''
    for k in (-35, 0, 35):
        s += stem(cx, cy-r+2, cx+k*.5, cy-r-10, stems or leaves, 2.4) + leaf(cx+k*.5, cy-r-8, 12, 4.5, -90+k, leaves)
    s += ball(cx, cy, r, c, d)
    if tail: s += f'<path d="M{cx} {cy+r-1} Q{cx+1} {cy+r+5} {cx-1} {cy+r+9}" stroke="{tip}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return s
I["randen"] = svg(roundroot("#8a1a3a", "#4a0a1f", stems="#a8284a", tip="#8a1a3a"))
s = roundroot("#e8304a", "#a8102a", r=13, cy=40, tip="#f5f0f0") + f'<path d="M22 46 Q32 56 42 46 Q38 54 32 54 Q26 54 22 46Z" fill="#fff" opacity=".9"/>'
I["radieschen"] = svg(s)
I["rettich"] = root("#f7f4ea", "#d8d0b8", top="#5aa83a", l=44, w=8, ang=70, cx=22, cy=12)
s = '<path d="M14 40 Q12 26 24 24 Q34 18 44 24 Q54 28 50 42 Q48 52 34 52 Q18 52 14 40Z" fill="#e2cf9a"/><path d="M50 42 Q48 52 34 52 Q46 46 46 36 Q46 28 44 24 Q54 28 50 42Z" fill="#a8925a" opacity=".5"/>'
s += dots(32, 38, 12, 10, "#8a7444", 1.3) + '<path d="M18 48 q-4 4 -6 8 M26 51 q0 4 -2 8 M40 51 q2 4 4 7" stroke="#a8925a" stroke-width="1.5" fill="none"/>'
for k in (-20, 0, 20): s += stem(32, 22, 32+k*.6, 10, "#7aa83a", 2.4)
s += leaf(26, 12, 9, 4, -120, "#5a9a2a") + leaf(38, 12, 9, 4, -60, "#5a9a2a")
I["knollensellerie"] = svg(s)
def potato(c, d, spots, smooth=True):
    s = f'<path d="M12 38 Q10 24 24 20 Q38 16 48 24 Q56 32 52 42 Q46 54 30 52 Q14 50 12 38Z" fill="{c}"/>'
    s += f'<path d="M52 42 Q46 54 30 52 Q46 46 48 36 Q50 28 48 24 Q56 32 52 42Z" fill="{d}" opacity=".5"/>'
    s += dots(32, 36, 14, 9 if smooth else 16, spots, 1.2 if smooth else 1.6, 2) + hl(22, 28, 6, 3, .3)
    return svg(s)
I["festkochende kartoffeln"] = potato("#f2d47a", "#c8a040", "#a8803a")
I["mehligkochende kartoffeln"] = potato("#b88a5a", "#7a5530", "#5a3a1a", False)
s = '<path d="M8 40 Q14 26 30 26 Q46 24 56 34 Q52 44 36 46 Q18 48 8 40Z" fill="#c0503a"/><path d="M56 34 Q52 44 36 46 Q18 48 8 40 Q28 42 44 38 Q52 36 56 34Z" fill="#7a2a1a" opacity=".5"/>' + hl(24, 32, 7, 2.5, .3)
s += '<path d="M10 40 Q18 52 34 50" stroke="#c0503a" stroke-width="0" fill="none"/>'
I["süsskartoffeln"] = svg(s)

# ---------- Zwiebeln ----------
def onion(c, d, line, cx=32, cy=38, r=17):
    s = f'<path d="M{cx} {cy-r-8} Q{cx+3} {cy-r} {cx+r*.6} {cy-r*.75} Q{cx+r} {cy-r*.4} {cx+r} {cy} Q{cx+r} {cy+r} {cx} {cy+r} Q{cx-r} {cy+r} {cx-r} {cy} Q{cx-r} {cy-r*.4} {cx-r*.6} {cy-r*.75} Q{cx-3} {cy-r} {cx} {cy-r-8}Z" fill="{c}"/>'
    s += f'<path d="M{cx} {cy-r-8} Q{cx+r*1.1} {cy-r*.2} {cx} {cy+r} Q{cx+r} {cy+r} {cx+r} {cy} Q{cx+r} {cy-r*.4} {cx+r*.6} {cy-r*.75}Z" fill="{d}" opacity=".5"/>'
    for k in (-.5, 0, .5):
        s += f'<path d="M{cx} {cy-r-6} Q{cx+r*k*1.6} {cy} {cx} {cy+r}" stroke="{line}" stroke-width="1.2" fill="none" opacity=".5"/>'
    s += f'<path d="M{cx-3} {cy+r} l-2 4 M{cx} {cy+r} l0 4 M{cx+3} {cy+r} l2 4" stroke="#c8b08a" stroke-width="1.2"/>' + hl(cx-r*.45, cy-r*.2, r*.22, r*.12)
    return s
I["rote zwiebeln"] = svg(onion("#8a2a6a", "#4a0a3a", "#d8a0c8"))
I["schalotten"] = svg(onion("#c8784a", "#8a4a22", "#f0c8a0", cx=24, cy=40, r=12) + onion("#d08a5a", "#8a4a22", "#f0c8a0", cx=42, cy=42, r=11))
s = ''
for (x, c) in ((22, "#3e9e2e"), (32, "#4caf3f"), (42, "#3e9e2e")):
    s += f'<path d="M{x-2} 40 L{x-6} 6 L{x+1} 6 L{x+2} 40Z" fill="{c}"/>'
for x in (22, 32, 42):
    s += f'<ellipse cx="{x}" cy="46" rx="5.5" ry="8" fill="#f7f7ee"/><path d="M{x-2} 54 l-1 4 M{x} 54 l0 4 M{x+2} 54 l1 4" stroke="#c8c0a0" stroke-width="1"/><path d="M{x-5} 42 Q{x} 38 {x+5} 42" stroke="#b8d8a0" stroke-width="2" fill="none"/>'
I["frühlingszwiebeln"] = svg(s)

# ---------- Salate & Blattgemüse ----------
def rosette(c1, c2, c3, cx=32, cy=36, r=20, n=9, frill=False, ball_=False):
    s = ''
    for i in range(n):
        a = i*2*math.pi/n
        x, y = cx+r*.5*math.cos(a), cy+r*.42*math.sin(a)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*.55:.1f}" ry="{r*.45:.1f}" fill="{c1}" transform="rotate({math.degrees(a):.0f} {x:.1f} {y:.1f})"/>'
    for i in range(n-2):
        a = i*2*math.pi/(n-2)+.3
        x, y = cx+r*.28*math.cos(a), cy+r*.24*math.sin(a)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*.38:.1f}" ry="{r*.32:.1f}" fill="{c2}" transform="rotate({math.degrees(a):.0f} {x:.1f} {y:.1f})"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*.28:.1f}" fill="{c3}"/>'
    if frill:
        for i in range(24):
            a = i*2*math.pi/24
            s += f'<circle cx="{cx+r*math.cos(a)*.95:.1f}" cy="{cy+r*.85*math.sin(a)*.95:.1f}" r="3.2" fill="{c1}"/>'
    return s
I["kopfsalat"] = svg(rosette("#7cc84a", "#a8dc6a", "#d8f0a0"))
s = ball(32, 36, 20, "#c8e89a", "#8ab85a", False)
for k in (-12, -4, 4, 12): s += f'<path d="M{32+k} 17 Q{32+k*1.8} 36 {32+k*.6} 55" stroke="#a8d07a" stroke-width="1.5" fill="none"/>'
s += '<path d="M14 30 Q32 22 50 30 Q40 26 32 26 Q22 26 14 30Z" fill="#9ccc6a"/>' + hl(23, 26, 6, 3, .4)
I["eisbergsalat"] = svg(s)
s = ''
for (dx, c) in ((-9, "#4f9e2e"), (9, "#4f9e2e"), (-4, "#6cbc3e"), (4, "#6cbc3e"), (0, "#8ad05a")):
    s += f'<path d="M{32+dx*.5} 58 Q{32+dx*1.9} 34 {32+dx*1.4} 12 Q{32+dx*.6} 8 {32+dx*.2} 12 Q{32+dx*.1} 34 {32+dx*.2} 58Z" fill="{c}"/>'
s += '<path d="M32 58 L32 16" stroke="#e8f5c8" stroke-width="2"/>'
I["lattich"] = svg(s)
s = ''
for (x, y, a) in ((22, 34, -40), (42, 34, 40), (32, 24, 0), (26, 46, -100), (40, 46, 100), (32, 40, 180)):
    s += f'<path d="M32 40 L{32+(x-32)*.5} {40+(y-40)*.5}" stroke="#4a8a2a" stroke-width="1.5"/>'
    s += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="9" fill="#3e8e2e" transform="rotate({a} {x} {y})"/><ellipse cx="{x}" cy="{y}" rx="3" ry="6" fill="#5aae3e" transform="rotate({a} {x} {y})"/>'
I["nüsslisalat"] = svg(s)
def jag(x, y, l, ang, c, teeth=4, w=4.5):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    pts = [(x, y)]
    for i in range(1, teeth+1):
        t = i/(teeth+1)
        px, py = x+ux*l*t, y+uy*l*t
        pts.append((px+nx*w*1.7, py+ny*w*1.7)); pts.append((px+ux*2+nx*w*.6, py+uy*2+ny*w*.6))
    pts.append((x+ux*l, y+uy*l))
    for i in range(teeth, 0, -1):
        t = i/(teeth+1)
        px, py = x+ux*l*t, y+uy*l*t
        pts.append((px+ux*2-nx*w*.6, py+uy*2-ny*w*.6)); pts.append((px-nx*w*1.7, py-ny*w*1.7))
    return '<path d="M' + ' L'.join(f'{px:.1f} {py:.1f}' for px, py in pts) + f'Z" fill="{c}"/>' + f'<path d="M{x} {y} L{x+ux*l:.1f} {y+uy*l:.1f}" stroke="#2a6a1a" stroke-width="1.2"/>'
I["rucola"] = svg(jag(30, 56, 44, -100, "#3e8e2e") + jag(30, 56, 36, -125, "#4a9e34") + jag(32, 56, 36, -70, "#4a9e34"))
s = ball(32, 36, 19, "#a8173a", "#6a0a22", False)
for i, (dx, dy, rx) in enumerate(((-8, -4, 9), (8, -2, 9), (0, 8, 10), (-4, -12, 7), (6, -12, 7))):
    s += f'<path d="M{32+dx-rx} {36+dy} Q{32+dx} {36+dy-rx} {32+dx+rx} {36+dy}" stroke="#f5e0e8" stroke-width="2.4" fill="none"/>'
s += hl(24, 26, 5, 2.5)
I["cicorino"] = svg(s)
s = ''
random.seed(11)
for i in range(40):
    a = random.uniform(-2.9, -.25); l = random.uniform(14, 26)
    s += f'<path d="M32 50 L{32+l*math.cos(a):.1f} {50+l*math.sin(a):.1f}" stroke="{random.choice(["#8ac83a","#b8e05a","#d8ec8a","#6ab02a"])}" stroke-width="3" stroke-linecap="round"/>'
s += '<ellipse cx="32" cy="50" rx="8" ry="4" fill="#e8f2b8"/>'
I["endivie"] = svg(s)
s = '<path d="M20 58 Q14 30 22 12 Q32 6 42 12 Q50 30 44 58Z" fill="#d8eea8"/><path d="M22 12 Q32 6 42 12 Q46 24 46 34 Q40 22 32 22 Q24 22 18 34 Q18 22 22 12Z" fill="#a8d870"/>'
s += '<path d="M32 22 L32 58 M26 26 Q24 42 26 58 M38 26 Q40 42 38 58" stroke="#f5fbe8" stroke-width="2.2" fill="none"/>'
I["chinakohl"] = svg(s)
def spade(x, y, l, w, ang, c, d):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    bx, by = x+ux*l*.35, y+uy*l*.35; tx, ty = x+ux*l, y+uy*l
    return (f'<path d="M{x:.1f} {y:.1f} L{bx:.1f} {by:.1f}" stroke="{d}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M{bx:.1f} {by:.1f} C{bx+nx*w*1.3:.1f} {by+ny*w*1.3:.1f} {tx+nx*w*.4:.1f} {ty+ny*w*.4:.1f} {tx:.1f} {ty:.1f} C{tx-nx*w*.4:.1f} {ty-ny*w*.4:.1f} {bx-nx*w*1.3:.1f} {by-ny*w*1.3:.1f} {bx:.1f} {by:.1f}Z" fill="{c}"/>'
            f'<path d="M{bx:.1f} {by:.1f} L{tx-ux*3:.1f} {ty-uy*3:.1f}" stroke="{d}" stroke-width="1" opacity=".7"/>')
I["spinat"] = svg(spade(32, 58, 46, 9, -90, "#2e7a2a", "#1e5a1a") + spade(30, 58, 40, 8, -122, "#3a8e32", "#1e5a1a") + spade(34, 58, 40, 8, -58, "#3a8e32", "#1e5a1a"))
s = ''
for (ang, sc) in ((-118, "#e8303a"), (-90, "#f2c21a"), (-62, "#e85a9a")):
    a = math.radians(ang)
    s += f'<path d="M32 60 L{32+22*math.cos(a):.1f} {60+22*math.sin(a):.1f}" stroke="{sc}" stroke-width="4" stroke-linecap="round"/>'
    s += leaf(32+18*math.cos(a), 60+18*math.sin(a), 30, 10, ang, "#2e7a2a", sc)
I["mangold"] = svg(s)
s = '<path d="M28 60 L26 34 L38 34 L36 60Z" fill="#f5f5e8"/><path d="M26 34 L38 34 L36 60 L32 60Z" fill="#d8dcc0" opacity=".6"/>'
s += '<path d="M26 36 L18 4 L26 6 L30 34Z" fill="#2e7a3a"/><path d="M30 34 L32 2 L37 4 L35 34Z" fill="#3e8e44"/><path d="M34 36 L46 6 L52 10 L38 36Z" fill="#2e7a3a"/>'
s += '<path d="M26 34 Q32 28 38 34 L38 40 Q32 36 26 40Z" fill="#a8d080"/><path d="M28 60 l-2 3 M32 60 l0 3 M36 60 l2 3" stroke="#c8c0a0" stroke-width="1"/>'
I["lauch"] = svg(s)
s = stem(10, 54, 54, 10, "#8aa84a", 4)
for (x, y) in ((18, 46), (28, 36), (38, 26), (48, 16)):
    s += ball(x+4, y+4, 7.5, "#7ab83a", "#4a8a1f") + f'<path d="M{x} {y+4} Q{x+4} {y-1} {x+8} {y+4}" stroke="#a8d870" stroke-width="1.4" fill="none"/>'
I["rosenkohl"] = svg(s)
def cabbage(c, d, vein, crinkle=False):
    s = ball(32, 36, 21, c, d, False)
    s += f'<path d="M12 36 Q14 18 32 15 Q24 26 26 40 Q20 34 12 36Z" fill="{d}" opacity=".35"/><path d="M52 36 Q50 18 32 15 Q40 26 38 40 Q44 34 52 36Z" fill="{c}"/>'
    for (x1, y1, x2, y2) in ((32, 15, 26, 40), (32, 15, 38, 40), (26, 40, 16, 46), (38, 40, 48, 46), (26, 40, 32, 56)):
        s += f'<path d="M{x1} {y1} Q{(x1+x2)/2+3} {(y1+y2)/2} {x2} {y2}" stroke="{vein}" stroke-width="1.6" fill="none"/>'
    if crinkle: s += dots(32, 36, 18, 50, "#ffffff40", 1.4, 5)
    s += hl(22, 24, 5, 2.5, .3)
    return svg(s)
I["weisskohl"] = cabbage("#cfe8a8", "#8ab860", "#eef8dc")
I["rotkohl"] = cabbage("#7a2a7a", "#3e0a42", "#c890d8")
I["wirz"] = cabbage("#8ac84a", "#4a8a22", "#c8eaa0", True)
s = ''
for (ang, c) in ((-120, "#1e5a2a"), (-90, "#2a6e34"), (-60, "#1e5a2a")):
    a = math.radians(ang)
    s += f'<path d="M32 60 L{32+48*math.cos(a):.1f} {60+48*math.sin(a):.1f}" stroke="#5a8a4a" stroke-width="2"/>'
    for t in range(4, 46, 5):
        px, py = 32+t*math.cos(a), 60+t*math.sin(a)
        w = 8*math.sin(t/46*math.pi)+2
        s += f'<circle cx="{px-math.sin(a)*w:.1f}" cy="{py+math.cos(a)*w:.1f}" r="3.4" fill="{c}"/><circle cx="{px+math.sin(a)*w:.1f}" cy="{py-math.cos(a)*w:.1f}" r="3.4" fill="{c}"/>'
I["federkohl"] = svg(s)
s = ''
for (x2, y2) in ((18, 8), (30, 4), (42, 6), (50, 14)):
    s += f'<path d="M32 30 Q{(32+x2)/2} {(30+y2)/2+4} {x2} {y2}" stroke="#a8d07a" stroke-width="2.4" fill="none"/>' + leaf(x2, y2, 9, 4, -90+(x2-32)*2, "#5aa83a")
s += ball(32, 42, 16, "#c8e8a0", "#8ab860") + '<path d="M22 38 l-6 -3 M42 38 l6 -3 M26 52 l-4 4 M38 52 l4 4" stroke="#a8d07a" stroke-width="2" stroke-linecap="round"/>'
I["kohlrabi"] = svg(s)
s = '<path d="M14 46 Q12 30 26 28 L38 28 Q52 30 50 46 Q48 58 32 58 Q16 58 14 46Z" fill="#f2f5e2"/><path d="M50 46 Q48 58 32 58 Q44 52 44 42 Q44 32 38 28 Q52 30 50 46Z" fill="#c8d0a8" opacity=".6"/>'
for (x, a) in ((26, -105), (32, -90), (38, -75)):
    s += f'<path d="M{x} 30 L{x+20*math.cos(math.radians(a)):.1f} {30+20*math.sin(math.radians(a)):.1f}" stroke="#a8d07a" stroke-width="4" stroke-linecap="round"/>'
random.seed(4)
for i in range(26):
    a = random.uniform(-2.6, -.5); x0 = 32+18*math.cos(a)*.5; y0 = 10+random.uniform(-2, 4)
    s += f'<path d="M{x0:.1f} {y0+6:.1f} l{random.uniform(-6,6):.1f} {random.uniform(-7,-2):.1f}" stroke="#5aaa3a" stroke-width="1.3" stroke-linecap="round"/>'
I["fenchel"] = svg(s)
s = ''
for (dx, c) in ((-8, "#7ab84a"), (8, "#7ab84a"), (-3, "#8ccc5a"), (3, "#8ccc5a")):
    s += f'<path d="M{32+dx-3} 60 L{32+dx*1.4-3} 18 L{32+dx*1.4+3} 18 L{32+dx+3} 60Z" fill="{c}"/><path d="M{32+dx} 58 L{32+dx*1.4} 20" stroke="#b8e08a" stroke-width="1.2"/>'
for (x, a) in ((20, -120), (30, -95), (40, -80), (46, -60)):
    s += leaf(x, 18, 11, 4.5, a, "#4a9a2a")
I["stangensellerie"] = svg(s)
def asparagus(c, tip, d):
    s = ''
    for i, dx in enumerate((-10, -5, 0, 5, 10)):
        s += f'<path d="M{32+dx-2.6} 60 L{32+dx*.6-2.4} 14 Q{32+dx*.6} 6 {32+dx*.6+2.4} 14 L{32+dx+2.6} 60Z" fill="{c}"/>'
        s += f'<path d="M{32+dx*.6-2.4} 16 Q{32+dx*.6} 6 {32+dx*.6+2.4} 16 L{32+dx*.6} 20Z" fill="{tip}"/>'
        for y in (28, 38): s += f'<path d="M{32+dx*.7-2} {y} l2 -3 l2 3" stroke="{tip}" stroke-width="1" fill="none"/>'
    s += f'<rect x="18" y="40" width="28" height="6" rx="2" fill="{d}"/>'
    return svg(s)
I["spargel grün"] = asparagus("#7ab83a", "#4a7a2a", "#c8402a")
I["spargel weiss"] = asparagus("#f5f2e2", "#d8cfa8", "#3a6ad8")
s = ''
for row, (y, n, w) in enumerate(((44, 5, 7), (34, 4, 7), (24, 3, 6.5), (15, 2, 6))):
    for j in range(n):
        x = 32+(j-(n-1)/2)*w*1.25
        s += f'<path d="M{x-w} {y+6} Q{x} {y-8} {x+w} {y+6} Q{x} {y+2} {x-w} {y+6}Z" fill="{["#4a8a3a","#5a9a44","#6aaa50","#7ab85a"][row]}" stroke="#3a6a2a" stroke-width=".8"/>'
s += '<path d="M28 50 L28 60 L36 60 L36 50Z" fill="#6a9a4a"/>'
I["artischocken"] = svg(s)

# ---------- Kohl-Blüten ----------
s = ''
for (ang) in (-150, -30, 200, -20):
    pass
s += leaf(32, 52, 26, 9, -160, "#4a9a3a") + leaf(32, 52, 26, 9, -20, "#4a9a3a") + leaf(32, 52, 22, 8, -120, "#5aaa44") + leaf(32, 52, 22, 8, -60, "#5aaa44")
random.seed(2)
for (x, y, r) in ((24, 34, 9), (40, 34, 9), (32, 28, 10), (28, 42, 8), (38, 42, 8), (32, 36, 9)):
    s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f8f4e2"/><circle cx="{x+1.5}" cy="{y+1.5}" r="{r*.7}" fill="#e2dab8" opacity=".6"/>'
s += hl(27, 26, 5, 2.4, .6)
I["blumenkohl"] = svg(s)
s = '<path d="M32 58 L32 50" stroke="#7ab84a" stroke-width="6"/>'
for (cx, cy, h, w) in ((32, 30, 26, 14), (19, 42, 14, 8), (45, 42, 14, 8), (25, 48, 10, 6), (39, 48, 10, 6)):
    s += f'<path d="M{cx-w} {cy+h*.5} L{cx} {cy-h*.5} L{cx+w} {cy+h*.5}Z" fill="#9ad04a"/>'
    for k in range(3):
        yy = cy-h*.5+h*(k+1)/4
        ww = w*(k+1)/4
        s += f'<path d="M{cx-ww} {yy+2} l{ww/2:.1f} -3 l{ww/2:.1f} 3 l{ww/2:.1f} -3 l{ww/2:.1f} 3" stroke="#6aa02a" stroke-width="1" fill="none"/>'
I["romanesco"] = svg(s)

# ---------- Peperoni ----------
def pepper(c, d):
    s = f'<path d="M16 26 Q14 20 22 20 Q27 16 32 20 Q37 16 42 20 Q50 20 48 26 Q52 40 46 52 Q42 58 36 54 Q32 58 28 54 Q22 58 18 52 Q12 40 16 26Z" fill="{c}"/>'
    s += f'<path d="M42 20 Q50 20 48 26 Q52 40 46 52 Q42 58 36 54 Q44 44 42 30 Q42 24 38 20Z" fill="{d}" opacity=".45"/><path d="M32 22 Q30 38 32 54" stroke="{d}" stroke-width="1.5" fill="none" opacity=".5"/>'
    s += hl(23, 30, 3, 8, .4, 10) + '<path d="M32 21 Q32 12 38 8" stroke="#3e8e2e" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="32" cy="21" rx="7" ry="3" fill="#3e8e2e"/>'
    return svg(s)
I["peperoni rot"] = pepper("#e8302a", "#a0100a")
I["peperoni gelb"] = pepper("#ffcc1a", "#d89a00")
I["peperoni grün"] = pepper("#5ab83a", "#2a7a1a")

# ---------- Pilze ----------
def mush(cap, capd, stemc, gill, cx=32, cw=22, ch=14, sw=8, sh=18, cy=30, flat=False, dotsc=None):
    s = f'<path d="M{cx-sw/2} {cy} Q{cx-sw/2-2} {cy+sh} {cx-sw/2+1} {cy+sh+4} L{cx+sw/2-1} {cy+sh+4} Q{cx+sw/2+2} {cy+sh} {cx+sw/2} {cy}Z" fill="{stemc}"/>'
    s += f'<path d="M{cx-sw/2+1} {cy+sh+4} L{cx+sw/2-1} {cy+sh+4} Q{cx+sw/2+1} {cy+sh} {cx+sw/2} {cy+4} Q{cx+2} {cy+sh*.6} {cx-sw/2+1} {cy+sh+4}Z" fill="#00000018"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+1}" rx="{cw-2}" ry="3.5" fill="{gill}"/>'
    s += f'<path d="M{cx-cw} {cy} Q{cx-cw} {cy-ch*(0.8 if flat else 1.5)} {cx} {cy-ch*(0.9 if flat else 1.4)} Q{cx+cw} {cy-ch*(0.8 if flat else 1.5)} {cx+cw} {cy} Q{cx} {cy+3} {cx-cw} {cy}Z" fill="{cap}"/>'
    s += f'<path d="M{cx+cw} {cy} Q{cx+cw} {cy-ch*1.3} {cx+4} {cy-ch*1.35} Q{cx+cw*.8} {cy-ch*.6} {cx+cw*.4} {cy+1.5} Q{cx+cw*.8} {cy+1} {cx+cw} {cy}Z" fill="{capd}" opacity=".5"/>'
    if dotsc: s += dots(cx-4, cy-ch*.7, cw*.45, 8, dotsc, 1.4)
    s += hl(cx-cw*.45, cy-ch*.85, cw*.22, ch*.18, .45)
    return svg(s)
I["champignons"] = mush("#f5f2ea", "#c8c0b0", "#f2eee2", "#d8c8b0")
I["braune champignons"] = mush("#a8754a", "#6a4422", "#efe6d6", "#7a5a3a")
I["steinpilze"] = mush("#8a4a22", "#4a2208", "#efe2c2", "#e8d89a", cw=20, sw=14, sh=20, cy=28)
s = '<path d="M14 18 Q32 26 50 18 Q48 30 38 36 L36 56 L28 56 L26 36 Q16 30 14 18Z" fill="#f5b81a"/><path d="M14 18 Q32 26 50 18 Q32 32 14 18Z" fill="#d8920a"/><path d="M22 26 L30 50 M32 28 L32 52 M42 26 L34 50" stroke="#d8920a" stroke-width="1.3" fill="none"/>' + hl(22, 22, 4, 2, .5)
I["eierschwämmli"] = svg(s)
I["shiitake"] = mush("#6a3a1f", "#3a1a08", "#efe2c8", "#c8a87a", flat=True, cw=23, ch=12, dotsc="#e8d0b080")

# ---------- Mais, Hülsen, Kürbis ----------
s = '<path d="M20 58 Q8 40 18 16 Q24 30 26 50Z" fill="#7ab83a"/><path d="M44 58 Q56 40 46 16 Q40 30 38 50Z" fill="#5aa02a"/>'
s += '<ellipse cx="32" cy="32" rx="10" ry="24" fill="#ffd12a"/>'
for y in range(12, 54, 5):
    for x in (-6, -2, 2, 6):
        s += f'<circle cx="{32+x*math.sqrt(max(.1,1-((y-32)/24)**2)):.1f}" cy="{y}" r="2" fill="#f2b400"/>'
s += '<path d="M26 58 Q22 44 24 30 Q28 46 32 58Z" fill="#9ad04a"/><path d="M38 58 Q42 44 40 30 Q36 46 32 58Z" fill="#8ac83a"/>'
I["maiskolben"] = svg(s)
s = '<path d="M10 40 Q20 22 40 18 Q54 16 56 22 Q50 26 42 30 Q24 40 10 40Z" fill="#8ad04a"/><path d="M10 40 Q30 34 56 22" stroke="#5aa02a" stroke-width="1.5" fill="none"/>'
for x in (22, 32, 42): s += f'<ellipse cx="{x}" cy="{30-(x-22)*.35:.1f}" rx="4" ry="3" fill="#a8e070" opacity=".9"/>'
s += stem(56, 22, 60, 16, "#5aa02a", 2.4)
I["zuckerschoten"] = svg(s)
s = ''
for (y0, a) in ((14, 20), (22, 28), (30, 35)):
    s += f'<path d="M8 {y0} Q32 {y0+a*.3} 56 {y0+a}" stroke="#4aa02a" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M8 {y0} Q32 {y0+a*.3} 56 {y0+a}" stroke="#7ac84a" stroke-width="2" fill="none" stroke-linecap="round"/>'
I["grüne bohnen"] = svg(s)
s = ''
for (x, y, a) in ((20, 32, -50), (34, 30, -20), (44, 40, 20)):
    s += f'<g transform="rotate({a} {x} {y})"><rect x="{x-6}" y="{y-16}" width="12" height="32" rx="6" fill="#6ab83a"/>'
    for k in (-9, 0, 9): s += f'<circle cx="{x}" cy="{y+k}" r="4.6" fill="#8ad05a"/>'
    s += f'<rect x="{x-6}" y="{y-16}" width="12" height="32" rx="6" fill="#ffffff" opacity=".12"/></g>'
I["edamame"] = svg(s)
s = '<path d="M28 10 L36 10 L35 26 Q46 30 48 44 Q48 58 32 58 Q16 58 16 44 Q18 30 29 26Z" fill="#f2c88a"/><path d="M36 10 L35 26 Q46 30 48 44 Q48 58 32 58 Q44 50 42 40 Q40 30 33 26Z" fill="#c8984a" opacity=".5"/>' + hl(23, 40, 4, 6, .3, 10) + '<rect x="29" y="5" width="6" height="7" rx="2" fill="#6a8a2a"/>'
I["butternut"] = svg(s)
s = ''
for (x1, y1, x2, y2, w) in ((12, 40, 30, 34, 7), (28, 36, 46, 26, 7), (30, 36, 40, 50, 6), (44, 28, 54, 34, 5)):
    s += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#c87a2a" stroke-width="{w}" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#e89a3a" stroke-width="{w-3}" stroke-linecap="round"/>'
s += '<circle cx="18" cy="44" r="6" fill="#ff8a00"/><circle cx="18" cy="44" r="3" fill="#ffb21a"/>'
I["kurkuma frisch"] = svg(s)

# ---------- Kräuter ----------
def sprig(leafgen, stemc="#4a7a2a"):
    s = f'<path d="M32 60 Q30 36 34 8" stroke="{stemc}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    return s + leafgen
I["basilikum"] = svg(sprig(''.join(leaf(32+(i%2*2-1)*1, 52-i*9, 16-i*1.2, 7-i*.5, (-150 if i%2 else -30)+i*4, "#3ea83a", "#2a7a2a") for i in range(5)) + leaf(34, 10, 10, 5, -90, "#5ac04a")))
def parsley():
    s = ''
    for (ang) in (-125, -95, -65):
        a = math.radians(ang); ex, ey = 32+36*math.cos(a), 60+36*math.sin(a)
        s += f'<path d="M32 60 L{ex:.1f} {ey:.1f}" stroke="#5a9a3a" stroke-width="1.8"/>'
        for k in (-40, 0, 40):
            s += jag(ex, ey, 10, ang+k, "#2e8a2e", 2, 3)
    return svg(s)
I["petersilie"] = parsley()
s = ''
for i, dx in enumerate((-8, -4, 0, 4, 8)):
    s += f'<path d="M{32+dx*.4} 60 L{32+dx*1.6} 10" stroke="#3e9e2e" stroke-width="2.6" stroke-linecap="round"/>'
s += '<circle cx="45" cy="12" r="5" fill="#b07ad8"/>' + dots(45, 12, 4, 8, "#d8b0f0", 1) + '<rect x="24" y="42" width="16" height="5" rx="2" fill="#c8a06a"/>'
I["schnittlauch"] = svg(s)
def cori():
    s = '<path d="M32 60 Q30 40 32 20" stroke="#5a9a3a" stroke-width="2" fill="none"/>'
    for (x, y) in ((22, 22), (42, 22), (32, 14), (20, 38), (44, 38), (32, 30)):
        s += f'<path d="M32 {y+10 if y>20 else 26} L{x} {y}" stroke="#5a9a3a" stroke-width="1.4"/>'
        for k in range(3):
            a = k*2.1+.5
            s += f'<circle cx="{x+4*math.cos(a):.1f}" cy="{y+4*math.sin(a):.1f}" r="3.6" fill="#3ea83a"/>'
        s += f'<circle cx="{x}" cy="{y}" r="2" fill="#2a8a2a"/>'
    return svg(s)
I["koriander"] = cori()
s = '<path d="M32 60 L32 22" stroke="#5a9a3a" stroke-width="2"/>'
random.seed(8)
for i in range(70):
    a = random.uniform(-2.9, -.2); l = random.uniform(6, 22); y0 = random.uniform(16, 44)
    s += f'<path d="M32 {y0:.1f} L{32+l*math.cos(a):.1f} {y0+l*math.sin(a):.1f}" stroke="#5aaa4a" stroke-width="1" stroke-linecap="round"/>'
s += '<path d="M32 22 L20 10 M32 22 L32 6 M32 22 L44 10" stroke="#8a9a2a" stroke-width="1.2"/>'
for (x, y) in ((20, 10), (32, 6), (44, 10)): s += f'<circle cx="{x}" cy="{y}" r="3" fill="#e8d84a"/>'
I["dill"] = svg(s)
def mint():
    s = '<path d="M32 60 Q31 36 32 12" stroke="#4a8a3a" stroke-width="2.2" fill="none"/>'
    for i, (y, sz) in enumerate(((48, 13), (34, 11), (22, 9))):
        for side in (-1, 1):
            ang = -90 + side*65
            s += leaf(32, y, sz, sz*.55, ang, "#4cbf6a", "#2a8a4a")
            a = math.radians(ang)
            for t in (.35, .65):
                px, py = 32+sz*t*math.cos(a), y+sz*t*math.sin(a)
                s += f'<path d="M{px:.1f} {py:.1f} l{-math.sin(a)*3*side:.1f} {math.cos(a)*3*side:.1f}" stroke="#2a8a4a" stroke-width=".8"/>'
    s += leaf(32, 13, 9, 5, -90, "#6ad48a", "#2a8a4a")
    return svg(s)
I["minze"] = mint()
s = '<path d="M28 60 Q30 34 36 6" stroke="#6a5a3a" stroke-width="2.4" fill="none"/>'
for i in range(16):
    t = i/16; x = 28+8*t; y = 58-52*t; side = 1 if i%2 else -1
    s += leaf(x, y, 11-4*t, 1.6, -90+side*55, "#3a6e4a", None)
I["rosmarin"] = svg(s)
s = '<path d="M30 60 Q28 40 34 10" stroke="#7a6a4a" stroke-width="1.6" fill="none"/><path d="M30 44 Q20 36 16 26 M32 30 Q42 24 46 14" stroke="#7a6a4a" stroke-width="1.2" fill="none"/>'
random.seed(5)
for (x0, y0, x1, y1) in ((30, 60, 34, 10), (30, 44, 16, 26), (32, 30, 46, 14)):
    for k in range(9):
        t = k/9; x = x0+(x1-x0)*t; y = y0+(y1-y0)*t
        s += f'<ellipse cx="{x-2.5:.1f}" cy="{y:.1f}" rx="2.4" ry="1.4" fill="#6a9a5a"/><ellipse cx="{x+2.5:.1f}" cy="{y-1:.1f}" rx="2.4" ry="1.4" fill="#5a8a4a"/>'
I["thymian"] = svg(s)
s = '<path d="M32 60 L32 30" stroke="#7a9a6a" stroke-width="2.4"/>'
for (ang, l) in ((-140, 22), (-40, 22), (-115, 24), (-65, 24), (-90, 22)):
    s += leaf(32, 36 if abs(ang+90) > 30 else 30, l, 8, ang, "#9ab08a", "#6a8a5a")
s += dots(32, 24, 14, 16, "#ffffff40", 1.2, 6)
I["salbei"] = svg(s)
s = '<path d="M32 60 Q30 36 34 10" stroke="#5a7a3a" stroke-width="2" fill="none"/><path d="M31 42 L18 28 M32 30 L46 18" stroke="#5a7a3a" stroke-width="1.4"/>'
for (x, y) in ((28, 52), (36, 48), (27, 40), (37, 36), (29, 28), (35, 22), (33, 14), (18, 28), (22, 33), (46, 18), (41, 23)):
    s += f'<ellipse cx="{x}" cy="{y}" rx="4.2" ry="3.4" fill="#4a9a3a"/>'
I["oregano frisch"] = svg(s)

# Verbesserte Artischocke
s = '<defs><clipPath id="ac"><ellipse cx="32" cy="33" rx="17" ry="20"/></clipPath></defs><path d="M29 50 L28 61 L36 61 L35 50Z" fill="#6a9a4a"/>'
s += leaf(30, 50, 16, 6, 200, "#3f7a30") + leaf(34, 50, 16, 6, -20, "#3f7a30")
s += '<ellipse cx="32" cy="33" rx="17" ry="20" fill="#355f2a"/><g clip-path="url(#ac)">'
cols = ["#3f7a30", "#4a8636", "#56923f", "#62a048", "#70ae52", "#80bc5e"]
for ri, y in reversed(list(enumerate((54, 46, 38, 30, 22, 14)))):
    w = 7.5
    off = (ri % 2)*w
    x = 32-3*w*2+off
    while x < 64:
        s += f'<path d="M{x-w:.1f} {y+6} Q{x-w*.9:.1f} {y-4} {x:.1f} {y-8} Q{x+w*.9:.1f} {y-4} {x+w:.1f} {y+6}Z" fill="{cols[ri]}" stroke="#2a4e20" stroke-width="1"/>'
        s += f'<path d="M{x:.1f} {y-6} l0 -1.5" stroke="#8a4a7a" stroke-width="1.6" stroke-linecap="round"/>'
        x += 2*w
s += '</g>' + hl(25, 22, 4, 2, .25)
I["artischocken"] = svg(s)
# Verbesserte Süsskartoffel
s = '<path d="M6 34 Q10 24 24 22 Q40 20 52 28 Q60 32 58 36 Q54 44 38 46 Q20 48 10 42 Q4 38 6 34Z" fill="#c4553a"/>'
s += '<path d="M58 36 Q54 44 38 46 Q20 48 10 42 Q26 44 40 40 Q52 36 58 36Z" fill="#7a2a18" opacity=".55"/>'
s += '<path d="M20 30 q2 2 4 0 M34 27 q2 2 4 0 M44 36 q2 2 4 0 M28 40 q2 2 4 0" stroke="#8a3520" stroke-width="1.2" fill="none"/>' + hl(22, 28, 8, 2.5, .3, -8)
s += '<path d="M6 34 q-3 1 -4 4 M58 34 q3 0 4 -3" stroke="#8a3520" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
I["süsskartoffeln"] = svg(s)
open('/home/claude/build/icons/icons.json', 'w').write(json.dumps(I, ensure_ascii=False))
print(len(I))
