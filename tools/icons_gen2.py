#!/usr/bin/env python3
# Symbole für alle übrigen Kategorien. Ausgabe: icons2.json  {name: [svg, overlay-emoji or ""]}
import json, math, random

def svg(b): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' + b + '</svg>'
def sh(c, f):  # Farbe heller (f>0) / dunkler (f<0)
    c = c.lstrip('#')
    if len(c) == 3: c = ''.join(ch*2 for ch in c)
    c = c[:6]; r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    if f > 0: r, g, b = [int(x+(255-x)*f) for x in (r, g, b)]
    else: r, g, b = [int(x*(1+f)) for x in (r, g, b)]
    return '#%02x%02x%02x' % (r, g, b)
def hl(x, y, rx, ry, op=.4, rot=-25): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{op}" transform="rotate({rot} {x} {y})"/>'
def dots(cx, cy, r, n, c, rr=1, seed=1):
    random.seed(seed); s = ''
    for i in range(n):
        a = random.random()*6.283; d = r*math.sqrt(random.random())
        s += f'<circle cx="{cx+d*math.cos(a):.1f}" cy="{cy+d*math.sin(a):.1f}" r="{rr}" fill="{c}"/>'
    return s
def txt(x, y, t, c="#fff", sz=8, w=800):
    return f'<text x="{x}" y="{y}" font-family="-apple-system,Helvetica,Arial,sans-serif" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="middle">{t}</text>'

I = {}
def add(name, s, ov=""): I[name] = [svg(s), ov]

# ================= Verpackungen =================
def carton(c, top=None, band="#fff", ov=""):
    top = top or c
    s = f'<path d="M16 22 L32 14 L48 22 L48 58 L16 58Z" fill="{c}"/>'
    s += f'<path d="M40 18 L48 22 L48 58 L40 58Z" fill="{sh(c,-.25)}"/>'
    s += f'<path d="M16 22 L24 10 L40 10 L48 22 L32 14Z" fill="{sh(top,.15)}"/><path d="M24 10 L40 10 L40 6 L24 6Z" fill="{sh(top,-.1)}"/>'
    s += f'<rect x="18" y="30" width="20" height="20" rx="3" fill="{band}"/>' + hl(21, 26, 2, 6, .35, 0)
    return s
def cup(c, lid, ov="", label="#fff"):
    s = f'<path d="M14 22 L50 22 L45 58 L19 58Z" fill="{c}"/><path d="M40 22 L50 22 L45 58 L38 58Z" fill="{sh(c,-.2)}"/>'
    s += f'<ellipse cx="32" cy="22" rx="19" ry="5" fill="{lid}"/><ellipse cx="32" cy="21" rx="16" ry="3.5" fill="{sh(lid,.25)}"/>'
    s += f'<rect x="21" y="32" width="22" height="16" rx="3" fill="{label}" opacity=".95"/>' + hl(19, 34, 1.6, 8, .35, 5)
    return s
def tub(c, lid, ov="", label="#fff"):
    s = f'<path d="M10 30 L54 30 L50 54 L14 54Z" fill="{c}"/><path d="M44 30 L54 30 L50 54 L42 54Z" fill="{sh(c,-.2)}"/>'
    s += f'<ellipse cx="32" cy="30" rx="23" ry="6" fill="{lid}"/><ellipse cx="32" cy="28.5" rx="20" ry="4" fill="{sh(lid,.2)}"/>'
    s += f'<rect x="20" y="37" width="24" height="12" rx="3" fill="{label}"/>'
    return s
def jar(content, lid, label="#fff", fill=.8):
    y0 = 58-36*fill
    s = '<rect x="15" y="18" width="34" height="40" rx="7" fill="#e6f0f5" opacity=".85"/>'
    s += f'<path d="M15 {y0} L49 {y0} L49 51 Q49 58 42 58 L22 58 Q15 58 15 51Z" fill="{content}"/>'
    s += f'<rect x="13" y="10" width="38" height="10" rx="3" fill="{lid}"/><rect x="13" y="16" width="38" height="3" fill="{sh(lid,-.25)}"/>'
    if label: s += f'<rect x="19" y="30" width="26" height="18" rx="3" fill="{label}"/>'
    s += hl(19, 32, 1.8, 10, .5, 0)
    return s
def spice(powder, lid):
    s = '<rect x="20" y="20" width="24" height="38" rx="5" fill="#eaf2f6" opacity=".9"/>'
    s += f'<path d="M20 30 L44 30 L44 53 Q44 58 39 58 L25 58 Q20 58 20 53Z" fill="{powder}"/>'
    s += f'<rect x="18" y="10" width="28" height="11" rx="3" fill="{lid}"/>' + dots(32, 14.5, 7, 7, sh(lid,-.35), .9, 3)
    s += '<rect x="22" y="36" width="20" height="12" rx="2" fill="#fff"/>' + hl(23, 36, 1.4, 8, .5, 0)
    return s
def bottle(c, cap, kind="tall", label="#fff", liquid=None):
    if kind == "tall":   # Öl, Wein
        s = f'<path d="M27 6 L37 6 L37 18 Q46 22 46 32 L46 56 Q46 60 42 60 L22 60 Q18 60 18 56 L18 32 Q18 22 27 18Z" fill="{c}"/>'
        s += f'<path d="M37 18 Q46 22 46 32 L46 56 Q46 60 42 60 L38 60 Q42 40 37 18Z" fill="{sh(c,-.25)}"/><rect x="26" y="3" width="12" height="7" rx="2" fill="{cap}"/>'
        if label: s += f'<rect x="20" y="36" width="24" height="16" rx="2" fill="{label}"/>'
        s += hl(23, 34, 1.6, 9, .45, 0)
    elif kind == "squeeze":
        s = f'<path d="M20 20 Q20 14 26 14 L38 14 Q44 14 44 20 L46 54 Q46 60 40 60 L24 60 Q18 60 18 54Z" fill="{c}"/><path d="M38 14 Q44 14 44 20 L46 54 Q46 60 40 60 L38 60Z" fill="{sh(c,-.2)}"/>'
        s += f'<path d="M26 14 L28 6 L36 6 L38 14Z" fill="{cap}"/><rect x="30" y="2" width="4" height="5" rx="1" fill="{cap}"/>'
        if label: s += f'<rect x="21" y="30" width="22" height="18" rx="3" fill="{label}"/>'
        s += hl(23, 30, 1.5, 9, .45, 0)
    elif kind == "pet":
        s = f'<path d="M27 10 L37 10 L37 16 Q46 20 46 28 L46 56 Q46 60 42 60 L22 60 Q18 60 18 56 L18 28 Q18 20 27 16Z" fill="{c}" opacity=".85"/>'
        s += f'<rect x="18" y="30" width="28" height="14" fill="{label}"/><rect x="26" y="5" width="12" height="7" rx="2" fill="{cap}"/>'
        s += f'<path d="M18 48 L46 48 M18 53 L46 53" stroke="{sh(c,-.2)}" stroke-width="1.2"/>' + hl(23, 24, 1.5, 5, .6, 0)
    elif kind == "small":  # Sauce/Essig
        s = f'<path d="M28 8 L36 8 L36 20 Q44 24 44 34 L44 56 Q44 60 40 60 L24 60 Q20 60 20 56 L20 34 Q20 24 28 20Z" fill="{c}"/>'
        s += f'<path d="M36 20 Q44 24 44 34 L44 56 Q44 60 40 60 L37 60 Q40 40 36 20Z" fill="{sh(c,-.25)}"/><rect x="27" y="4" width="10" height="7" rx="2" fill="{cap}"/>'
        if label: s += f'<rect x="22" y="36" width="20" height="14" rx="2" fill="{label}"/>'
        s += hl(24, 34, 1.4, 8, .45, 0)
    elif kind == "wine":
        s = f'<path d="M28 4 L36 4 L36 20 Q44 24 44 32 L44 58 Q44 61 41 61 L23 61 Q20 61 20 58 L20 32 Q20 24 28 20Z" fill="{c}"/>'
        s += f'<path d="M36 20 Q44 24 44 32 L44 58 Q44 61 41 61 L38 61 Q41 40 36 20Z" fill="{sh(c,-.3)}"/><rect x="27.5" y="2" width="9" height="10" rx="1.5" fill="{cap}"/>'
        if label: s += f'<rect x="22" y="38" width="20" height="14" rx="1.5" fill="{label}"/>'
        s += hl(24, 34, 1.4, 9, .45, 0)
    elif kind == "beer":
        s = f'<path d="M28 4 L36 4 L36 22 Q42 26 42 34 L42 58 Q42 61 39 61 L25 61 Q22 61 22 58 L22 34 Q22 26 28 22Z" fill="{c}"/>'
        s += f'<path d="M36 22 Q42 26 42 34 L42 58 Q42 61 39 61 L37 61 Q39 40 36 22Z" fill="{sh(c,-.3)}"/><rect x="27.5" y="2" width="9" height="5" rx="1" fill="{cap}"/>'
        if label: s += f'<rect x="23" y="38" width="18" height="13" rx="1.5" fill="{label}"/>'
        s += hl(25, 34, 1.3, 8, .45, 0)
    return s
def can(c, band="#fff", lid="#c8ccd2", tall=False):
    y0, y1 = (12, 58) if tall else (20, 56)
    s = f'<rect x="16" y="{y0}" width="32" height="{y1-y0}" rx="3" fill="{c}"/><rect x="38" y="{y0}" width="10" height="{y1-y0}" fill="{sh(c,-.22)}"/>'
    s += f'<ellipse cx="32" cy="{y0}" rx="16" ry="4" fill="{lid}"/><ellipse cx="32" cy="{y0}" rx="12" ry="2.6" fill="{sh(lid,-.12)}"/><ellipse cx="32" cy="{y1}" rx="16" ry="3" fill="{sh(c,-.35)}"/>'
    if band: s += f'<rect x="16" y="{(y0+y1)/2-8}" width="32" height="16" fill="{band}"/>'
    s += hl(21, (y0+y1)/2, 1.8, (y1-y0)/3, .4, 0)
    return s
def bag(c, win=None, top=None, label=True):
    s = f'<path d="M14 16 L50 16 L52 58 L12 58Z" fill="{c}"/><path d="M42 16 L50 16 L52 58 L44 58Z" fill="{sh(c,-.2)}"/>'
    s += f'<path d="M14 16 L50 16 L50 10 L14 10Z" fill="{top or sh(c,-.15)}"/><path d="M14 13 L50 13" stroke="{sh(c,-.35)}" stroke-width="1" stroke-dasharray="2 2"/>'
    if win: s += f'<ellipse cx="32" cy="44" rx="12" ry="9" fill="{win}"/>'
    if label: s += '<rect x="20" y="22" width="24" height="12" rx="3" fill="#fff"/>'
    s += hl(18, 30, 1.6, 9, .35, 3)
    return s
def box(c, c2="#fff", tall=True):
    x0, y0, w, h = (16, 10, 28, 48) if tall else (10, 22, 40, 34)
    s = f'<path d="M{x0} {y0} L{x0+w} {y0} L{x0+w} {y0+h} L{x0} {y0+h}Z" fill="{c}"/><path d="M{x0+w} {y0} L{x0+w+8} {y0-5} L{x0+w+8} {y0+h-5} L{x0+w} {y0+h}Z" fill="{sh(c,-.28)}"/>'
    s += f'<path d="M{x0} {y0} L{x0+8} {y0-5} L{x0+w+8} {y0-5} L{x0+w} {y0}Z" fill="{sh(c,.2)}"/><rect x="{x0+4}" y="{y0+h*.3}" width="{w-8}" height="{h*.5}" rx="3" fill="{c2}"/>'
    return s
def spray(c, trig="#fff", label="#fff"):
    s = f'<path d="M20 26 L44 26 L46 58 L18 58Z" fill="{c}"/><path d="M38 26 L44 26 L46 58 L39 58Z" fill="{sh(c,-.22)}"/>'
    s += f'<path d="M24 26 L26 16 L36 16 L38 26Z" fill="{trig}"/><path d="M26 16 L26 10 L46 10 L46 15 L36 16Z" fill="{trig}"/><path d="M30 18 L26 26" stroke="{sh(trig,-.3)}" stroke-width="2"/>'
    s += f'<rect x="22" y="34" width="20" height="16" rx="3" fill="{label}"/>' + hl(23, 34, 1.4, 8, .45, 0)
    return s
def tube(c, cap="#fff", band="#fff"):
    s = f'<path d="M14 8 L50 8 L44 48 L20 48Z" fill="{c}"/><path d="M42 8 L50 8 L44 48 L39 48Z" fill="{sh(c,-.2)}"/><rect x="12" y="5" width="40" height="5" rx="1" fill="{sh(c,-.15)}"/>'
    s += f'<rect x="24" y="48" width="16" height="10" rx="2" fill="{cap}"/><rect x="21" y="18" width="20" height="16" rx="3" fill="{band}"/>'
    return s
def pump(c, head="#fff", label="#fff"):
    s = f'<rect x="18" y="24" width="28" height="34" rx="7" fill="{c}"/><rect x="38" y="24" width="8" height="34" rx="4" fill="{sh(c,-.2)}"/>'
    s += f'<rect x="28" y="14" width="8" height="10" fill="{head}"/><path d="M26 14 L44 14 L44 10 L26 10Z" fill="{head}"/><rect x="21" y="34" width="22" height="14" rx="3" fill="{label}"/>' + hl(22, 32, 1.4, 7, .45, 0)
    return s
def pills(c, c2="#fff"):
    s = box(c, c2, tall=False)
    return s
def roll(c="#fff", core="#d8c8a8", n=1):
    s = ''
    for k in range(n):
        x = 32 + (k-(n-1)/2)*20
        s += f'<rect x="{x-12}" y="16" width="24" height="40" rx="2" fill="{c}"/><rect x="{x+4}" y="16" width="8" height="40" fill="{sh(c,-.1)}"/><ellipse cx="{x}" cy="16" rx="12" ry="5" fill="{sh(c,-.04)}"/><ellipse cx="{x}" cy="16" rx="4" ry="1.8" fill="{core}"/><ellipse cx="{x}" cy="56" rx="12" ry="4" fill="{sh(c,-.15)}"/>'
    return s

# ================= Käse =================
def wedge(c, rind, holes=0, veins=None, grain=False, white_rind=False):
    s = f'<path d="M6 42 L44 18 L58 30 L58 46 L20 56Z" fill="{sh(c,-.12)}"/>'
    s += f'<path d="M6 42 L44 18 L58 30 L20 44Z" fill="{sh(c,.12)}"/><path d="M6 42 L20 44 L20 56Z" fill="{c}"/><path d="M20 44 L58 30 L58 46 L20 56Z" fill="{c}"/>'
    s += f'<path d="M20 44 L58 30 L58 33 L20 47Z" fill="{rind}"/>' if not white_rind else f'<path d="M20 44 L58 30 L58 46 L20 56Z" fill="{rind}"/><path d="M6 42 L44 18 L58 30 L20 44Z" fill="{rind}"/><path d="M6 42 L20 44 L20 56Z" fill="{c}"/>'
    if not white_rind: s += f'<path d="M58 30 L58 46 L56 46.6 L56 30.8Z" fill="{rind}"/>'
    random.seed(holes+3)
    for i in range(holes):
        x = random.uniform(26, 52); y = random.uniform(36, 48) - (x-20)*.25
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{random.uniform(2,3.6):.1f}" ry="{random.uniform(1.6,2.8):.1f}" fill="{sh(c,-.3)}"/>'
    if veins:
        for i in range(9):
            x = random.uniform(22, 54); y = random.uniform(36, 50)-(x-20)*.3
            s += f'<path d="M{x:.1f} {y:.1f} q2 -2 4 0 q2 2 4 -1" stroke="{veins}" stroke-width="1.6" fill="none"/>'
    if grain: s += dots(38, 40, 10, 22, sh(c,-.22), .7, 4)
    return s
def wheel(c, rind, cut=True, holes=0, label=None):
    s = f'<ellipse cx="32" cy="44" rx="26" ry="10" fill="{sh(rind,-.25)}"/><rect x="6" y="30" width="52" height="14" fill="{rind}"/><ellipse cx="32" cy="30" rx="26" ry="10" fill="{sh(rind,.15)}"/>'
    if cut:
        s += f'<path d="M32 30 L58 30 L58 44 L32 44Z" fill="{c}"/><path d="M32 30 L50 22.9 Q58 26 58 30Z" fill="{c}"/><path d="M32 30 L32 44" stroke="{sh(c,-.15)}" stroke-width="1"/>'
        random.seed(holes)
        for i in range(holes): s += f'<circle cx="{random.uniform(36,54):.1f}" cy="{random.uniform(33,42):.1f}" r="{random.uniform(1.2,2.2):.1f}" fill="{sh(c,-.3)}"/>'
    if label: s += f'<ellipse cx="22" cy="28" rx="8" ry="3" fill="{label}"/>'
    s += hl(16, 26, 6, 2, .35, -8)
    return s
def mozz(n=1, c="#fbfaf4"):
    s = ''
    pos = [(32, 38, 18)] if n == 1 else [(22, 42, 12), (42, 42, 12), (32, 26, 11)]
    for x, y, r in pos:
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><path d="M{x-r*.2} {y+r} A{r} {r} 0 0 0 {x+r} {y-r*.1} A{r} {r} 0 0 1 {x-r*.2} {y+r}Z" fill="#d8d6c8" opacity=".7"/>' + hl(x-r*.35, y-r*.4, r*.3, r*.16, .7)
    return s
def burrata():
    s = mozz(1) + '<path d="M26 22 Q32 10 38 22 Q34 18 32 18 Q30 18 26 22Z" fill="#f2efe2"/><path d="M27 21 L37 21" stroke="#3e8e2e" stroke-width="2.4" stroke-linecap="round"/>'
    return s
def block(c, rind=None, crumbly=False, brine=False):
    s = f'<path d="M10 28 L36 20 L56 28 L30 36Z" fill="{sh(c,.1)}"/><path d="M10 28 L30 36 L30 54 L10 46Z" fill="{c}"/><path d="M30 36 L56 28 L56 46 L30 54Z" fill="{sh(c,-.12)}"/>'
    if rind: s += f'<path d="M10 28 L30 36 L56 28 L56 30 L30 38 L10 30Z" fill="{rind}"/>'
    if crumbly: s += dots(20, 42, 7, 10, sh(c,-.15), 1, 2) + dots(43, 40, 8, 10, sh(c,-.25), 1, 3)
    if brine: s += '<path d="M8 50 Q32 62 58 48" stroke="#9ac8e8" stroke-width="2" fill="none" opacity=".7"/>'
    return s
def slices(c, n=3, holes=True):
    s = ''
    for k in range(n):
        dx, dy = k*4, -k*5
        s += f'<path d="M{10+dx} {38+dy} L{40+dx} {28+dy} L{56+dx-4} {36+dy} L{26+dx} {46+dy}Z" fill="{sh(c,-.06*(n-k))}" stroke="{sh(c,-.2)}" stroke-width=".6"/>'
    if holes: s += f'<circle cx="30" cy="27" r="2" fill="{sh(c,-.25)}"/><circle cx="40" cy="25" r="1.4" fill="{sh(c,-.25)}"/>'
    return s
def log(c, rind):
    s = f'<rect x="12" y="24" width="38" height="20" rx="10" fill="{rind}"/><ellipse cx="50" cy="34" rx="7" ry="10" fill="{c}"/>' + dots(31, 30, 12, 14, sh(rind,-.12), .9, 7) + hl(26, 28, 9, 2, .4, 0)
    return s
def tete():
    s = '<ellipse cx="32" cy="48" rx="16" ry="6" fill="#8a5a2a"/><rect x="16" y="30" width="32" height="18" fill="#a8743a"/><ellipse cx="32" cy="30" rx="16" ry="6" fill="#f2d48a"/>'
    for i in range(10):
        a = i*math.pi/5
        s += f'<path d="M32 30 Q{32+9*math.cos(a+.3):.1f} {30+3.6*math.sin(a+.3):.1f} {32+14*math.cos(a):.1f} {30+5.4*math.sin(a):.1f}" stroke="#e2b85a" stroke-width="1.6" fill="none"/>'
    s += '<path d="M28 8 Q36 16 32 24 Q40 20 44 26 Q36 30 30 26 Q24 22 28 8Z" fill="#f5dc96"/>' + '<rect x="31" y="14" width="2" height="18" fill="#9aa0a8"/>'
    return s
def fondue():
    s = '<path d="M12 30 L52 30 Q52 54 32 54 Q12 54 12 30Z" fill="#c8402a"/><path d="M42 30 L52 30 Q52 54 32 54 Q46 48 42 30Z" fill="#8a2a1a" opacity=".5"/><ellipse cx="32" cy="30" rx="20" ry="5" fill="#f5d46a"/><path d="M52 34 L60 32" stroke="#6a3a1a" stroke-width="3" stroke-linecap="round"/>'
    s += '<path d="M40 30 L52 6" stroke="#9aa0a8" stroke-width="1.6"/><rect x="48" y="8" width="7" height="6" rx="2" fill="#e8c88a" transform="rotate(-25 51 11)"/>'
    return s
def portions():
    s = ''
    for (x, a) in ((22, -10), (40, 15)):
        s += f'<g transform="rotate({a} {x} 40)"><path d="M{x-12} 48 L{x} 26 L{x+12} 48Z" fill="#e8e2d0"/><path d="M{x-12} 48 L{x} 26 L{x+12} 48Z" fill="none" stroke="#c8402a" stroke-width="2.4"/><path d="M{x-8} 44 L{x+8} 44" stroke="#c8402a" stroke-width="3"/></g>'
    return s

# ================= Brot & Gebäck =================
def loaf(c, crust, shape="round", scores=3, flour=False, seeds=None):
    if shape == "round":
        s = f'<ellipse cx="32" cy="44" rx="25" ry="10" fill="{sh(crust,-.25)}"/><path d="M7 42 Q7 18 32 18 Q57 18 57 42 Q57 48 32 48 Q7 48 7 42Z" fill="{crust}"/>'
        for k in range(scores):
            x = 32+(k-(scores-1)/2)*10
            s += f'<path d="M{x-5} {26} Q{x} {32} {x+5} {38}" stroke="{c}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
    else:  # long
        s = f'<path d="M4 44 Q4 26 22 24 L44 24 Q60 26 60 44 Q60 50 32 50 Q4 50 4 44Z" fill="{crust}"/><path d="M4 44 Q32 52 60 44 Q60 50 32 50 Q4 50 4 44Z" fill="{sh(crust,-.25)}"/>'
        for k in range(scores):
            x = 32+(k-(scores-1)/2)*12
            s += f'<path d="M{x-6} 30 L{x+6} 38" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/>'
    if flour: s += dots(32, 30, 18, 40, "#ffffffaa", .8, 5)
    if seeds: s += dots(32, 32, 18, 34, seeds, 1.1, 6)
    s += hl(20, 28, 7, 2.5, .3)
    return s
def baguette(crust="#d8963a", c="#f5dfae", thin=False):
    w = 6 if thin else 9
    s = f'<path d="M6 50 Q4 44 10 40 L50 14 Q58 10 60 16 Q62 22 56 26 L16 52 Q10 56 6 50Z" fill="{crust}"/>'
    s += f'<path d="M6 50 Q10 56 16 52 L56 26 Q62 22 60 16 Q58 24 50 28 L12 52Z" fill="{sh(crust,-.25)}"/>'
    for k in range(4):
        x = 18+k*10; y = 44-k*7
        s += f'<path d="M{x-3} {y-3} L{x+5} {y-5}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
    return s
def braid(c="#d88a2a"):
    s = ''
    for k in range(5):
        x = 12+k*10
        s += f'<ellipse cx="{x}" cy="32" rx="8" ry="10" fill="{sh(c,.05*(k%2))}" transform="rotate({35 if k%2 else -35} {x} 32)"/><ellipse cx="{x}" cy="44" rx="8" ry="8" fill="{sh(c,-.1)}" transform="rotate({-35 if k%2 else 35} {x} 44)"/>'
    s += hl(20, 28, 5, 2, .45) + hl(40, 28, 5, 2, .45)
    return s
def croissant(c="#e0952a", choc=False, pretzel=False):
    s = ''
    for i, (x, y, rx, ry, a) in enumerate(((14, 44, 7, 6, -40), (22, 34, 9, 9, -20), (32, 30, 10, 11, 0), (42, 34, 9, 9, 20), (50, 44, 7, 6, 40))):
        s += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{sh(c,-.1 if i%2 else .05)}" transform="rotate({a} {x} {y})"/>'
    for x in (22, 32, 42): s += f'<path d="M{x-5} {30 if x==32 else 32} Q{x} {38} {x+5} {30 if x==32 else 32}" stroke="{sh(c,-.3)}" stroke-width="1.2" fill="none"/>'
    if choc: s += '<path d="M24 30 Q32 22 40 30" stroke="#5a2a10" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if pretzel: s += dots(32, 34, 14, 10, "#fff", 1.1, 3)
    s += hl(28, 25, 5, 2, .45, 0)
    return s
def pretzel(c="#8a4a1a"):
    s = f'<path d="M32 46 C10 56 4 30 16 22 C26 16 36 30 32 46 C28 30 38 16 48 22 C60 30 54 56 32 46Z" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M20 50 L44 50" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' + dots(32, 36, 20, 14, "#fff", 1.1, 4)
    return s
def roll_(c="#e0a050", cut=True, flour=False, seeds=None, shape="round"):
    if shape == "round":
        s = f'<ellipse cx="32" cy="38" rx="20" ry="16" fill="{c}"/><path d="M12 40 Q32 60 52 40 Q52 54 32 54 Q12 54 12 40Z" fill="{sh(c,-.25)}"/>'
        if cut: s += f'<path d="M20 30 Q32 40 44 30" stroke="{sh(c,.45)}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    else:
        s = f'<ellipse cx="32" cy="38" rx="22" ry="12" fill="{c}"/><path d="M10 40 Q32 56 54 40 Q54 50 32 50 Q10 50 10 40Z" fill="{sh(c,-.25)}"/><path d="M14 38 L50 38" stroke="{sh(c,.4)}" stroke-width="3" stroke-linecap="round"/>'
    if flour: s += dots(32, 32, 14, 30, "#ffffffaa", .8, 2)
    if seeds: s += dots(32, 32, 14, 22, seeds, 1.1, 3)
    s += hl(24, 30, 5, 2, .4)
    return s
def toast(c="#f5dcae", crust="#c8843a", n=2, dark=False):
    s = ''
    for k in range(n):
        dx = (k-(n-1)/2)*10; dy = k*3
        s += f'<path d="M{18+dx} {56+dy-6} L{18+dx} {26+dy} Q{12+dx} {12+dy} {32+dx} {12+dy} Q{52+dx} {12+dy} {46+dx} {26+dy} L{46+dx} {56+dy-6}Z" fill="{crust}"/><path d="M{21+dx} {53+dy-6} L{21+dx} {27+dy} Q{17+dx} {15+dy} {32+dx} {15+dy} Q{47+dx} {15+dy} {43+dx} {27+dy} L{43+dx} {53+dy-6}Z" fill="{sh(c,-.12) if dark else c}"/>'
    if dark: s += dots(34, 34, 8, 12, "#a07040", 1, 3)
    return s
def flat(c="#f2d8a0", spots="#c88a3a", n=1, fold=False):
    s = ''
    for k in range(n):
        y = 40 - k*5
        s += f'<ellipse cx="32" cy="{y}" rx="26" ry="11" fill="{sh(c,-.05*k)}"/><ellipse cx="32" cy="{y+2}" rx="26" ry="10" fill="{sh(c,-.2)}" opacity=".35"/>'
    s += dots(32, 40-5*(n-1), 18, 14, spots, 1.6, 8)
    return s
def dough(c, wrap="#2a7ad8"):
    s = f'<rect x="10" y="22" width="44" height="24" rx="12" fill="{wrap}"/><rect x="10" y="22" width="44" height="8" rx="4" fill="{sh(wrap,.2)}"/><ellipse cx="54" cy="34" rx="5" ry="12" fill="{c}"/><path d="M54 24 Q50 34 54 44" stroke="{sh(c,-.25)}" stroke-width="1.4" fill="none"/>'
    return s
def cake(c="#f2c26a", top="#fff", slice_=True, cream=False, carrot=False):
    s = f'<path d="M8 36 L40 24 L58 32 L26 46Z" fill="{top}"/><path d="M8 36 L26 46 L26 58 L8 48Z" fill="{c}"/><path d="M26 46 L58 32 L58 44 L26 58Z" fill="{sh(c,-.15)}"/>'
    if cream: s += f'<path d="M8 42 L26 52 L58 38" stroke="#fff8e0" stroke-width="3" fill="none"/>'
    if carrot: s += '<path d="M30 30 L38 28" stroke="#ff8a1a" stroke-width="3" stroke-linecap="round"/><path d="M38 28 l3 -3 M38 28 l4 0" stroke="#3e9e2e" stroke-width="1.5"/>'
    return s
def cookie(c="#e0a050", chips=None, ring=False, n=1):
    s = ''
    for k in range(n):
        x = 32+(k-(n-1)/2)*14; y = 36-k*3
        s += f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/><path d="M{x-17} {y} A17 17 0 0 0 {x+17} {y} A17 14 0 0 1 {x-17} {y}Z" fill="{sh(c,-.2)}"/>'
        if ring: s += f'<circle cx="{x}" cy="{y}" r="5" fill="#ffffff00" stroke="{sh(c,-.2)}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="4" fill="#f5f7f9"/>'
    if chips: s += dots(32, 34, 13, 9, chips, 2, 6)
    s += hl(26, 27, 6, 2.5, .3)
    return s
def donut(c="#e8a85a", glaze="#f28ab8", filled=False):
    if filled:
        s = f'<ellipse cx="32" cy="38" rx="22" ry="17" fill="{c}"/><path d="M10 38 Q32 58 54 38 Q54 52 32 55 Q10 52 10 38Z" fill="{sh(c,-.2)}"/><ellipse cx="32" cy="38" rx="22" ry="4" fill="#fff8f0" opacity=".9"/>' + dots(32, 28, 14, 30, "#ffffff", .9, 3)
        return s
    s = f'<circle cx="32" cy="36" r="22" fill="{c}"/><path d="M12 30 Q14 14 32 14 Q50 14 52 30 Q48 40 44 34 Q40 44 34 38 Q28 44 24 36 Q18 42 12 30Z" fill="{glaze}"/><circle cx="32" cy="34" r="7" fill="#f5f7f9"/>'
    random.seed(2)
    for i in range(10):
        x, y = random.uniform(16, 48), random.uniform(18, 30)
        s += f'<rect x="{x:.1f}" y="{y:.1f}" width="4" height="1.4" rx=".7" fill="{random.choice(["#fff","#5ac8fa","#ffd60a","#34c759"])}" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})"/>'
    return s
def muffin(c="#8a5a2a", paper="#f28ab8", chips=True):
    s = f'<path d="M14 34 L50 34 L46 58 L18 58Z" fill="{paper}"/>'
    for x in range(18, 48, 5): s += f'<path d="M{x} 34 L{x+1} 58" stroke="{sh(paper,-.2)}" stroke-width="1.2"/>'
    s += f'<path d="M10 36 Q8 14 32 12 Q56 14 54 36 Q32 42 10 36Z" fill="{c}"/>' + (dots(32, 26, 14, 12, "#3a1a08", 1.6, 4) if chips else '') + hl(22, 22, 6, 2.5, .3)
    return s

# ================= Fleisch & Fisch =================
def steak(c="#c8343a", fat="#f5e6d8", bone=False):
    s = f'<path d="M10 34 Q8 18 26 16 Q44 12 54 24 Q60 36 50 46 Q38 56 22 52 Q10 48 10 34Z" fill="{fat}"/><path d="M14 34 Q13 22 27 20 Q42 17 50 27 Q55 36 47 43 Q37 51 24 48 Q14 45 14 34Z" fill="{c}"/>'
    s += f'<path d="M20 30 Q30 26 40 32 M24 40 Q34 36 44 40" stroke="{fat}" stroke-width="1.6" fill="none" opacity=".8"/>'
    if bone: s += '<path d="M46 40 L58 52" stroke="#f5efe2" stroke-width="6" stroke-linecap="round"/><circle cx="58" cy="52" r="4" fill="#f5efe2"/>'
    s += hl(26, 26, 7, 2.5, .3)
    return s
def mince(c="#c8505a"):
    s = f'<ellipse cx="32" cy="48" rx="26" ry="8" fill="#e8eaee"/><path d="M10 46 Q12 26 32 24 Q52 26 54 46Z" fill="{c}"/>'
    random.seed(9)
    for i in range(60):
        x = random.uniform(14, 50); y = random.uniform(28, 46)
        if (x-32)**2/400 + (y-46)**2/400 < 1:
            s += f'<path d="M{x:.1f} {y:.1f} q1.5 -1.5 3 0" stroke="{random.choice([sh(c,-.25), sh(c,.25), "#f2d0c8"])}" stroke-width="1.4" fill="none"/>'
    return s
def roast(c="#a8502a", string="#f5efe2"):
    s = f'<ellipse cx="32" cy="38" rx="26" ry="16" fill="{c}"/><path d="M6 38 Q32 62 58 38 Q58 52 32 54 Q6 52 6 38Z" fill="{sh(c,-.3)}"/>'
    for x in (18, 28, 38, 48): s += f'<path d="M{x} 23 Q{x-3} 38 {x} 53" stroke="{string}" stroke-width="2" fill="none"/>'
    s += hl(22, 30, 8, 3, .3)
    return s
def ribs(c="#b8502a"):
    s = f'<path d="M8 26 Q32 18 56 26 L54 48 Q32 54 10 48Z" fill="{c}"/><path d="M10 44 Q32 52 54 44 L54 48 Q32 54 10 48Z" fill="{sh(c,-.3)}"/>'
    for x in (16, 26, 36, 46): s += f'<path d="M{x} 22 L{x+2} 52" stroke="#f5efe2" stroke-width="3.4" stroke-linecap="round"/>'
    s += f'<path d="M8 30 Q32 22 56 30" stroke="#8a2a10" stroke-width="2" fill="none" opacity=".6"/>'
    return s
def schnitzel(c="#d8963a"):
    s = f'<path d="M8 36 Q6 22 24 20 Q40 16 52 24 Q60 32 54 42 Q44 52 26 50 Q8 48 8 36Z" fill="{c}"/>' + dots(32, 34, 20, 50, sh(c,-.22), 1, 3) + dots(32, 34, 20, 20, sh(c,.3), .9, 5)
    s += '<path d="M46 16 L58 10 L56 20Z" fill="#ffe03a"/>'
    return s
def breast(c="#f5c8b8"):
    s = f'<path d="M8 38 Q10 20 30 18 Q50 18 56 30 Q58 44 40 50 Q20 54 8 38Z" fill="{c}"/><path d="M8 38 Q20 54 40 50 Q58 44 56 30 Q54 46 36 47 Q18 48 8 38Z" fill="{sh(c,-.15)}"/>'
    s += f'<path d="M18 32 Q32 26 46 30" stroke="{sh(c,-.12)}" stroke-width="1.4" fill="none"/>' + hl(26, 26, 8, 2.5, .4)
    return s
def drum(c="#d8843a", n=1, wing=False):
    s = ''
    for k in range(n):
        x0 = 24 + k*14; y0 = 34 - k*6
        if wing:
            s += f'<path d="M{x0-14} {y0+4} Q{x0-12} {y0-10} {x0} {y0-8} Q{x0+14} {y0-6} {x0+12} {y0+6} Q{x0} {y0+12} {x0-14} {y0+4}Z" fill="{sh(c,-.05*k)}"/>'
        else:
            s += f'<path d="M{x0-12} {y0} Q{x0-12} {y0-16} {x0+2} {y0-14} Q{x0+16} {y0-10} {x0+10} {y0+4} L{x0+20} {y0+16}" fill="{sh(c,-.05*k)}" stroke="none"/><path d="M{x0+10} {y0+4} L{x0+20} {y0+16}" stroke="#f5efe2" stroke-width="5" stroke-linecap="round"/><circle cx="{x0+21}" cy="{y0+17}" r="3.5" fill="#f5efe2"/><path d="M{x0-12} {y0} Q{x0-6} {y0+10} {x0+10} {y0+4} Q{x0+16} {y0-10} {x0+2} {y0-14} Q{x0-12} {y0-16} {x0-12} {y0}Z" fill="{sh(c,-.05*k)}"/>'
        s += hl(x0-4, y0-8, 4, 2, .4)
    return s
def chicken(c="#e09a4a"):
    s = f'<ellipse cx="32" cy="38" rx="22" ry="15" fill="{c}"/><path d="M10 38 Q32 60 54 38 Q54 52 32 53 Q10 52 10 38Z" fill="{sh(c,-.3)}"/>'
    s += f'<path d="M12 30 Q4 22 10 18 Q14 22 16 28Z M52 30 Q60 22 54 18 Q50 22 48 28Z" fill="{c}"/><circle cx="9" cy="18" r="3" fill="#f5efe2"/><circle cx="55" cy="18" r="3" fill="#f5efe2"/>' + hl(26, 30, 8, 3, .35)
    return s
def duck(c="#b86a3a"):
    s = chicken(c) + '<path d="M44 30 Q52 20 56 26" stroke="#5a3a1a" stroke-width="0" fill="none"/>' + dots(32, 36, 14, 16, sh(c,-.3), .9, 7)
    return s
def bacon(c="#d8505a", fat="#f8e2da", n=3):
    s = ''
    for k in range(n):
        y = 22 + k*12
        s += f'<path d="M6 {y} Q16 {y-6} 26 {y} Q36 {y+6} 46 {y} Q54 {y-5} 60 {y} L60 {y+8} Q54 {y+3} 46 {y+8} Q36 {y+14} 26 {y+8} Q16 {y+2} 6 {y+8}Z" fill="{c}"/>'
        s += f'<path d="M6 {y+3} Q16 {y-3} 26 {y+3} Q36 {y+9} 46 {y+3} Q54 {y-2} 60 {y+3}" stroke="{fat}" stroke-width="2" fill="none"/>'
    return s
def hamslice(c="#f2a0a8", fat="#fbeee8", n=2, dark=False):
    s = ''
    for k in range(n):
        x, y = 30+k*6, 40-k*8
        s += f'<ellipse cx="{x}" cy="{y}" rx="22" ry="13" fill="{fat}"/><ellipse cx="{x+1}" cy="{y}" rx="19" ry="10.5" fill="{sh(c,-.05*k)}"/>'
        if dark: s += f'<path d="M{x-10} {y-2} q6 -3 12 0 q6 3 10 -1" stroke="{fat}" stroke-width="1.6" fill="none"/>'
    return s
def salami(c="#a8283a", fat="#f5e2d8", n=3, peppers=False):
    s = ''
    for k in range(n):
        x, y = 18+k*14, 42-k*8
        s += f'<circle cx="{x}" cy="{y}" r="13" fill="{sh(c,-.3)}"/><circle cx="{x}" cy="{y}" r="11.5" fill="{c}"/>' + dots(x, y, 9, 14, fat, 1.3, k+1)
        if peppers: s += dots(x, y, 9, 5, "#2a1a1a", .9, k+7)
    return s
def sausage(c="#d8763a", n=1, ends=False, curve=False, white=False):
    s = ''
    for k in range(n):
        y = 32 + (k-(n-1)/2)*14
        if curve:
            s += f'<path d="M10 {y+8} Q32 {y-14} 54 {y+8}" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M14 {y+4} Q32 {y-12} 50 {y+4}" stroke="#fff" stroke-width="2" fill="none" opacity=".35" stroke-linecap="round"/>'
        else:
            s += f'<rect x="8" y="{y-6}" width="48" height="12" rx="6" fill="{c}"/><rect x="12" y="{y-4}" width="38" height="3" rx="1.5" fill="#fff" opacity=".35"/>'
            if ends: s += f'<path d="M8 {y} l-4 -3 M8 {y} l-4 3 M56 {y} l4 -3 M56 {y} l4 3" stroke="{sh(c,-.3)}" stroke-width="1.6"/>'
            if c == "#c8503a": s += f'<path d="M20 {y-6} l-3 12 M30 {y-6} l-3 12 M40 {y-6} l-3 12" stroke="#f5e2c8" stroke-width="1.4"/>'
    return s
def fish(c="#7a9ab8", belly="#dfe8f0", spots=None, fillet=False):
    if fillet:
        s = f'<path d="M6 36 Q14 20 36 20 Q54 22 58 32 Q54 46 36 48 Q14 50 6 36Z" fill="{c}"/>'
        for x in range(16, 54, 6): s += f'<path d="M{x} 23 Q{x+4} 34 {x} 46" stroke="{sh(c,.35)}" stroke-width="1.6" fill="none"/>'
        return s + hl(26, 27, 8, 2.5, .35)
    s = f'<path d="M6 34 Q18 18 38 20 Q52 22 56 34 Q52 46 38 48 Q18 50 6 34Z" fill="{c}"/><path d="M6 34 Q18 46 38 46 Q52 44 56 34 Q52 48 38 48 Q18 50 6 34Z" fill="{belly}"/>'
    s += f'<path d="M54 34 L62 24 L62 44Z" fill="{sh(c,-.2)}"/><circle cx="16" cy="31" r="2.6" fill="#fff"/><circle cx="16" cy="31" r="1.3" fill="#1a1a1a"/><path d="M22 26 Q26 34 22 42" stroke="{sh(c,-.3)}" stroke-width="1.4" fill="none"/>'
    if spots: s += dots(38, 30, 10, 14, spots, 1, 5)
    return s + hl(32, 26, 9, 2.4, .4, -5)
def shrimp(c="#ff8a6a", n=1):
    s = ''
    for k in range(n):
        dx = k*12; dy = k*6
        s += f'<path d="M{44+dx} {20+dy} Q{58+dx} {30+dy} {48+dx} {44+dy} Q{36+dx} {54+dy} {22+dx} {46+dy}" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>'
        for t in range(4): s += f'<path d="M{46+dx-t*5} {26+dy+t*6} l7 -2" stroke="{sh(c,-.25)}" stroke-width="1.4"/>'
        s += f'<path d="M{20+dx} {46+dy} l-8 -4 l2 8Z" fill="{sh(c,-.15)}"/><circle cx="{44+dx}" cy="{22+dy}" r="1.5" fill="#1a1a1a"/>'
    return s
def squid(c="#f2c8c8"):
    s = f'<path d="M32 6 Q48 20 44 40 L20 40 Q16 20 32 6Z" fill="{c}"/>'
    for x in (22, 27, 32, 37, 42): s += f'<path d="M{x} 40 Q{x-4} 50 {x+1} 60" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    s += '<circle cx="27" cy="34" r="2" fill="#1a1a1a"/><circle cx="37" cy="34" r="2" fill="#1a1a1a"/>' + dots(32, 22, 8, 8, sh(c,-.2), 1, 3)
    return s
def mussel(c="#2a2a4a"):
    s = ''
    for (x, a) in ((24, -20), (40, 20)):
        s += f'<path d="M{x} 54 Q{x-14} 34 {x} 12 Q{x+14} 34 {x} 54Z" fill="{c}" transform="rotate({a} {x} 34)"/><path d="M{x} 50 Q{x-8} 34 {x} 18" stroke="#6a6a9a" stroke-width="1.4" fill="none" transform="rotate({a} {x} 34)"/>'
    return s + hl(22, 28, 2, 7, .3, -20)
def lobster(c="#d8302a"):
    s = f'<ellipse cx="32" cy="36" rx="9" ry="16" fill="{c}"/><path d="M32 52 L24 60 L40 60Z" fill="{sh(c,-.2)}"/>'
    s += f'<path d="M26 24 Q14 18 12 8 M38 24 Q50 18 52 8" stroke="{c}" stroke-width="3" fill="none"/><ellipse cx="11" cy="10" rx="6" ry="8" fill="{c}"/><ellipse cx="53" cy="10" rx="6" ry="8" fill="{c}"/>'
    for y in (36, 42, 48): s += f'<path d="M24 {y} L40 {y}" stroke="{sh(c,-.25)}" stroke-width="1.4"/>'
    return s
def vegpack(c="#3aa85a", ov=""):
    s = f'<rect x="8" y="22" width="48" height="32" rx="6" fill="#eef5ea"/><rect x="8" y="22" width="48" height="10" rx="5" fill="{c}"/><rect x="12" y="34" width="40" height="16" rx="4" fill="#fff"/>'
    return s

# ================= Pasta, Reis, Getreide =================
def spaghetti(c="#f2cc6a", thin=False):
    s = f'<path d="M14 60 L22 4 M18 60 L26 4 M22 60 L30 4 M26 60 L34 4 M30 60 L38 4 M34 60 L42 4 M38 60 L46 4 M42 60 L50 4" stroke="{c}" stroke-width="{1.5 if thin else 2.4}" stroke-linecap="round"/>'
    s += f'<rect x="16" y="28" width="32" height="8" rx="2" fill="#2a7ad8" transform="rotate(8 32 32)"/>'
    return s
def penne(c="#f2c25a", n=4, ridged=True):
    s = ''
    for k, (x, y, a) in enumerate(((20, 22, -30), (40, 24, 25), (22, 44, 20), (44, 44, -25))[:n]):
        s += f'<g transform="rotate({a} {x} {y})"><path d="M{x-12} {y-5} L{x+8} {y-5} L{x+12} {y+5} L{x-8} {y+5}Z" fill="{c}"/><ellipse cx="{x+10}" cy="{y}" rx="2.5" ry="5" fill="{sh(c,-.3)}"/>'
        if ridged:
            for t in range(-8, 9, 4): s += f'<path d="M{x+t} {y-5} l2 10" stroke="{sh(c,-.15)}" stroke-width="1"/>'
        s += '</g>'
    return s
def fusilli(c="#f2c25a"):
    s = ''
    for (x, a) in ((22, -15), (42, 15)):
        s += f'<g transform="rotate({a} {x} 34)">'
        for k in range(6):
            y = 12+k*7
            s += f'<path d="M{x-7} {y} Q{x} {y-4} {x+7} {y+4} Q{x} {y+8} {x-7} {y+4}Z" fill="{sh(c,-.08*(k%2))}"/>'
        s += '</g>'
    return s
def farfalle(c="#f2c25a"):
    s = ''
    for (x, y, sc) in ((22, 26, 1), (42, 40, 1)):
        s += f'<path d="M{x} {y} L{x-14} {y-10} Q{x-17} {y} {x-14} {y+10}Z M{x} {y} L{x+14} {y-10} Q{x+17} {y} {x+14} {y+10}Z" fill="{c}"/><ellipse cx="{x}" cy="{y}" rx="3" ry="5" fill="{sh(c,-.2)}"/>'
        s += f'<path d="M{x-12} {y-7} l0 14 M{x+12} {y-7} l0 14" stroke="{sh(c,-.2)}" stroke-width="1" stroke-dasharray="1.5 1.5"/>'
    return s
def hoernli(c="#f2c25a"):
    s = ''
    for (x, y, a) in ((20, 22, 0), (42, 22, 60), (24, 44, 120), (44, 44, -40)):
        s += f'<path d="M{x-8} {y+4} Q{x-8} {y-10} {x+8} {y-8}" stroke="{c}" stroke-width="8" fill="none" transform="rotate({a} {x} {y})" stroke-linecap="butt"/><ellipse cx="{x+8}" cy="{y-8}" rx="2" ry="4" fill="{sh(c,-.3)}" transform="rotate({a} {x} {y})"/>'
    return s
def sheets(c="#f2d27a", wavy=True):
    s = ''
    for k in range(3):
        y = 22 + k*8
        s += f'<path d="M{8+k*3} {y} L{48+k*3} {y-8} L{56+k*3} {y+12} L{16+k*3} {y+20}Z" fill="{sh(c,-.06*k)}" stroke="{sh(c,-.2)}" stroke-width=".6"/>'
    if wavy: s += f'<path d="M14 44 q3 3 6 0 q3 -3 6 0 q3 3 6 0" stroke="{sh(c,-.25)}" stroke-width="1.4" fill="none"/>'
    return s
def tubes(c="#f2d27a"):
    s = ''
    for (x, y) in ((16, 40), (32, 34), (48, 40)):
        s += f'<rect x="{x-6}" y="{y-16}" width="12" height="32" rx="3" fill="{c}"/><ellipse cx="{x}" cy="{y-16}" rx="6" ry="2.5" fill="{sh(c,-.35)}"/>'
    return s
def grains(c="#f2d27a", shape="rice", n=36, pile=True):
    s = f'<path d="M6 54 Q32 18 58 54Z" fill="{sh(c,-.12)}"/>' if pile else ''
    random.seed(n)
    for i in range(n):
        x = random.uniform(12, 52); y = random.uniform(34, 54)
        if pile and y < 54 - (26 - abs(x-32))*1.3: continue
        if shape == "rice": s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="2.8" ry="1.2" fill="{c}" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})"/>'
        else: s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{c}"/>'
    return s
def ravioli(c="#f2d27a", n=4, tort=False):
    s = ''
    for (x, y) in ((20, 24), (44, 24), (20, 46), (44, 46))[:n]:
        if tort:
            s += f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/><circle cx="{x}" cy="{y}" r="4" fill="#f5f7f9"/><path d="M{x-10} {y} Q{x} {y+6} {x+10} {y}" stroke="{sh(c,-.2)}" stroke-width="1.4" fill="none"/>'
        else:
            s += f'<rect x="{x-10}" y="{y-10}" width="20" height="20" rx="2" fill="{c}"/><rect x="{x-6}" y="{y-6}" width="12" height="12" rx="4" fill="{sh(c,.2)}"/><rect x="{x-10}" y="{y-10}" width="20" height="20" rx="2" fill="none" stroke="{sh(c,-.2)}" stroke-width="1.6" stroke-dasharray="2 1.5"/>'
    return s
def gnocchi(c="#f2dc9a"):
    s = ''
    for (x, y) in ((18, 26), (34, 22), (48, 30), (22, 42), (38, 40), (30, 54)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6.5" fill="{c}"/>'
        for t in (-4, 0, 4): s += f'<path d="M{x+t} {y-5} l0 10" stroke="{sh(c,-.2)}" stroke-width="1.1"/>'
    return s
def spaetzli(c="#f2c84a"):
    s = ''
    random.seed(4)
    for i in range(22):
        x, y = random.uniform(12, 52), random.uniform(20, 52)
        s += f'<path d="M{x:.1f} {y:.1f} q{random.uniform(3,6):.1f} {random.uniform(-3,3):.1f} {random.uniform(6,10):.1f} {random.uniform(-2,2):.1f}" stroke="{c}" stroke-width="4.5" stroke-linecap="round" fill="none"/>'
    return s
def nest(c="#f2c84a"):
    s = f'<ellipse cx="32" cy="38" rx="24" ry="16" fill="{sh(c,-.15)}"/>'
    random.seed(3)
    for i in range(16):
        a = random.uniform(0, 6.28)
        s += f'<ellipse cx="32" cy="38" rx="{random.uniform(8,22):.1f}" ry="{random.uniform(5,14):.1f}" fill="none" stroke="{c}" stroke-width="1.8" transform="rotate({math.degrees(a):.0f} 32 38)"/>'
    return s
def cereal(c="#d8a050", kind="flakes"):
    s = '<path d="M6 34 L58 34 Q56 58 32 58 Q8 58 6 34Z" fill="#fff"/><path d="M40 34 L58 34 Q56 58 32 58 Q48 52 40 34Z" fill="#d8dce2"/>'
    random.seed(5)
    for i in range(18):
        x, y = random.uniform(12, 52), random.uniform(24, 36)
        if kind == "flakes": s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4.5" ry="3" fill="{c}" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})"/>'
        elif kind == "oats": s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3" ry="2" fill="{c}"/>'
        else: s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{random.choice([c, "#8a3a1a", "#f2d27a", "#c84a3a"])}"/>'
    s += '<ellipse cx="32" cy="34" rx="26" ry="3" fill="#f5f7f9" opacity=".25"/>'
    return s
def sugar(c="#fff", cubes=True):
    s = ''
    if cubes:
        for (x, y) in ((22, 40), (40, 40), (31, 26)):
            s += f'<path d="M{x-8} {y-4} L{x} {y-8} L{x+8} {y-4} L{x} {y}Z" fill="{c}"/><path d="M{x-8} {y-4} L{x} {y} L{x} {y+10} L{x-8} {y+6}Z" fill="{sh(c,-.08)}"/><path d="M{x} {y} L{x+8} {y-4} L{x+8} {y+6} L{x} {y+10}Z" fill="{sh(c,-.18)}"/>' + dots(x, y, 6, 6, sh(c,-.25), .6, x)
    return s
def honey(c="#f2a81a"):
    s = jar(c, "#c8843a", label=None, fill=.9) + '<path d="M44 4 L44 26" stroke="#c8843a" stroke-width="3"/><ellipse cx="44" cy="28" rx="4" ry="3" fill="#c8843a"/>'
    for y in (36, 44): s += f'<path d="M20 {y} l4 -3 l4 3 l-4 3Z M30 {y} l4 -3 l4 3 l-4 3Z" fill="{sh(c,.25)}" opacity=".6"/>'
    return s
def nuts(c="#c8925a", kind="almond", n=5):
    s = ''
    pos = ((20, 40), (34, 44), (46, 36), (28, 28), (42, 24))[:n]
    for (x, y) in pos:
        if kind == "almond": s += f'<path d="M{x-8} {y} Q{x} {y-12} {x+8} {y} Q{x} {y+7} {x-8} {y}Z" fill="{c}"/><path d="M{x-5} {y} q5 -2 10 0" stroke="{sh(c,-.25)}" stroke-width="1" fill="none"/>'
        elif kind == "hazel": s += f'<circle cx="{x}" cy="{y+1}" r="7" fill="{c}"/><path d="M{x-6} {y-3} Q{x} {y-9} {x+6} {y-3}Z" fill="{sh(c,.35)}"/>'
        elif kind == "walnut": s += f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/><path d="M{x} {y-8} L{x} {y+8} M{x-6} {y-4} q3 2 0 4 q-3 2 0 4 M{x+6} {y-4} q-3 2 0 4 q3 2 0 4" stroke="{sh(c,-.3)}" stroke-width="1.2" fill="none"/>'
        elif kind == "cashew": s += f'<path d="M{x-6} {y-6} Q{x+8} {y-8} {x+6} {y+6} Q{x+2} {y+2} {x-2} {y+4} Q{x-8} {y} {x-6} {y-6}Z" fill="{c}"/>'
        elif kind == "peanut": s += f'<path d="M{x-8} {y} Q{x-8} {y-6} {x-3} {y-4} Q{x} {y-2} {x+3} {y-4} Q{x+8} {y-6} {x+8} {y} Q{x+8} {y+6} {x+3} {y+4} Q{x} {y+2} {x-3} {y+4} Q{x-8} {y+6} {x-8} {y}Z" fill="{c}"/>' + dots(x, y, 5, 5, sh(c,-.2), .7, x)
        elif kind == "pine": s += f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="5" fill="{c}" transform="rotate({x*7%60-30} {x} {y})"/>'
        elif kind == "seed": s += f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="4.4" fill="{c}" transform="rotate({x*7%60-30} {x} {y})"/><path d="M{x} {y-3} l0 6" stroke="{sh(c,-.3)}" stroke-width=".6"/>'
    return s
def chocbar(c="#5a2a10", wrap="#c8302a", foil="#d8dce2", bite=False):
    s = f'<rect x="10" y="14" width="44" height="40" rx="3" fill="{c}"/>'
    for x in (10, 21, 32, 43):
        for y in (14, 24, 34, 44): s += f'<rect x="{x+1.5}" y="{y+1.5}" width="8" height="7" rx="1.2" fill="{sh(c,.12)}"/>'
    s += f'<path d="M10 34 L54 30 L54 54 L10 54Z" fill="{foil}"/><path d="M10 40 L54 36 L54 54 L10 54Z" fill="{wrap}"/>'
    return s
def candy(colors=("#e8302a", "#ffcc1a", "#34c759", "#2a7ad8"), kind="bear"):
    s = ''
    for i, (x, y) in enumerate(((20, 38), (36, 44), (44, 28), (26, 22))):
        c = colors[i % len(colors)]
        if kind == "bear":
            s += f'<circle cx="{x}" cy="{y-7}" r="5" fill="{c}"/><circle cx="{x-4}" cy="{y-11}" r="2" fill="{c}"/><circle cx="{x+4}" cy="{y-11}" r="2" fill="{c}"/><ellipse cx="{x}" cy="{y+2}" rx="6" ry="7" fill="{c}"/>'
        else:
            s += f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/><path d="M{x-6} {y} l-5 -4 l0 8Z M{x+6} {y} l5 -4 l0 8Z" fill="{c}"/>'
        s += f'<circle cx="{x-2}" cy="{y-3}" r="1.5" fill="#fff" opacity=".6"/>'
    return s
def chips_(c="#f2c84a", bag_=True, bagc="#c8302a"):
    s = f'<path d="M12 10 L52 10 L54 56 L10 56Z" fill="{bagc}"/><path d="M12 10 L52 10 L52 14 L12 14Z M10 52 L54 52 L54 56 L10 56Z" fill="{sh(bagc,-.25)}"/>'
    s += f'<ellipse cx="32" cy="34" rx="15" ry="11" fill="#fff"/>'
    for (x, y, a) in ((26, 32, -20), (36, 36, 15)): s += f'<ellipse cx="{x}" cy="{y}" rx="8" ry="5.5" fill="{c}" transform="rotate({a} {x} {y})"/>'
    return s
def popcorn():
    s = '<path d="M14 26 L50 26 L44 60 L20 60Z" fill="#fff"/>'
    for x in (16, 26, 36, 46): s += f'<path d="M{x} 26 L{x+2.5 if x<32 else x-2.5} 60" stroke="#e8302a" stroke-width="4"/>'
    for (x, y) in ((18, 24), (26, 18), (34, 20), (42, 18), (48, 24), (30, 12), (38, 12), (22, 14)):
        s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="#fff8e0"/><circle cx="{x+2}" cy="{y+1}" r="3" fill="#f2d27a" opacity=".6"/>'
    return s
def sticks(c="#d8963a", salt=True):
    s = ''
    for k in range(6):
        s += f'<path d="M{12+k*5} 58 L{22+k*5} 8" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/>'
    if salt: s += dots(32, 30, 18, 20, "#fff", .9, 3)
    return s
def icecream(c1="#f28ab8", c2="#f5e6c8", cone=True, stick=False):
    if stick:
        s = f'<rect x="20" y="8" width="24" height="38" rx="11" fill="{c1}"/><path d="M20 30 L44 26 L44 34 Q44 46 32 46 Q20 46 20 34Z" fill="{c2}"/><rect x="29" y="44" width="6" height="16" rx="3" fill="#e2c08a"/>'
        return s + hl(26, 16, 2, 6, .45, 0)
    s = '<path d="M20 30 L44 30 L32 60Z" fill="#e2a85a"/><path d="M22 34 L42 34 M24 40 L40 40 M26 46 L38 46 M23 31 L37 57 M41 31 L27 57" stroke="#b8803a" stroke-width="1.2"/>'
    s += f'<circle cx="32" cy="24" r="12" fill="{c1}"/><circle cx="24" cy="30" r="5" fill="{c1}"/><circle cx="40" cy="30" r="5" fill="{c1}"/>' + hl(28, 18, 4, 2, .45)
    return s

# ================= Getränke =================
def coffee(kind="beans"):
    if kind == "beans":
        s = ''
        for (x, y, a) in ((22, 26, -30), (40, 24, 20), (26, 44, 15), (44, 42, -25)):
            s += f'<ellipse cx="{x}" cy="{y}" rx="10" ry="7" fill="#6a3a1a" transform="rotate({a} {x} {y})"/><path d="M{x-7} {y} q7 4 14 0" stroke="#3a1a08" stroke-width="1.8" fill="none" transform="rotate({a} {x} {y})"/>' + hl(x-3, y-3, 3, 1.2, .3, a)
        return s
    if kind == "capsule":
        s = ''
        for (x, c) in ((20, "#c8302a"), (34, "#2a7ad8"), (48, "#c8a020")):
            s += f'<path d="M{x-8} 30 L{x+8} 30 L{x+5} 46 L{x-5} 46Z" fill="{c}"/><ellipse cx="{x}" cy="30" rx="9" ry="2.6" fill="#d8dce2"/><ellipse cx="{x}" cy="46" rx="5" ry="1.6" fill="{sh(c,-.3)}"/>'
        return s
    return ''
def mug(c="#fff", liquid="#6a3a1a", tag=None):
    s = f'<path d="M12 22 L46 22 L44 54 Q44 58 40 58 L18 58 Q14 58 14 54Z" fill="{c}"/><path d="M46 28 Q58 28 56 40 Q54 48 44 48" stroke="{c}" stroke-width="5" fill="none"/><ellipse cx="29" cy="22" rx="17" ry="4" fill="{liquid}"/>'
    s += f'<path d="M36 22 L44 22 L44 54 Q44 58 40 58 L36 58Z" fill="{sh(c,-.12)}"/>'
    if tag: s += f'<path d="M24 22 L20 34" stroke="#c8c0a0" stroke-width="1"/><rect x="15" y="33" width="9" height="9" rx="1" fill="{tag}"/>'
    return s
def glass(c="#c8302a", kind="wine"):
    if kind == "wine":
        return f'<path d="M18 8 L46 8 Q48 30 32 36 Q16 30 18 8Z" fill="#e6f0f5" opacity=".8"/><path d="M19 18 L45 18 Q44 32 32 35 Q20 32 19 18Z" fill="{c}"/><path d="M32 36 L32 54" stroke="#d8e2e8" stroke-width="3"/><ellipse cx="32" cy="56" rx="12" ry="3" fill="#d8e2e8"/>'
    return ''
def juice(c="#ff9a1a", box_="#fff"):
    s = carton(box_, top=box_) + f'<rect x="18" y="30" width="20" height="20" rx="3" fill="{c}"/><path d="M40 10 L44 2" stroke="#e8302a" stroke-width="2.4" stroke-linecap="round"/>'
    return s
def sodacan(c, band="#fff"):
    return can(c, band=band, tall=True) + f'<path d="M28 10 L36 10" stroke="#9aa0a8" stroke-width="2" stroke-linecap="round"/>'
def teabox(c):
    return box(c, "#fff", tall=False) + '<path d="M42 22 L46 10" stroke="#c8c0a0" stroke-width="1"/><rect x="43" y="4" width="8" height="8" rx="1" fill="#fff" stroke="#c8c0a0" stroke-width=".8"/>'

# ================= Haushalt / Pflege / Tier / Garten (meist Verpackung + Emoji) =================

# ------------------------------------------------------------------
P = {}
def P_(names, s, ov=""):
    for n in names.split("|"): add(n.lower(), s, ov)

# Käse
P_("Gruyère", wedge("#f5d27a", "#c8963a"))
P_("Emmentaler", wedge("#fbe49a", "#e8c26a", holes=7))
P_("Appenzeller", wedge("#f2cc6a", "#7a4a2a", holes=2))
P_("Tilsiter", wedge("#f8e2a0", "#c8a05a", holes=4))
P_("Sbrinz", wedge("#f2c86a", "#a8783a", grain=True))
P_("Tête de Moine", tete())
P_("Vacherin Fribourgeois", wheel("#f8e6b0", "#c8a060"))
P_("Raclettekäse", wheel("#f5d890", "#d8963a", label="#e8302a"))
P_("Fondue-Mischung", fondue())
P_("Reibkäse", bag("#f2c84a", win="#fbe49a"), "🧀")
P_("Parmesan", wedge("#f5d896", "#d8b060", grain=True))
P_("Grana Padano", wedge("#f8e2a8", "#e2c070", grain=True))
P_("Pecorino", wedge("#f8f0d8", "#4a3a2a", grain=True))
P_("Mozzarella", mozz(1))
P_("Burrata", burrata())
P_("Feta", block("#fbfbf6", crumbly=True, brine=True))
P_("Halloumi", block("#f5f0e2") + '<path d="M14 30 L22 33 M18 28 L26 31 M36 24 L44 27 M40 22 L48 25" stroke="#a8743a" stroke-width="2.4"/>')
P_("Ricotta", tub("#fff", "#3aa85a"), "🥄")
P_("Hüttenkäse", tub("#fff", "#2a7ad8"), "")
P_("Frischkäse", tub("#e8f2fa", "#5ab0e8"), "")
P_("Philadelphia", tub("#e8f2fa", "#1a4aa8"), "")
P_("Brie", wedge("#fbf2d8", "#f5f2ea", white_rind=True))
P_("Camembert", wheel("#fbf2d8", "#f2efe6", label=None))
P_("Gorgonzola", wedge("#f8f2dc", "#d8c8a0", veins="#4a6a8a"))
P_("Roquefort", block("#f5f2e2", crumbly=False) + dots(32, 40, 16, 22, "#3a5a7a", 1.4, 9))
P_("Ziegenkäse", log("#fbfbf6", "#f2f0e8"))
P_("Cheddar", block("#f2a03a", rind="#c8742a"))
P_("Gouda", wheel("#f5d27a", "#e8302a"))
P_("Edamer", mozz(1, "#e8302a") + '<path d="M32 20 L50 38 L32 50Z" fill="#f8e2a0"/>')
P_("Scheibenkäse", slices("#f8e2a0"))
P_("Schmelzkäse", wheel("#f8eed0", "#f2f2f2", cut=True) + "<ellipse cx=\"22\" cy=\"28\" rx=\"10\" ry=\"3.6\" fill=\"#c8302a\"/>")
P_("Tofu", block("#f8f6ea"))
P_("Seidentofu", block("#fbfbf2") + '<path d="M12 32 Q20 36 28 38" stroke="#fff" stroke-width="2" opacity=".8"/>')
P_("Veganer Käse", wedge("#f5e6b0", "#7ac85a"), "🌱")
P_("Vegane Butter", block("#f8e8a0", rind="#5ab83a"), "🌱")

# Milch & Co
P_("Milch", carton("#2a7ad8", top="#2a7ad8"), "🥛")
P_("Vollmilch", carton("#1a4aa8"), "🐄")
P_("Milchdrink", carton("#3aa85a"), "🥛")
P_("Magermilch", carton("#8ac8f0"), "🥛")
P_("Laktosefreie Milch", carton("#8a5ad8"), "🥛")
P_("Hafermilch", carton("#d8b06a"), "🌾")
P_("Mandelmilch", carton("#b8865a"), "🌰")
P_("Sojamilch", carton("#7ab83a"), "🫘")
P_("Reismilch", carton("#e8e2d0"), "🍚")
P_("Rahm", carton("#f2f2f2", top="#e8302a", band="#fff"), "")
P_("Vollrahm", carton("#fff", top="#c8302a"), "")
P_("Halbrahm", carton("#fff", top="#f28a3a"), "")
P_("Saucenhalbrahm", carton("#fff", top="#8a5a2a"), "🍲")
P_("Kaffeerahm", cup("#fff", "#c8843a", label="#f5e6c8"), "☕")
P_("Sauerrahm", cup("#fff", "#3aa85a"), "")
P_("Crème fraîche", cup("#fff", "#1a4aa8"), "")
P_("Mascarpone", tub("#fff", "#c8302a"), "")
P_("Quark", tub("#fff", "#f2c84a"), "")
P_("Halbfettquark", tub("#fff", "#8ac8f0"), "")
P_("Joghurt nature", cup("#fff", "#2a7ad8"), "")
P_("Griechisches Joghurt", cup("#fff", "#1a5ab8", label="#e8f2fa"), "🏛️")
P_("Fruchtjoghurt", cup("#fff", "#e8305a"), "🍓")
P_("Trinkjoghurt", bottle("#f8c8d8", "#e8305a", "pet", label="#fff"), "🍓")
P_("Skyr", cup("#e8f2fa", "#2a5ab8"), "")
P_("Buttermilch", carton("#f2e8c8", top="#c8a050"), "")
P_("Kefir", bottle("#f5f5f0", "#3aa85a", "pet", label="#e8f5e8"), "")
P_("Pudding", '<path d="M14 54 L18 26 Q32 18 46 26 L50 54Z" fill="#f2c84a"/><path d="M18 26 Q32 18 46 26 Q40 32 32 30 Q24 32 18 26Z" fill="#8a4a1a"/><ellipse cx="32" cy="56" rx="24" ry="4" fill="#e8eaee"/>' + hl(24, 34, 2, 8, .4, 8))
P_("Caramelköpfli", '<path d="M14 54 L18 30 Q32 24 46 30 L50 54Z" fill="#f5d896"/><path d="M18 30 Q32 24 46 30 Q44 38 40 34 Q36 40 32 34 Q28 40 24 34 Q20 38 18 30Z" fill="#a8581a"/><ellipse cx="32" cy="56" rx="24" ry="4" fill="#e8eaee"/>')
P_("Butter", block("#f8e48a") + '<path d="M10 28 L30 36 L30 54 L10 46Z" fill="#d8e8f8" opacity=".9"/>' , "")
P_("Kochbutter", block("#f8e48a", rind="#c8302a"), "")
P_("Margarine", tub("#f8e48a", "#3aa85a"), "")
P_("Eier", '<path d="M8 40 L56 40 L52 54 L12 54Z" fill="#a8b4be"/>' + ''.join(f'<ellipse cx="{x}" cy="32" rx="7" ry="9" fill="#f5e2c8"/>' + hl(x-2, 28, 2, 1.2, .6) for x in (16, 32, 48)) + ''.join(f'<ellipse cx="{x}" cy="34" rx="7" ry="9" fill="#efd6b4"/>' for x in (24, 40)))
P_("Freilandeier", '<path d="M8 40 L56 40 L52 54 L12 54Z" fill="#9ac08a"/>' + ''.join(f'<ellipse cx="{x}" cy="32" rx="7" ry="9" fill="#e8c09a"/>' + hl(x-2, 28, 2, 1.2, .6) for x in (16, 32, 48)) + ''.join(f'<ellipse cx="{x}" cy="34" rx="7" ry="9" fill="#d8a878"/>' for x in (24, 40)))

# Brot
P_("Brot", loaf("#f5dcae", "#c8803a"))
P_("Ruchbrot", loaf("#d8b080", "#8a5a2a", flour=True))
P_("Halbweissbrot", loaf("#f5dcae", "#c8843a", scores=2))
P_("Weissbrot", loaf("#fbecc8", "#e0a050", "long", 3))
P_("Vollkornbrot", loaf("#c89a6a", "#6a4220", "long", 0, seeds="#e8d0a0"))
P_("Roggenbrot", loaf("#a8784a", "#5a3a1a", "round", 0, flour=True))
P_("Dinkelbrot", loaf("#e8c890", "#a8703a", "long", 4))
P_("Bauernbrot", loaf("#d8b080", "#9a6a3a", "round", 1, flour=True))
P_("Tessinerbrot", '<g>' + ''.join(f'<ellipse cx="{x}" cy="38" rx="8" ry="12" fill="#e0a050"/><ellipse cx="{x}" cy="34" rx="5" ry="6" fill="#f2c27a" opacity=".6"/>' for x in (12, 24, 36, 48)) + '</g>')
P_("Pain Paillasse", baguette("#b8783a", "#f2d8a8") + '<path d="M10 44 L54 18" stroke="#8a5a2a" stroke-width="1.4" stroke-dasharray="3 3"/>')
P_("Sauerteigbrot", loaf("#e8c890", "#7a4a1a", "round", 1, flour=True) + '<path d="M18 28 Q32 20 46 28" stroke="#f5e2c0" stroke-width="3" fill="none"/>')
P_("Körnerbrot", loaf("#c8a070", "#8a5a2a", "round", 0, seeds="#3a2a1a") + dots(32, 30, 18, 20, "#f5e2a0", 1.2, 9))
P_("Toastbrot", toast())
P_("Vollkorntoast", toast("#d8b080", "#8a5a2a", dark=True))
P_("Baguette", baguette())
P_("Ciabatta", loaf("#f5e2c0", "#e2b878", "long", 0, flour=True))
P_("Focaccia", '<rect x="6" y="24" width="52" height="26" rx="6" fill="#e8b860"/><rect x="6" y="20" width="52" height="24" rx="6" fill="#f2c86a"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#d8962a"/>' for x in (14, 26, 38, 50) for y in (28, 36)) + '<path d="M18 26 l3 -3 M44 34 l3 -3" stroke="#3e8e2e" stroke-width="2"/><circle cx="32" cy="30" r="2.4" fill="#4a3a2a"/>')
P_("Gipfeli", croissant())
P_("Buttergipfeli", croissant("#f0a83a"), "🧈")
P_("Laugengipfeli", croissant("#8a4a1a", pretzel=True))
P_("Schoggigipfeli", croissant("#e0952a", choc=True))
P_("Croissants", croissant("#e8a03a"))
P_("Brezel", pretzel())
P_("Laugenbrötli", roll_("#8a4a1a", cut=True, seeds="#ffffff"))
P_("Bagels", '<circle cx="32" cy="34" r="22" fill="#d8963a"/><circle cx="32" cy="34" r="7" fill="#f5f7f9"/><path d="M12 38 Q32 58 52 38 Q52 52 32 56 Q12 52 12 38Z" fill="#a8682a"/>' + dots(32, 26, 16, 26, "#f5efd8", .9, 2))
P_("Zopf", braid())
P_("Butterzopf", braid("#e0902a"), "🧈")
P_("Weggli", roll_("#f2c070", cut=False) + '<path d="M32 22 L32 52" stroke="#d8963a" stroke-width="2.4"/>')
P_("Silserli", roll_("#7a3a10", shape="long", seeds="#ffffff"))
P_("Mütschli", roll_("#d8a050", cut=True, flour=True))
P_("Burgerbrötli", '<path d="M8 36 Q8 14 32 14 Q56 14 56 36Z" fill="#e0a050"/>' + dots(32, 24, 16, 14, "#f8ecc8", 1.1, 4) + '<rect x="8" y="38" width="48" height="10" rx="4" fill="#e8b878"/>')
P_("Hotdog-Brötli", roll_("#e8b060", cut=False, shape="long") + '<path d="M14 38 L50 38" stroke="#f8e2b8" stroke-width="3"/>')
P_("Knäckebrot", ''.join(f'<rect x="{10+k*4}" y="{14+k*6}" width="40" height="26" rx="2" fill="{["#d8a860","#c89850","#e0b470"][k]}"/>' for k in range(3)) + dots(34, 40, 14, 24, "#a8783a", 1, 6))
P_("Zwieback", ''.join(f'<path d="M{10+k*6} {44-k*8} L{10+k*6} {28-k*8} Q{10+k*6} {20-k*8} {24+k*6} {20-k*8} L{46+k*6} {20-k*8} Q{54+k*6} {20-k*8} {54+k*6} {28-k*8} L{54+k*6} {44-k*8}Z" fill="{["#e0a050","#e8b468","#f0c47a"][k]}"/>' for k in range(3)))
P_("Grissini", sticks("#e8b468", salt=False))
P_("Pita", flat("#f5dcae", "#d8a060", 1) + '<path d="M10 40 Q32 46 54 40" stroke="#d8a060" stroke-width="1.4" fill="none"/>')
P_("Fladenbrot", flat("#e8c080", "#a8682a", 1) + dots(32, 38, 16, 14, "#3a2a1a", .9, 5))
P_("Naan", '<path d="M8 40 Q6 22 28 20 Q50 18 56 32 Q58 50 34 52 Q10 54 8 40Z" fill="#f5dcae"/>' + dots(32, 36, 16, 12, "#b8703a", 2, 3))
P_("Tortillas", flat("#f8ecc8", "#e2b878", 3))
P_("Wraps", flat("#f2e2c0", "#c8a070", 2) + '<rect x="20" y="26" width="24" height="8" rx="2" fill="#3aa85a"/>')
P_("Pizzateig", dough("#f5e2c0", "#e8302a"))
P_("Kuchenteig", dough("#f5dca8", "#2a7ad8"))
P_("Blätterteig", dough("#f8e8c0", "#f2a81a"))
P_("Mürbeteig", dough("#f2d8a0", "#8a5ad8"))
P_("Strudelteig", dough("#fbf2dc", "#3aa85a"))
P_("Flammkuchenteig", dough("#f5e2c0", "#1a1a1a"))
P_("Muffins", muffin())
P_("Berliner", donut(filled=True) + '<circle cx="54" cy="38" r="4" fill="#c8202a"/>')
P_("Donuts", donut())
P_("Kuchen", cake("#f2c26a", "#f8dc96"))
P_("Rüeblitorte", cake("#e8a050", "#fff", carrot=True))
P_("Cremeschnitte", cake("#f8e2a0", "#fff", cream=True) + '<path d="M8 36 L26 46 L58 32" stroke="#e0b060" stroke-width="2" fill="none"/>')
P_("Wähe", '<ellipse cx="32" cy="40" rx="26" ry="14" fill="#d8963a"/><ellipse cx="32" cy="38" rx="22" ry="11" fill="#f2d070"/>' + dots(32, 38, 16, 10, "#3e8e2e", 2, 3))
P_("Mailänderli", ''.join(f'<path d="M{x} {y-10} L{x+9} {y} L{x} {y+10} L{x-9} {y}Z" fill="#f2c26a"/><path d="M{x} {y-7} L{x+6} {y} L{x} {y+7} L{x-6} {y}Z" fill="#e8a83a"/>' for (x, y) in ((22, 26), (42, 30), (30, 46))))
P_("Brunsli", ''.join(f'<path d="M{x} {y+8} C{x-14} {y-2} {x-6} {y-12} {x} {y-4} C{x+6} {y-12} {x+14} {y-2} {x} {y+8}Z" fill="#5a2a10"/>' + dots(x, y, 5, 6, "#f2e2c8", .8, x) for (x, y) in ((22, 28), (42, 30), (32, 48))))

# Fleisch & Fisch
P_("Hackfleisch gemischt", mince("#c8606a"))
P_("Rindshackfleisch", mince("#b8343a"))
P_("Rindsplätzli", steak("#b82a32", "#f5e6d8"))
P_("Rindsfilet", '<ellipse cx="32" cy="40" rx="22" ry="12" fill="#8a1a22"/><ellipse cx="32" cy="36" rx="22" ry="12" fill="#c8343a"/>' + '<path d="M18 34 Q32 28 46 36" stroke="#e8909a" stroke-width="1.6" fill="none"/>' + hl(24, 30, 7, 2.5, .3))
P_("Entrecôte", steak("#c22e36", "#f8eade") + '<ellipse cx="32" cy="34" rx="5" ry="3.5" fill="#f8eade"/>')
P_("Rindsvoressen", ''.join(f'<path d="M{x-7} {y-6} L{x+6} {y-7} L{x+8} {y+6} L{x-6} {y+7}Z" fill="{c}"/>' for (x, y, c) in ((20, 26, "#b8343a"), (40, 24, "#a82a32"), (24, 44, "#c23a40"), (44, 42, "#b02e36"))))
P_("Siedfleisch", '<path d="M8 30 Q32 20 56 30 L54 50 Q32 58 10 50Z" fill="#a85a4a"/><path d="M8 30 Q32 20 56 30 Q32 36 8 30Z" fill="#c8786a"/>' + '<path d="M16 40 Q32 34 48 40" stroke="#f5e2d8" stroke-width="2" fill="none"/>')
P_("Rindsbraten", roast("#8a3a22"))
P_("Schweinsplätzli", steak("#f2a8a0", "#fbeee8"))
P_("Schweinsfilet", '<ellipse cx="32" cy="40" rx="24" ry="10" fill="#d8808a"/><ellipse cx="32" cy="36" rx="24" ry="10" fill="#f2a8b0"/>' + hl(24, 32, 8, 2.5, .35))
P_("Schweinskoteletts", steak("#f0a0a0", "#fbeee8", bone=True))
P_("Schweinsbraten", roast("#c8783a"))
P_("Schweinshals", '<path d="M8 32 Q10 18 32 18 Q54 18 56 32 Q56 50 32 52 Q8 50 8 32Z" fill="#e8909a"/>' + '<path d="M16 28 Q30 34 24 46 M40 22 Q36 34 48 42" stroke="#fbeee8" stroke-width="2.4" fill="none"/>')
P_("Spareribs", ribs())
P_("Kalbsplätzli", steak("#f2b8b0", "#fbf2ec"))
P_("Kalbsgeschnetzeltes", ''.join(f'<rect x="{x}" y="{y}" width="16" height="6" rx="3" fill="#f2c0b8" transform="rotate({a} {x+8} {y+3})"/>' for (x, y, a) in ((10, 20, -20), (30, 18, 15), (14, 34, 10), (36, 32, -15), (22, 46, 5))))
P_("Geschnetzeltes", ''.join(f'<rect x="{x}" y="{y}" width="16" height="6" rx="3" fill="#d8909a" transform="rotate({a} {x+8} {y+3})"/>' for (x, y, a) in ((10, 20, -20), (30, 18, 15), (14, 34, 10), (36, 32, -15), (22, 46, 5))))
P_("Kalbsbratwurst", sausage("#f5e8d8"))
P_("Lammkoteletts", steak("#b84a4a", "#f5ece2", bone=True))
P_("Lammgigot", '<path d="M8 40 Q6 20 26 18 Q46 18 50 34 L60 44" fill="#a8483a"/><path d="M50 34 L60 46" stroke="#f5efe2" stroke-width="6" stroke-linecap="round"/><path d="M8 40 Q10 54 30 52 Q46 50 50 34 Q46 18 26 18 Q6 20 8 40Z" fill="#a8483a"/>' + hl(22, 28, 8, 3, .3))
P_("Pouletbrust", breast())
P_("Pouletschenkel", drum())
P_("Pouletflügeli", drum(wing=True, n=2))
P_("Ganzes Poulet", chicken("#f2c8a8"))
P_("Pouletgeschnetzeltes", ''.join(f'<rect x="{x}" y="{y}" width="16" height="6" rx="3" fill="#f5d0c0" transform="rotate({a} {x+8} {y+3})"/>' for (x, y, a) in ((10, 20, -20), (30, 18, 15), (14, 34, 10), (36, 32, -15), (22, 46, 5))))
P_("Truthahnbrust", breast("#f2d0b8"), "🦃")
P_("Ente", duck())
P_("Speck", bacon())
P_("Speckwürfeli", ''.join(f'<path d="M{x-5} {y-3} L{x} {y-6} L{x+5} {y-3} L{x} {y}Z" fill="#f8d8d0"/><path d="M{x-5} {y-3} L{x} {y} L{x} {y+6} L{x-5} {y+3}Z" fill="#d8505a"/><path d="M{x} {y} L{x+5} {y-3} L{x+5} {y+3} L{x} {y+6}Z" fill="#b8384a"/>' for (x, y) in ((20, 30), (34, 26), (46, 34), (26, 44), (40, 46), (16, 50))))
P_("Bratspeck", bacon("#c8404a", "#f8e2da", 2))
P_("Rohschinken", hamslice("#c8404a", "#fbeee8", 2, dark=True))
P_("Kochschinken", hamslice("#f2a0a8"))
P_("Hinterschinken", hamslice("#f5b0b8", "#fbeee8", 3))
P_("Bündnerfleisch", hamslice("#8a1a2a", "#e8c0c0", 3))
P_("Salami", salami())
P_("Coppa", salami("#b83a4a", "#f8e2da", 2) + '<path d="M20 34 q4 4 8 0 M34 26 q4 4 8 0" stroke="#fbeee8" stroke-width="1.6" fill="none"/>')
P_("Mortadella", salami("#f2a8b0", "#fbf2ec", 2, peppers=True))
P_("Cervelat", sausage("#c8503a", ends=True))
P_("Bratwurst", sausage("#f2dcc8", ends=True))
P_("Wienerli", sausage("#d87a4a", n=2))
P_("Schüblig", sausage("#b8603a", curve=True))
P_("Landjäger", '<rect x="8" y="22" width="48" height="9" rx="2" fill="#5a2a1a"/><rect x="8" y="34" width="48" height="9" rx="2" fill="#6a321e"/><path d="M8 31 L56 31" stroke="#8a4a2a"/>')
P_("Chorizo", sausage("#c8302a", curve=True) + dots(32, 28, 14, 10, "#f8d8b0", 1, 4))
P_("Fleischkäse", '<path d="M8 30 L40 22 L56 30 L24 38Z" fill="#c8783a"/><path d="M8 30 L24 38 L24 52 L8 44Z" fill="#f2b8a8"/><path d="M24 38 L56 30 L56 44 L24 52Z" fill="#e8a898"/>')
P_("Leberkäse", '<path d="M8 30 L40 22 L56 30 L24 38Z" fill="#a8683a"/><path d="M8 30 L24 38 L24 52 L8 44Z" fill="#d8a898"/><path d="M24 38 L56 30 L56 44 L24 52Z" fill="#c89888"/>')
P_("Hackbraten", '<path d="M6 40 Q6 24 32 24 Q58 24 58 40 Q58 50 32 50 Q6 50 6 40Z" fill="#8a4a2a"/>' + dots(32, 36, 18, 30, "#6a321e", 1.2, 3) + hl(22, 30, 8, 2.5, .3))
P_("Lachsfilet", fish("#ff8a5a", fillet=True))
P_("Rauchlachs", '<path d="M8 40 Q20 24 40 28 Q56 30 56 40 Q44 50 24 48 Q12 46 8 40Z" fill="#f2784a"/><path d="M12 36 Q24 30 40 34" stroke="#ffc0a0" stroke-width="2" fill="none"/><path d="M14 42 Q28 38 46 42" stroke="#ffc0a0" stroke-width="2" fill="none"/>' + '<path d="M44 20 l3 -3 l3 3 l3 -3" stroke="#3e8e2e" stroke-width="1.6" fill="none"/>')
P_("Forelle", fish("#8a9a6a", "#f2e2d0", spots="#3a2a2a"))
P_("Egli", fish("#7a8a3a", "#f2ead0") + '<path d="M26 22 L26 46 M34 21 L34 47 M42 22 L42 46" stroke="#3a4a1a" stroke-width="2.4" opacity=".6"/>')
P_("Kabeljau", fish("#a8a090", "#f2f0e8", spots="#7a7060"))
P_("Dorsch", fish("#9a9888", "#ecebe2"))
P_("Zander", fish("#8a9a88", "#eef0e8") + '<path d="M30 22 L30 46 M40 22 L40 46" stroke="#5a6a5a" stroke-width="1.6" opacity=".6"/>')
P_("Pangasius", fish("#f2e2d8", fillet=True))
P_("Seelachs", fish("#5a6a7a", "#d8dce2"))
P_("Thunfisch frisch", '<path d="M6 34 L44 22 L58 30 L20 42Z" fill="#c8384a"/><path d="M6 34 L20 42 L20 52 L6 44Z" fill="#a82a3a"/><path d="M20 42 L58 30 L58 40 L20 52Z" fill="#b8303f"/>' + '<path d="M16 36 L52 26" stroke="#e8707a" stroke-width="1.4"/>')
P_("Thon (Dose)", can("#2a7ad8", band="#f2c84a"), "🐟")
P_("Sardinen", '<rect x="6" y="22" width="52" height="28" rx="12" fill="#c8ccd2"/><rect x="9" y="25" width="46" height="22" rx="10" fill="#9aa0a8"/>' + ''.join(f'<path d="M12 {y} Q30 {y-5} 50 {y} Q30 {y+5} 12 {y}Z" fill="#8aa0b8"/>' for y in (31, 37, 43)))
P_("Sardellen", jar("#8a6a4a", "#c8302a", label=None) + ''.join(f'<path d="M20 {y} Q32 {y-3} 44 {y}" stroke="#d8c8b8" stroke-width="2"/>' for y in (36, 42, 48)))
P_("Crevetten", shrimp())
P_("Riesencrevetten", shrimp("#ff6a4a", 1) + '<path d="M50 18 L60 8 M52 20 L62 12" stroke="#ff6a4a" stroke-width="1.4"/>')
P_("Tintenfisch", squid())
P_("Muscheln", mussel())
P_("Hummer", lobster())
P_("Vegi-Hack", mince("#8a6a4a"), "🌱")
P_("Vegi-Burger", '<ellipse cx="32" cy="40" rx="24" ry="9" fill="#5a3a1a"/><ellipse cx="32" cy="36" rx="24" ry="9" fill="#7a5a2a"/>' + dots(32, 36, 16, 14, "#9ac84a", 1.2, 3), "🌱")
P_("Planted Chicken", ''.join(f'<rect x="{x}" y="{y}" width="16" height="6" rx="3" fill="#e8d0a8" transform="rotate({a} {x+8} {y+3})"/>' for (x, y, a) in ((10, 20, -20), (30, 18, 15), (14, 34, 10), (36, 32, -15), (22, 46, 5))), "🌱")
P_("Quorn", vegpack("#f2a81a"), "🌱")
P_("Seitan", block("#c8a070") + dots(30, 40, 14, 20, "#a8804a", 1, 3), "🌱")
P_("Tempeh", block("#e8d0a0") + dots(30, 40, 16, 40, "#c8a060", 1.4, 5), "🌱")
P_("Surimi", ''.join(f'<rect x="{x}" y="14" width="10" height="38" rx="3" fill="#fbf2ee"/><rect x="{x}" y="14" width="10" height="12" rx="3" fill="#ff5a4a"/>' for x in (14, 27, 40)))

# Vorrat: Pasta & Co
P_("Spaghetti", spaghetti())
P_("Spaghettini", spaghetti("#f5d27a", thin=True))
P_("Penne", penne())
P_("Hörnli", hoernli())
P_("Fusilli", fusilli())
P_("Farfalle", farfalle())
P_("Tagliatelle", nest("#f5cc5a"))
P_("Linguine", spaghetti("#f2c45a") + '<rect x="16" y="28" width="32" height="8" rx="2" fill="#3aa85a" transform="rotate(8 32 32)"/>')
P_("Rigatoni", penne("#f0c050", 4) )
P_("Lasagneblätter", sheets())
P_("Cannelloni", tubes())
P_("Orzo", grains("#f2c86a", "rice", 60))
P_("Vollkornpasta", penne("#b8864a"))
P_("Glutenfreie Pasta", fusilli("#f8e08a"), "🌾")
P_("Frische Ravioli", ravioli())
P_("Tortellini", ravioli("#f2cc6a", tort=True))
P_("Gnocchi", gnocchi())
P_("Spätzli", spaetzli())
P_("Knöpfli", ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4.4" ry="3.4" fill="#f2c84a"/>' for (x, y) in ((16, 24), (26, 20), (36, 22), (46, 26), (20, 34), (32, 32), (44, 36), (14, 44), (26, 44), (38, 46), (50, 46), (30, 54))))
P_("Eiernudeln", nest("#f2b83a"))
P_("Reisnudeln", nest("#f8f4ea"))
P_("Ramen", '<path d="M6 30 L58 30 Q56 56 32 56 Q8 56 6 30Z" fill="#e8302a"/>' + ''.join(f'<path d="M{x} 30 q3 -6 0 -12 q-3 -6 0 -12" stroke="#f2d27a" stroke-width="2" fill="none"/>' for x in (20, 26, 32, 38)) + '<ellipse cx="32" cy="30" rx="26" ry="5" fill="#f5c86a"/><circle cx="24" cy="30" r="5" fill="#fff"/><circle cx="24" cy="30" r="2.4" fill="#f2a81a"/>')
P_("Reis", bag("#f5f5f0", win="#fbfbf6"), "🍚")
P_("Basmatireis", bag("#2a7ad8", win="#fbfbf6"), "")
P_("Jasminreis", bag("#3aa85a", win="#fbfbf6"), "🌼")
P_("Risottoreis", bag("#e8302a", win="#f8f4e2"), "")
P_("Vollkornreis", bag("#a8783a", win="#d8b888"), "")
P_("Wildreis", bag("#2a2a2a", win="#4a3a2a"), "")
P_("Sushireis", bag("#f5f5f0", win="#fff", top="#e8302a"), "🍣")
P_("Quinoa", grains("#f2e2b0", "dot", 70))
P_("Couscous", grains("#f2d27a", "dot", 90))
P_("Bulgur", grains("#c8964a", "dot", 70))
P_("Polenta", bag("#f2c21a", win="#ffd84a"), "🌽")
P_("Hirse", grains("#f5d86a", "dot", 80))
P_("Rollgerste", grains("#e8d8a8", "rice", 50))
P_("Weissmehl", bag("#fff", win=None, top="#2a7ad8"), "🌾")
P_("Halbweissmehl", bag("#f5ecd8", top="#3aa85a"), "🌾")
P_("Vollkornmehl", bag("#d8b888", top="#8a5a2a"), "🌾")
P_("Dinkelmehl", bag("#f2e2b0", top="#c8843a"), "🌾")
P_("Maizena", box("#f2c21a", "#fff"), "🌽")
P_("Paniermehl", bag("#f2a83a", win="#e8b060"), "")
P_("Haferflocken", cereal("#e8d0a0", "oats"))
P_("Müesli", cereal("#d8a860", "mix"))
P_("Birchermüesli", cereal("#e8d0a0", "mix") + '<path d="M18 30 l4 -3 M40 28 l4 2" stroke="#e8302a" stroke-width="3" stroke-linecap="round"/>')
P_("Granola", cereal("#c8843a", "mix") + dots(32, 28, 16, 10, "#6a3a1a", 1.6, 9))
P_("Cornflakes", cereal("#f2b83a", "flakes"))
P_("Porridge", '<path d="M6 32 L58 32 Q56 56 32 56 Q8 56 6 32Z" fill="#c8843a"/><ellipse cx="32" cy="32" rx="26" ry="6" fill="#f2e2c0"/>' + dots(32, 32, 16, 8, "#4a3a8a", 1.8, 3) + '<path d="M40 32 L56 8" stroke="#c8ccd2" stroke-width="3" stroke-linecap="round"/>')
P_("Zucker", sugar())
P_("Rohzucker", sugar("#d8a868"))
P_("Puderzucker", bag("#fff", top="#f28ab8"), "")
P_("Hagelzucker", grains("#fff", "dot", 60) + '<path d="M6 54 Q32 18 58 54Z" fill="#e8eaee" opacity=".5"/>')
P_("Honig", honey())
P_("Ahornsirup", bottle("#c8743a", "#8a4a1a", "small", label="#fff"), "🍁")
P_("Agavendicksaft", bottle("#e8b860", "#3aa85a", "small", label="#fff"), "🌵")
P_("Konfitüre", jar("#c8203a", "#f2f2f2"), "")
P_("Erdbeerkonfitüre", jar("#d8203a", "#e8302a"), "🍓")
P_("Aprikosenkonfitüre", jar("#f28a1a", "#f2c84a"), "🍑")
P_("Orangenmarmelade", jar("#ff9a1a", "#ff7a00"), "🍊")
P_("Nutella", jar("#5a2a10", "#fff", label="#fff"), "🌰")
P_("Erdnussbutter", jar("#c8843a", "#e8302a"), "🥜")
P_("Salz", '<path d="M18 22 L46 22 L44 58 L20 58Z" fill="#2a7ad8"/><path d="M18 22 L46 22 L42 12 L22 12Z" fill="#1a5ab8"/><path d="M42 12 L46 22 L40 18Z" fill="#c8ccd2"/><rect x="21" y="32" width="22" height="14" rx="2" fill="#fff"/>' + txt(32, 43, "SALZ", "#2a7ad8", 6.4))
P_("Meersalz", '<path d="M10 54 Q32 22 54 54Z" fill="#fff"/>' + ''.join(f'<path d="M{x-3} {y} L{x} {y-3} L{x+3} {y} L{x} {y+3}Z" fill="#e8f2fa" stroke="#c8d8e8" stroke-width=".6"/>' for (x, y) in ((22, 46), (30, 40), (38, 44), (32, 50), (44, 50), (26, 52))), "🌊")
P_("Fleur de Sel", jar("#fbfbf6", "#8a9ab8", label="#fff", fill=.7), "🌸")
for nm, pw, lid, ov in (("Pfeffer", "#3a3a3a", "#c8c8c8", ""), ("Pfeffer bunt", "#8a3a3a", "#c8c8c8", ""), ("Paprikapulver", "#d8381a", "#e8302a", "🫑"), ("Paprika geräuchert", "#a82a1a", "#5a2a1a", "🔥"), ("Currypulver", "#e8b81a", "#f2a81a", "🍛"), ("Kurkuma", "#f2a20a", "#ffcc1a", ""), ("Kreuzkümmel", "#a8783a", "#8a5a2a", ""), ("Kümmel", "#6a5a3a", "#5a4a2a", ""), ("Zimt", "#a8582a", "#8a4a1a", ""), ("Muskatnuss", "#b8864a", "#8a5a2a", ""), ("Nelken", "#5a2a1a", "#3a1a0a", ""), ("Kardamom", "#8aa860", "#5a7a3a", ""), ("Chiliflocken", "#c8201a", "#e8302a", "🌶️"), ("Cayennepfeffer", "#e8401a", "#a8201a", "🌶️"), ("Knoblauchpulver", "#f2e8c8", "#c8c8c8", "🧄"), ("Zwiebelpulver", "#e8d8a8", "#c8a060", "🧅"), ("Oregano", "#6a8a3a", "#3e8e2e", "🌿"), ("Basilikum getrocknet", "#5a8a3a", "#3aa85a", "🌿"), ("Thymian getrocknet", "#7a8a5a", "#5a7a3a", "🌿"), ("Rosmarin getrocknet", "#5a7a4a", "#3a6a3a", "🌿"), ("Lorbeerblätter", "#7a9a4a", "#5a7a2a", "🍃"), ("Kräuter der Provence", "#7a8a4a", "#8a5ad8", "🌿"), ("Italienische Kräuter", "#5a8a3a", "#e8302a", "🌿"), ("Aromat", "#f2c21a", "#e8302a", ""), ("Garam Masala", "#8a4a1a", "#c8843a", ""), ("Ras el Hanout", "#b8582a", "#2a7ad8", ""), ("Vanillezucker", "#f5ecd8", "#f2c84a", "")):
    P_(nm, spice(pw, lid), ov)
P_("Vanilleschote", '<path d="M10 52 Q30 30 54 10" stroke="#3a1a0a" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M14 50 Q32 32 52 14" stroke="#5a2a10" stroke-width="1.4" fill="none"/><path d="M20 58 Q34 38 58 22" stroke="#2a1208" stroke-width="4" stroke-linecap="round" fill="none"/>')
P_("Backpulver", box("#e8302a", "#fff", tall=False), "")
P_("Hefe", block("#d8b070", rind="#f2c21a"), "")
P_("Trockenhefe", box("#f2c21a", "#fff", tall=False), "")
P_("Natron", box("#2a7ad8", "#fff", tall=False), "")
P_("Gelatine", box("#8a5ad8", "#fff", tall=False), "")
P_("Kakaopulver", can("#5a2a10", band="#c8843a", tall=False), "")
P_("Kochschokolade", chocbar("#3a1a08", "#2a2a2a"))
P_("Schokoladenstreusel", grains("#5a2a10", "rice", 70))
P_("Mandeln gemahlen", bag("#c8a070", win="#f2e2c0"), "")
P_("Haselnüsse gemahlen", bag("#8a5a2a", win="#d8b888"), "")
P_("Gemüsebouillon", box("#3aa85a", "#fff", tall=False), "🥕")
P_("Hühnerbouillon", box("#f2c21a", "#fff", tall=False), "🐓")
P_("Rindsbouillon", box("#a8382a", "#fff", tall=False), "🐄")
P_("Fondor", spice("#f2e2a0", "#3aa85a"), "")
P_("Pelati", can("#e8302a", band="#fff"), "🍅")
P_("Passata", bottle("#c8201a", "#3aa85a", "tall", label="#fff"), "🍅")
P_("Tomatenpüree", tube("#e8302a", "#fff", "#fff"), "🍅")
P_("Getrocknete Tomaten", jar("#a82a1a", "#3e8e2e", label=None) + dots(32, 44, 10, 10, "#d8401a", 2.6, 3))
P_("Kokosmilch", can("#fff", band="#5a3a1a"), "🥥")
P_("Currypaste rot", jar("#c8201a", "#e8302a"), "")
P_("Currypaste grün", jar("#3a8a2a", "#3aa85a"), "")
P_("Pesto", jar("#4a8a2a", "#3aa85a"), "🌿")
P_("Pesto rosso", jar("#c8401a", "#e8302a"), "🍅")
P_("Tomatensauce", jar("#d8301a", "#f2c21a"), "🍅")
P_("Sugo", jar("#b8281a", "#2a7ad8"), "")
P_("Kichererbsen", can("#e8c070", band="#fff"), "")
P_("Kidneybohnen", can("#8a1a2a", band="#fff"), "")
P_("Weisse Bohnen", can("#e8e2d0", band="#fff"), "")
P_("Schwarze Bohnen", can("#2a2a2a", band="#fff"), "")
P_("Rote Linsen", bag("#e8783a", win="#f28a4a"), "")
P_("Grüne Linsen", bag("#6a7a3a", win="#7a8a4a"), "")
P_("Mais (Dose)", can("#f2c21a", band="#3aa85a"), "🌽")
P_("Champignons (Dose)", can("#8a5a3a", band="#fff"), "🍄")
P_("Artischockenherzen", jar("#a8b870", "#3e8e2e"), "")
P_("Kapern", jar("#6a7a3a", "#8a5ad8", label="#fff", fill=.6), "")
P_("Essiggurken", jar("#6a8a3a", "#3aa85a", label=None) + ''.join(f'<rect x="{x}" y="26" width="7" height="26" rx="3.5" fill="#4a7a2a"/>' for x in (19, 28, 37)))
P_("Silberzwiebeln", jar("#e8eef0", "#c8c8c8", label=None) + dots(32, 42, 10, 9, "#fff", 3, 4))
P_("Oliven grün", jar("#7a8a3a", "#3aa85a", label=None) + dots(32, 42, 10, 8, "#9aa84a", 3.4, 4))
P_("Oliven schwarz", jar("#3a3a3a", "#2a2a2a", label=None) + dots(32, 42, 10, 8, "#1a1a1a", 3.4, 4))
P_("Olivenöl", bottle("#6a7a1a", "#2a2a2a", "tall"), "🫒")
P_("Rapsöl", bottle("#f2d21a", "#3aa85a", "pet"), "🌼")
P_("Sonnenblumenöl", bottle("#f2c21a", "#f2a81a", "pet"), "🌻")
P_("Sesamöl", bottle("#a8681a", "#e8302a", "small"), "")
P_("Weissweinessig", bottle("#e8eac8", "#3aa85a", "small"), "🍇")
P_("Apfelessig", bottle("#e8a83a", "#e8302a", "small"), "🍎")
P_("Balsamico", bottle("#2a1208", "#2a2a2a", "small"), "🍇")
P_("Aceto Balsamico Crema", bottle("#3a1a0a", "#8a5ad8", "squeeze"), "")
P_("Sojasauce", bottle("#2a1208", "#e8302a", "small"), "🫘")
P_("Fischsauce", bottle("#a8681a", "#2a7ad8", "small"), "🐟")
P_("Worcestershiresauce", bottle("#3a1a0a", "#f2a81a", "small"), "")
P_("Sweet-Chili-Sauce", bottle("#e84a2a", "#fff", "small"), "🌶️")
P_("Tabasco", bottle("#c8201a", "#3aa85a", "small", label="#fff"), "")
P_("Sriracha", bottle("#d82a1a", "#3aa85a", "squeeze", label="#fff"), "🐓")
P_("Senf", tube("#f2c21a", "#e8302a"), "")
P_("Dijonsenf", jar("#d8b03a", "#2a2a2a"), "")
P_("Ketchup", bottle("#d8201a", "#fff", "squeeze"), "🍅")
P_("Mayonnaise", bottle("#f8f2d8", "#2a7ad8", "squeeze"), "🥚")
P_("Thomy", tube("#f8f2d8", "#e8302a", "#e8302a"), "")
P_("Salatsauce", bottle("#f2e2a0", "#3aa85a", "small"), "🥗")
P_("French Dressing", bottle("#f8f0e0", "#2a7ad8", "small"), "🥗")
P_("Barbecuesauce", bottle("#6a2a10", "#2a2a2a", "squeeze"), "🔥")
P_("Tahin", jar("#d8c08a", "#2a2a2a"), "")
P_("Hummus", tub("#e8d0a0", "#c8843a"), "")
P_("Nüsse", nuts("#a8703a", "walnut", 2) + nuts("#c8925a", "almond", 3))
P_("Baumnüsse", nuts("#c8964a", "walnut"))
P_("Haselnüsse", nuts("#a8683a", "hazel"))
P_("Mandeln", nuts())
P_("Cashewnüsse", nuts("#f2dcb0", "cashew"))
P_("Pinienkerne", '<path d="M8 54 Q32 30 56 54Z" fill="#f2e2b0"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="5" fill="#f8ecc8" stroke="#d8c08a" stroke-width=".6" transform="rotate({(x*13)%60-30} {x} {y})"/>' for (x, y) in ((20, 46), (28, 42), (36, 40), (44, 46), (32, 50), (24, 52), (40, 52))))
P_("Sonnenblumenkerne", '<path d="M8 54 Q32 30 56 54Z" fill="#3a3a3a"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="5" fill="#2a2a2a" stroke="#d8d8d8" stroke-width=".8" transform="rotate({(x*13)%60-30} {x} {y})"/>' for (x, y) in ((20, 46), (28, 42), (36, 40), (44, 46), (32, 50))))
P_("Kürbiskerne", '<path d="M8 54 Q32 30 56 54Z" fill="#4a6a2a"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="3.4" ry="6" fill="#5a8a2a" transform="rotate({(x*13)%60-30} {x} {y})"/>' for (x, y) in ((20, 46), (28, 42), (36, 40), (44, 46), (32, 50))))
P_("Chiasamen", grains("#3a3a3a", "dot", 90) + dots(32, 46, 10, 20, "#e8e2d8", 1.2, 4))
P_("Leinsamen", grains("#8a5a2a", "rice", 70))
P_("Sesam", grains("#f2e2b0", "rice", 80))

# Süsses
P_("Schokolade", chocbar())
P_("Milchschokolade", chocbar("#8a5030", "#2a7ad8"))
P_("Dunkle Schokolade", chocbar("#3a1a08", "#2a2a2a"))
P_("Weisse Schokolade", chocbar("#f8f0dc", "#d8b06a"))
P_("Schoggistängeli", ''.join(f'<rect x="{x}" y="10" width="9" height="44" rx="3" fill="{c}"/>' for x, c in ((14, "#5a2a10"), (27, "#e8302a"), (40, "#5a2a10"))) + '<rect x="27" y="10" width="9" height="12" rx="3" fill="#d8dce2"/>')
P_("Toblerone", '<path d="M6 46 L52 22 L60 30 L14 54Z" fill="#f2c21a"/><path d="M6 46 L14 54 L10 56 L4 50Z" fill="#c8a010"/>' + ''.join(f'<path d="M{14+k*9} {42-k*4.6} L{18+k*9} {36-k*4.6} L{22+k*9} {38-k*4.6}Z" fill="#c8302a"/>' for k in range(4)))
P_("Ragusa", chocbar("#6a3a1a", "#2a5ad8") + dots(32, 22, 12, 10, "#c8925a", 1.6, 3))
P_("Branchli", ''.join(f'<path d="M{x} 54 Q{x-3} 32 {x+2} 10" stroke="#5a2a10" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M{x-2} 46 l4 -3 M{x-2} 36 l4 -3 M{x-1} 26 l4 -3" stroke="#3a1a08" stroke-width="1.2"/>' for x in (22, 34, 46)))
P_("Bonbons", candy(kind="wrap"))
P_("Gummibärli", candy())
P_("Kaugummi", box("#3ac8e8", "#fff", tall=False), "")
P_("Lutscher", '<path d="M32 34 L32 60" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/><circle cx="32" cy="22" r="16" fill="#f28ab8"/><path d="M32 22 m0 -12 a12 12 0 1 1 -10 6 a8 8 0 1 1 6 4" stroke="#fff" stroke-width="3" fill="none"/>')
P_("Guetzli", cookie())
P_("Butterguetzli", cookie("#f2c26a") + '<circle cx="32" cy="36" r="10" fill="none" stroke="#e0a050" stroke-width="1.6" stroke-dasharray="2 2"/>')
P_("Schoggiguetzli", cookie("#d8963a", chips="#3a1a08"))
P_("Petit Beurre", '<rect x="12" y="16" width="40" height="32" rx="2" fill="#f2c26a"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#f2c26a"/>' for x in range(14, 52, 6) for y in (16, 48)) + dots(32, 32, 10, 12, "#d8963a", 1, 3) + txt(32, 35, "LU", "#c8843a", 7))
P_("Willisauer Ringli", cookie("#d8a04a", ring=True, n=2))
P_("Läckerli", ''.join(f'<rect x="{x}" y="{y}" width="18" height="14" rx="2" fill="#c8843a"/><rect x="{x}" y="{y}" width="18" height="4" rx="2" fill="#f8f2e2"/>' for (x, y) in ((12, 22), (34, 22), (22, 40))))
P_("Biber", '<rect x="10" y="18" width="44" height="30" rx="8" fill="#a8582a"/><rect x="16" y="24" width="32" height="18" rx="5" fill="#f2e2c8"/><path d="M22 30 q4 4 8 0 q4 -4 8 0" stroke="#c8843a" stroke-width="2" fill="none"/>')
P_("Waffeln", '<rect x="10" y="18" width="44" height="30" rx="3" fill="#f2c26a"/>' + ''.join(f'<path d="M{x} 18 L{x} 48" stroke="#d8963a" stroke-width="1.4"/>' for x in range(16, 54, 6)) + ''.join(f'<path d="M10 {y} L54 {y}" stroke="#d8963a" stroke-width="1.4"/>' for y in range(24, 48, 6)))
P_("Kägi fret", '<rect x="12" y="14" width="40" height="36" rx="3" fill="#e8302a"/><rect x="16" y="30" width="32" height="16" rx="2" fill="#f2c26a"/>' + ''.join(f'<path d="M{x} 30 L{x} 46" stroke="#d8963a" stroke-width="1"/>' for x in range(20, 48, 5)) + txt(32, 25, "fret", "#fff", 8))
P_("Darvida", box("#f2a81a", "#fff", tall=False), "🌾")
P_("Chips", chips_())
P_("Paprikachips", chips_("#e8783a", bagc="#e8501a"), "🫑")
P_("Popcorn", popcorn())
P_("Salzstängeli", sticks())
P_("Bretzeli", ''.join(f'<path d="M{x} {y+6} C{x-10} {y+10} {x-12} {y-4} {x-5} {y-6} C{x} {y-7} {x+2} {y} {x} {y+6} C{x-2} {y} {x} {y-7} {x+5} {y-6} C{x+12} {y-4} {x+10} {y+10} {x} {y+6}Z" fill="none" stroke="#a8582a" stroke-width="3.4"/>' for (x, y) in ((20, 26), (44, 28), (32, 46))) + dots(32, 34, 20, 14, "#fff", .9, 4))
P_("Erdnüsse", nuts("#e0b070", "peanut"))
P_("Studentenfutter", nuts("#c8925a", "almond", 2) + nuts("#f2dcb0", "cashew", 2) + dots(32, 40, 18, 8, "#5a2a3a", 2, 6))
P_("Müesliriegel", '<rect x="8" y="22" width="48" height="20" rx="4" fill="#c8964a"/>' + dots(32, 32, 20, 30, "#8a5a2a", 1.4, 3) + dots(32, 32, 20, 10, "#c8202a", 1.6, 5))
P_("Proteinriegel", '<rect x="6" y="22" width="52" height="20" rx="4" fill="#2a2a2a"/><rect x="20" y="22" width="24" height="20" fill="#2a7ad8"/>' + txt(32, 35, "PRO", "#fff", 8))
P_("Glacestängel", icecream("#e8302a", "#fff", stick=True))
P_("Meringues", ''.join(f'<path d="M{x-10} {y+6} Q{x-10} {y-8} {x} {y-12} Q{x+10} {y-8} {x+10} {y+6}Z" fill="#fbf8f0"/><path d="M{x-6} {y} Q{x} {y-8} {x+6} {y}" stroke="#e8e2d0" stroke-width="1.4" fill="none"/>' for (x, y) in ((22, 34), (42, 40))))
P_("Cupcakes", muffin("#f28ab8", "#5ac8fa", chips=False) + dots(32, 22, 12, 10, "#fff", 1.2, 4))
P_("Tiramisu", '<rect x="8" y="20" width="48" height="36" rx="4" fill="#f5ecd8"/><rect x="8" y="20" width="48" height="8" rx="4" fill="#8a4a1a"/><rect x="8" y="34" width="48" height="5" fill="#c8843a"/><rect x="8" y="46" width="48" height="5" fill="#c8843a"/>')

# Getränke
P_("Mineralwasser", bottle("#8ad0f8", "#2a7ad8", "pet", label="#2a7ad8"), "")
P_("Wasser ohne Kohlensäure", bottle("#b8e2fa", "#e8302a", "pet", label="#e8302a"), "")
P_("Wasser mit wenig Kohlensäure", bottle("#9ad8fa", "#3aa85a", "pet", label="#3aa85a"), "")
P_("Orangensaft", juice("#ff9a1a"), "🍊")
P_("Apfelsaft", juice("#f2d03a"), "🍎")
P_("Süssmost", juice("#c8843a", "#f2e8d0"), "🍏")
P_("Multivitaminsaft", juice("#ff7a3a"), "🍓")
P_("Traubensaft", juice("#7a2a6a"), "🍇")
P_("Ananassaft", juice("#ffd21a"), "🍍")
P_("Tomatensaft", juice("#d8201a"), "🍅")
P_("Smoothie", bottle("#e8508a", "#3aa85a", "pet", label="#fff"), "🍌")
P_("Sirup", bottle("#e8203a", "#fff", "tall", label="#fff"), "")
P_("Holundersirup", bottle("#f8ecc8", "#3aa85a", "tall", label="#fff"), "🌼")
P_("Rivella rot", bottle("#c8a060", "#e8302a", "pet", label="#e8302a"), "")
P_("Rivella blau", bottle("#c8a060", "#2a5ad8", "pet", label="#2a5ad8"), "")
P_("Cola", sodacan("#d8201a", "#fff"), "")
P_("Cola Zero", sodacan("#1a1a1a", "#d8201a"), "")
P_("Fanta", sodacan("#ff8a00", "#2a5ad8"), "🍊")
P_("Sprite", sodacan("#3aa85a", "#f2f2f2"), "🍋")
P_("Ginger Ale", sodacan("#e8d0a0", "#3a8a2a"), "")
P_("Tonic Water", sodacan("#e8f0f8", "#2a5ad8"), "")
P_("Eistee", bottle("#c8742a", "#f2c21a", "pet", label="#f2c21a"), "🍋")
P_("Eistee Pfirsich", bottle("#e8943a", "#f28a3a", "pet", label="#f28a3a"), "🍑")
P_("Ovomaltine", can("#f2a81a", band="#2a5ad8", tall=True), "")
P_("Energydrink", sodacan("#2a3ad8", "#c8ccd2"), "⚡")
P_("Kaffeebohnen", coffee("beans"))
P_("Gemahlener Kaffee", bag("#5a2a10", win="#3a1a08"), "☕")
P_("Kaffeekapseln", coffee("capsule"))
P_("Instantkaffee", jar("#4a2a10", "#c8302a"), "☕")
P_("Entkoffeinierter Kaffee", bag("#2a5a3a", win="#3a1a08"), "🌙")
P_("Schwarztee", teabox("#2a2a2a"), "")
P_("Grüntee", teabox("#3aa85a"), "🍃")
P_("Pfefferminztee", teabox("#5ac87a"), "🌿")
P_("Kamillentee", teabox("#f2d21a"), "🌼")
P_("Früchtetee", teabox("#e8305a"), "🍓")
P_("Kräutertee", teabox("#7a9a3a"), "🌿")
P_("Eisteepulver", can("#f2a81a", band="#fff", tall=False), "🧊")
P_("Kakao", mug("#2a7ad8", "#8a4a1a"))
P_("Rotwein", bottle("#4a0a1a", "#8a1a2a", "wine", label="#f5ecd8"), "🍇")
P_("Weisswein", bottle("#c8d87a", "#d8b03a", "wine", label="#fff"), "🍇")
P_("Rosé", bottle("#f2a0b0", "#e8708a", "wine", label="#fff"), "")
P_("Prosecco", bottle("#2a5a2a", "#f2c84a", "wine", label="#fff"), "🥂")
P_("Champagner", bottle("#1a3a1a", "#d8b03a", "wine", label="#1a1a1a"), "🥂")
P_("Schaumwein", bottle("#3a6a3a", "#c8ccd2", "wine", label="#fff"), "🍾")
P_("Bier", bottle("#7a4a10", "#d8b03a", "beer", label="#fff"), "🍺")
P_("Alkoholfreies Bier", bottle("#4a7a2a", "#3aa85a", "beer", label="#fff"), "0️⃣")
P_("Panaché", sodacan("#f2d23a", "#3aa85a"), "🍋")
P_("Apérol", bottle("#ff6a1a", "#2a2a2a", "tall", label="#fff"), "🍊")
P_("Gin", bottle("#c8e2e8", "#2a2a2a", "tall", label="#2a5a8a"), "🌿")
P_("Whisky", bottle("#c8781a", "#2a2a2a", "tall", label="#f5ecd8"), "🥃")
P_("Vodka", bottle("#e8f0f8", "#c8302a", "tall", label="#fff"), "")
P_("Kirsch", bottle("#e8eef0", "#c8202a", "tall", label="#fff"), "🍒")
P_("Grappa", bottle("#f2ecd8", "#2a2a2a", "tall", label="#fff"), "🍇")
P_("Alkoholfreier Wein", bottle("#6a1a2a", "#3aa85a", "wine", label="#fff"), "0️⃣")

# Tiefkühl
P_("Pommes frites", '<path d="M14 30 L50 30 L46 60 L18 60Z" fill="#e8302a"/>' + ''.join(f'<rect x="{x}" y="{y}" width="5" height="26" rx="1.5" fill="#f8d23a" transform="rotate({a} {x} {y+13})"/>' for (x, y, a) in ((18, 8, -10), (24, 6, -4), (30, 4, 0), (36, 6, 5), (42, 8, 10), (27, 10, -2), (34, 10, 3))) + '<path d="M14 30 L50 30 L49 36 L15 36Z" fill="#c8202a"/>')
P_("Kroketten", ''.join(f'<rect x="{x-6}" y="{y-12}" width="12" height="24" rx="6" fill="#d8963a" transform="rotate({a} {x} {y})"/>' + dots(x, y, 5, 8, "#a8682a", 1, x) for (x, y, a) in ((20, 34, -20), (34, 30, 5), (46, 38, 25))))
P_("Rösti (TK)", '<ellipse cx="32" cy="38" rx="26" ry="16" fill="#d8963a"/>' + ''.join(f'<path d="M{x} {y} l6 -2" stroke="#f2c86a" stroke-width="2" stroke-linecap="round"/>' for x in range(12, 52, 6) for y in (30, 38, 46)), "❄️")
P_("Kartoffelstock", '<path d="M6 36 L58 36 Q56 58 32 58 Q8 58 6 36Z" fill="#fff"/><path d="M10 36 Q14 22 24 26 Q30 16 38 24 Q48 20 54 36Z" fill="#fbf2c8"/><path d="M28 28 Q32 24 36 28" stroke="#f2c84a" stroke-width="3" fill="none"/>')
P_("Tiefkühlpizza", '<circle cx="32" cy="34" r="24" fill="#e0a050"/><circle cx="32" cy="34" r="20" fill="#e8402a"/>' + dots(32, 34, 16, 10, "#fbf2d8", 3, 3) + dots(32, 34, 16, 6, "#3e8e2e", 1.6, 5), "❄️")
P_("Flammkuchen", '<rect x="6" y="18" width="52" height="30" rx="8" fill="#e0b060"/><rect x="9" y="21" width="46" height="24" rx="6" fill="#f8f0d8"/>' + dots(32, 33, 18, 10, "#c8404a", 2, 3) + dots(32, 33, 18, 10, "#f2e2b0", 1.6, 5))
P_("TK-Gemüse", bag("#5ac8fa", win="#7ac84a"), "🥦")
P_("TK-Broccoli", bag("#3aa8e8", win="#4a9a2a"), "🥦")
P_("TK-Erbsen", bag("#2a8ad8", win="#7ac84a") + dots(32, 44, 9, 12, "#5aa83a", 2, 4), "")
P_("TK-Spinat", bag("#1a6ab8", win="#2a6a2a"), "")
P_("TK-Mais", bag("#4a9ae8", win="#f2c21a") + dots(32, 44, 9, 12, "#ffd84a", 1.8, 4), "")
P_("TK-Gemüsemischung", bag("#5ab8f8", win="#e8a83a") + dots(32, 44, 9, 6, "#7ac84a", 2.2, 4) + dots(32, 44, 9, 5, "#e8302a", 2, 6), "")
P_("TK-Beeren", bag("#8a5ad8", win="#c8203a") + dots(32, 44, 9, 8, "#3a2a6a", 2.2, 4), "🫐")
P_("Fischstäbli", ''.join(f'<rect x="{10+k*2}" y="{20+k*10}" width="40" height="9" rx="2" fill="#e8a040"/>' + dots(30+k*2, 24.5+k*10, 16, 10, "#c8782a", .9, k) for k in range(3)), "❄️")
P_("TK-Lachs", fish("#ff8a5a", fillet=True), "❄️")
P_("TK-Crevetten", shrimp("#ff9a7a"), "❄️")
P_("Chicken Nuggets", ''.join(f'<path d="M{x-9} {y} Q{x-8} {y-8} {x} {y-8} Q{x+10} {y-7} {x+9} {y+2} Q{x+6} {y+8} {x-2} {y+7} Q{x-10} {y+6} {x-9} {y}Z" fill="#e0a040"/>' + dots(x, y, 6, 6, "#b8782a", 1, x) for (x, y) in ((20, 26), (42, 28), (30, 46))))
P_("Frühlingsrollen", ''.join(f'<rect x="{x-8}" y="{y-18}" width="16" height="36" rx="8" fill="#e8b050" transform="rotate({a} {x} {y})"/><path d="M{x-6} {y-6} l12 3 M{x-6} {y+4} l12 3" stroke="#c8843a" stroke-width="1.2" transform="rotate({a} {x} {y})"/>' for (x, y, a) in ((22, 34, -25), (42, 34, 25))))
P_("Dumplings", ''.join(f'<path d="M{x-12} {y+6} Q{x-12} {y-10} {x} {y-10} Q{x+12} {y-10} {x+12} {y+6}Z" fill="#f8f2e2"/><path d="M{x-8} {y-6} q2 4 4 0 q2 4 4 0 q2 4 4 0" stroke="#d8d0b8" stroke-width="1.2" fill="none"/>' for (x, y) in ((22, 32), (42, 32), (32, 50))))
P_("Gyoza", ''.join(f'<path d="M{x-14} {y+4} Q{x} {y-14} {x+14} {y+4}Z" fill="#f5e2b8"/><path d="M{x-14} {y+4} L{x+14} {y+4}" stroke="#c8843a" stroke-width="3"/><path d="M{x-8} {y-4} l2 3 M{x-2} {y-7} l1 3 M{x+4} {y-6} l0 3" stroke="#d8c08a" stroke-width="1.2"/>' for (x, y) in ((22, 30), (42, 30), (32, 48))))
P_("TK-Lasagne", '<rect x="8" y="22" width="48" height="30" rx="4" fill="#c8ccd2"/><rect x="11" y="25" width="42" height="24" rx="3" fill="#e8402a"/>' + dots(32, 37, 16, 14, "#f8e2a0", 2.2, 3), "❄️")
P_("Glace", tub("#f8c8d8", "#e8508a"), "🍨")
P_("Sorbet", tub("#f8e8a0", "#f2c21a"), "🍋")
P_("Cornet", icecream())
P_("Eiswürfel", ''.join(f'<path d="M{x-8} {y-4} L{x} {y-9} L{x+8} {y-4} L{x} {y+1}Z" fill="#e8f6fe"/><path d="M{x-8} {y-4} L{x} {y+1} L{x} {y+11} L{x-8} {y+6}Z" fill="#b8e2f8"/><path d="M{x} {y+1} L{x+8} {y-4} L{x+8} {y+6} L{x} {y+11}Z" fill="#8ad0f2"/>' for (x, y) in ((22, 40), (42, 40), (32, 24))))
P_("TK-Brötli", roll_("#f2d8a8", cut=True), "❄️")
P_("TK-Gipfeli", croissant("#f2c87a"), "❄️")

# Haushalt
P_("WC-Papier", roll("#fff", n=2), "")
P_("Haushaltpapier", roll("#fff") + '<path d="M20 30 q4 4 8 0 q4 -4 8 0 M20 42 q4 4 8 0 q4 -4 8 0" stroke="#5ac8fa" stroke-width="1.6" fill="none"/>')
P_("Taschentücher", box("#8ac8f0", "#5aa8e0", tall=False) + '<path d="M26 20 Q30 6 36 12 Q42 18 38 22Z" fill="#fff"/>')
P_("Servietten", ''.join(f'<path d="M{10+k*3} {20+k*7} L{50+k*3} {20+k*7} L{54+k*3} {40+k*7} L{14+k*3} {40+k*7}Z" fill="{["#e8302a","#fff","#3aa85a"][k]}"/>' for k in range(3)))
P_("Spülmittel", bottle("#3ac85a", "#fff", "squeeze", label="#fff"), "🍋")
P_("Schwämme", '<rect x="10" y="22" width="44" height="24" rx="4" fill="#f2d21a"/><rect x="10" y="22" width="44" height="8" rx="3" fill="#3aa85a"/>' + dots(32, 40, 18, 18, "#d8b010", 1.3, 4))
P_("Abwaschbürste", '<path d="M14 54 L36 26" stroke="#2a7ad8" stroke-width="6" stroke-linecap="round"/><circle cx="42" cy="20" r="10" fill="#f2f2f2"/>' + ''.join(f'<path d="M{34+k*3} {12+k} l-4 -4" stroke="#c8c8c8" stroke-width="1.4"/>' for k in range(6)))
P_("Geschirrspültabs", ''.join(f'<rect x="{x-9}" y="{y-6}" width="18" height="12" rx="2" fill="#f5f5f5"/><rect x="{x-9}" y="{y-6}" width="9" height="12" rx="2" fill="#2a7ad8"/><circle cx="{x+3}" cy="{y}" r="2.4" fill="#e8302a"/>' for (x, y) in ((22, 26), (42, 30), (30, 46))))
P_("Klarspüler", bottle("#5ac8fa", "#2a5ad8", "pet", label="#fff"), "✨")
P_("Regeneriersalz", bag("#2a7ad8", win="#fff"), "🧂")
P_("Waschmittel", box("#e8501a", "#fff", tall=True), "👕")
P_("Flüssigwaschmittel", '<path d="M14 18 L42 18 L48 26 L48 58 L14 58Z" fill="#2a7ad8"/><path d="M42 18 L48 26 L48 58 L42 58Z" fill="#1a5ab8"/><rect x="20" y="10" width="12" height="9" rx="2" fill="#f2f2f2"/><path d="M36 22 Q46 22 46 32" stroke="#1a5ab8" stroke-width="4" fill="none"/><rect x="18" y="32" width="22" height="18" rx="3" fill="#fff"/>', "👕")
P_("Feinwaschmittel", bottle("#d8a8f0", "#8a5ad8", "pet", label="#fff"), "👚")
P_("Weichspüler", bottle("#f2a8c8", "#e8508a", "pet", label="#fff"), "🌸")
P_("Fleckenentferner", spray("#ff8a1a", "#fff"), "✨")
P_("Allzweckreiniger", spray("#3ac85a", "#fff"), "")
P_("Badreiniger", spray("#5ac8fa", "#2a5ad8"), "🛁")
P_("WC-Reiniger", '<path d="M18 22 L46 22 L48 58 L16 58Z" fill="#2a5ad8"/><path d="M24 22 L26 12 L40 6 L42 10 L34 14 L38 22Z" fill="#2a5ad8"/><rect x="20" y="32" width="24" height="16" rx="3" fill="#fff"/>', "🚽")
P_("Glasreiniger", spray("#5ab8f8", "#fff"), "🪟")
P_("Entkalker", bottle("#e8f0f8", "#e8302a", "pet", label="#e8302a"), "💧")
P_("Bodenreiniger", bottle("#f2c21a", "#3aa85a", "pet", label="#fff"), "🧹")
P_("Desinfektionsmittel", pump("#fff", "#2a7ad8"), "🦠")
P_("Putzlappen", ''.join(f'<path d="M{8+k*4} {22+k*8} L{48+k*4} {18+k*8} L{54+k*4} {34+k*8} L{14+k*4} {38+k*8}Z" fill="{["#5ac8fa","#f2c21a","#f28ab8"][k]}"/>' for k in range(3)))
P_("Mikrofasertücher", ''.join(f'<path d="M{8+k*4} {22+k*8} L{48+k*4} {18+k*8} L{54+k*4} {34+k*8} L{14+k*4} {38+k*8}Z" fill="{["#2a7ad8","#3aa85a","#8a5ad8"][k]}"/>' for k in range(3)) + dots(36, 44, 14, 20, "#ffffff40", .8, 4))
P_("Gummihandschuhe", '<path d="M18 58 L18 34 L14 20 Q14 16 18 18 L22 28 L22 12 Q24 8 26 12 L28 26 L30 10 Q32 6 34 10 L34 26 L38 14 Q40 10 42 14 L40 34 Q48 30 50 34 Q42 44 40 58Z" fill="#f2d21a"/>' + '<rect x="16" y="50" width="26" height="8" fill="#e8b010"/>')
P_("Abfallsäcke 35 l", '<path d="M12 22 Q8 52 18 58 L46 58 Q56 52 52 22Z" fill="#2a2a2a"/><path d="M12 22 Q20 14 26 20 Q32 10 38 20 Q44 14 52 22Z" fill="#3a3a3a"/><path d="M28 18 l4 -6 l4 6" stroke="#f2c21a" stroke-width="2.4" fill="none"/>' + txt(32, 46, "35", "#fff", 11))
P_("Abfallsäcke 17 l", '<path d="M16 28 Q12 52 20 58 L44 58 Q52 52 48 28Z" fill="#2a2a2a"/><path d="M16 28 Q22 20 28 26 Q32 18 36 26 Q42 20 48 28Z" fill="#3a3a3a"/><path d="M28 24 l4 -6 l4 6" stroke="#e8302a" stroke-width="2.4" fill="none"/>' + txt(32, 48, "17", "#fff", 11))
P_("Kompostsäckli", '<path d="M14 22 Q10 52 20 58 L44 58 Q54 52 50 22Z" fill="#7ac84a"/><path d="M14 22 Q22 14 28 20 Q32 10 36 20 Q42 14 50 22Z" fill="#9ad86a"/>', "🍂")
P_("Alufolie", '<rect x="6" y="24" width="52" height="18" rx="9" fill="#c8ccd2"/><ellipse cx="58" cy="33" rx="4" ry="9" fill="#9aa0a8"/><path d="M10 42 L50 42 L54 56 L14 56Z" fill="#e2e6ea"/>' + hl(20, 28, 10, 1.6, .7, 0))
P_("Frischhaltefolie", '<rect x="6" y="24" width="52" height="18" rx="9" fill="#d8eef8" opacity=".9"/><ellipse cx="58" cy="33" rx="4" ry="9" fill="#a8d0e8"/><path d="M10 42 L50 42 L54 56 L14 56Z" fill="#e8f6fe" opacity=".8"/>' + hl(20, 28, 10, 1.6, .8, 0))
P_("Backpapier", '<rect x="6" y="24" width="52" height="18" rx="9" fill="#f5ecd8"/><ellipse cx="58" cy="33" rx="4" ry="9" fill="#d8c8a8"/><path d="M10 42 L50 42 L54 56 L14 56Z" fill="#fbf4e2"/>')
P_("Gefrierbeutel", '<path d="M14 12 L50 12 L50 58 L14 58Z" fill="#e8f6fe" opacity=".9"/><rect x="14" y="12" width="36" height="6" fill="#5ac8fa"/>', "❄️")
P_("Zipbeutel", '<path d="M14 12 L50 12 L50 58 L14 58Z" fill="#e8f6fe" opacity=".9"/><rect x="14" y="12" width="36" height="6" fill="#3aa85a"/><rect x="44" y="9" width="8" height="12" rx="2" fill="#2a7a4a"/>')
P_("Wäscheklammern", ''.join(f'<rect x="{x}" y="14" width="8" height="38" rx="2" fill="{c}" transform="rotate({a} {x+4} 33)"/>' for (x, c, a) in ((16, "#e8302a", -15), (28, "#2a7ad8", 0), (40, "#3aa85a", 15))))
P_("Batterien AA", ''.join(f'<rect x="{x}" y="14" width="12" height="40" rx="2" fill="#1a1a1a"/><rect x="{x}" y="14" width="12" height="14" rx="2" fill="#f2a81a"/><rect x="{x+3}" y="10" width="6" height="5" rx="1" fill="#c8ccd2"/>' for x in (16, 36)) + txt(22, 44, "AA", "#fff", 6.5) + txt(42, 44, "AA", "#fff", 6.5))
P_("Batterien AAA", ''.join(f'<rect x="{x}" y="18" width="9" height="36" rx="2" fill="#1a1a1a"/><rect x="{x}" y="18" width="9" height="12" rx="2" fill="#2a7ad8"/><rect x="{x+2.5}" y="14" width="4" height="5" rx="1" fill="#c8ccd2"/>' for x in (14, 28, 42)))
P_("Glühbirnen", '<circle cx="32" cy="26" r="16" fill="#ffe46a"/><path d="M24 38 L40 38 L38 46 L26 46Z" fill="#ffd21a"/><rect x="25" y="46" width="14" height="10" rx="2" fill="#9aa0a8"/><path d="M27 50 L37 50 M27 53 L37 53" stroke="#6a7078" stroke-width="1.2"/>' + hl(26, 20, 4, 2.4, .7))
P_("Kerzen", ''.join(f'<rect x="{x-6}" y="{y}" width="12" height="{58-y}" rx="2" fill="#fbf4e2"/><path d="M{x} {y-2} Q{x-4} {y-8} {x} {y-14} Q{x+4} {y-8} {x} {y-2}Z" fill="#ffb21a"/>' for (x, y) in ((22, 22), (40, 30))))
P_("Teelichter", ''.join(f'<ellipse cx="{x}" cy="{y+6}" rx="10" ry="4" fill="#c8ccd2"/><rect x="{x-10}" y="{y}" width="20" height="6" fill="#d8dce2"/><ellipse cx="{x}" cy="{y}" rx="10" ry="4" fill="#fbf4e2"/><path d="M{x} {y-1} Q{x-3} {y-6} {x} {y-11} Q{x+3} {y-6} {x} {y-1}Z" fill="#ffb21a"/>' for (x, y) in ((20, 34), (44, 34), (32, 50))))
P_("Zündhölzer", box("#e8302a", "#f2c21a", tall=False) + ''.join(f'<path d="M{x} 18 L{x+2} 4" stroke="#e8c88a" stroke-width="2"/><circle cx="{x+2}" cy="4" r="2" fill="#c8202a"/>' for x in (22, 28, 34)))
P_("Feueranzünder", ''.join(f'<rect x="{x-7}" y="{y-5}" width="14" height="10" rx="1" fill="#f8f4e8"/>' for (x, y) in ((20, 44), (36, 44), (28, 34))) + '<path d="M28 28 Q20 18 28 6 Q30 16 36 14 Q40 24 28 28Z" fill="#ff8a1a"/>')
P_("Insektenspray", can("#3aa85a", band="#f2c21a", tall=True), "🦟")
P_("Klebeband", '<circle cx="32" cy="34" r="20" fill="#e8d8a8" opacity=".9"/><circle cx="32" cy="34" r="11" fill="#c8a870"/><circle cx="32" cy="34" r="8" fill="#f5f7f9"/><path d="M50 40 L60 52 L54 56 L46 44Z" fill="#e8d8a8" opacity=".9"/>')
P_("Kehrichtmarken", ''.join(f'<rect x="{12+k*6}" y="{14+k*6}" width="30" height="20" rx="2" fill="{["#3aa85a","#f2c21a","#e8302a"][k]}"/><rect x="{15+k*6}" y="{17+k*6}" width="24" height="14" rx="1" fill="none" stroke="#fff" stroke-width="1" stroke-dasharray="2 1.5"/>' for k in range(3)))

# Pflege
for nm, c, cap, ov, kind in (("Duschgel", "#5ac8fa", "#2a5ad8", "🚿", "squeeze"), ("Shampoo", "#f28ab8", "#fff", "💇", "squeeze"), ("Spülung", "#c8a0e8", "#fff", "💇", "squeeze"), ("Haarkur", "#f2d07a", "#c8843a", "💆", "squeeze"), ("Haarspray", "#d8dce2", "#e8302a", "💇", "spray"), ("Bodylotion", "#fbe8d8", "#e8a07a", "✨", "pump"), ("After-Sun", "#c8f0e8", "#3ab8a8", "☀️", "squeeze"), ("Deo", "#2a3a5a", "#c8ccd2", "🌬️", "deo"), ("Rasierschaum", "#2a7ad8", "#fff", "🪒", "can"), ("Aftershave", "#5aa8d8", "#c8ccd2", "", "small"), ("Make-up-Entferner", "#f8d8e8", "#e8508a", "💄", "pet"), ("Mundspülung", "#3ac8a8", "#fff", "", "pet"), ("Desinfektionsspray", "#fff", "#e8302a", "🦠", "spray")):
    if kind == "squeeze": s = bottle(c, cap, "squeeze", label="#fff")
    elif kind == "pump": s = pump(c, cap)
    elif kind == "spray": s = spray(c, cap)
    elif kind == "can": s = can(c, band="#fff", tall=True)
    elif kind == "deo": s = '<rect x="22" y="14" width="20" height="44" rx="6" fill="' + c + '"/><rect x="22" y="8" width="20" height="10" rx="4" fill="' + cap + '"/><rect x="25" y="28" width="14" height="16" rx="2" fill="#fff"/>'
    else: s = bottle(c, cap, kind, label="#fff")
    P_(nm, s, ov)
P_("Haargel", tub("#5ac8fa", "#2a5ad8"), "💇")
P_("Handcreme", tube("#fbe8d8", "#e8a07a", "#fff"), "🤲")
P_("Gesichtscreme", tub("#fff", "#d8b0d8"), "🙂")
P_("Sonnencreme", tube("#ff9a1a", "#2a7ad8", "#fff"), "☀️")
P_("Lippenpflege", '<rect x="24" y="24" width="16" height="34" rx="3" fill="#e8508a"/><rect x="26" y="12" width="12" height="14" rx="4" fill="#f8b8c8"/><rect x="24" y="30" width="16" height="6" fill="#fff"/>', "")
P_("Handseife", pump("#f2c8a0", "#fff"), "🤲")
P_("Seife", '<path d="M8 36 Q8 24 22 24 L42 24 Q56 24 56 36 Q56 48 42 48 L22 48 Q8 48 8 36Z" fill="#f2b8d8"/><path d="M8 38 Q8 50 22 50 L42 50 Q56 50 56 38" stroke="#d898b8" stroke-width="3" fill="none"/>' + dots(46, 18, 8, 5, "#d8eef8", 2.6, 3) + hl(22, 30, 8, 2.4, .5, 0))
P_("Zahnpasta", tube("#fff", "#2a7ad8", "#e8302a") + '<path d="M32 58 Q30 62 36 62" stroke="#5ac8fa" stroke-width="2.4" fill="none"/>')
P_("Zahnbürste", '<path d="M10 56 L44 18" stroke="#2a7ad8" stroke-width="6" stroke-linecap="round"/><path d="M42 20 L54 8" stroke="#2a7ad8" stroke-width="7" stroke-linecap="round"/>' + ''.join(f'<path d="M{44+k*2.6} {18-k*2.6} l-6 -6" stroke="#fff" stroke-width="2"/>' for k in range(5)))
P_("Zahnseide", '<rect x="16" y="22" width="32" height="28" rx="10" fill="#fff"/><rect x="16" y="22" width="32" height="10" rx="5" fill="#5ac8fa"/><path d="M48 28 Q58 20 60 8" stroke="#e8f6fe" stroke-width="1.6" fill="none"/>')
P_("Rasierer", '<path d="M30 58 L32 26" stroke="#2a5ad8" stroke-width="6" stroke-linecap="round"/><rect x="16" y="12" width="32" height="14" rx="3" fill="#c8ccd2"/><path d="M18 16 L46 16 M18 20 L46 20" stroke="#6a7078" stroke-width="1.2"/>')
P_("Rasierklingen", box("#2a5ad8", "#c8ccd2", tall=False), "🪒")
P_("Wattestäbchen", ''.join(f'<path d="M{x} 54 L{x+8} 12" stroke="#fff" stroke-width="2.2"/><ellipse cx="{x}" cy="56" rx="3" ry="5" fill="#fff"/><ellipse cx="{x+8}" cy="10" rx="3" ry="5" fill="#fff"/>' for x in (18, 28, 38)) + '<rect x="10" y="28" width="44" height="14" rx="3" fill="#5ac8fa" opacity=".5"/>')
P_("Wattepads", ''.join(f'<ellipse cx="32" cy="{48-k*6}" rx="20" ry="7" fill="#fff" stroke="#e8eaee" stroke-width="1"/>' for k in range(4)) + dots(32, 30, 14, 10, "#e8eaee", 1, 3))
P_("Tampons", box("#f2a8c8", "#fff", tall=True), "")
P_("Binden", box("#8ac8f0", "#fff", tall=False), "")
P_("Slipeinlagen", box("#c8f0d8", "#fff", tall=False), "")
for nm, c, ov in (("Schmerzmittel", "#e8302a", "💊"), ("Paracetamol", "#2a7ad8", "💊"), ("Ibuprofen", "#f2a81a", "💊"), ("Halstabletten", "#3ac85a", "🍬")):
    P_(nm, pills(c), ov)
P_("Vitamine", jar("#f2a81a", "#fff", label="#fff", fill=.7), "🍊")
P_("Magnesium", '<rect x="18" y="12" width="28" height="46" rx="5" fill="#f2f2f2"/><rect x="18" y="12" width="28" height="10" rx="5" fill="#2a7ad8"/><rect x="22" y="28" width="20" height="20" rx="2" fill="#2a7ad8"/>' + txt(32, 42, "Mg", "#fff", 9))
P_("Vitamin D", jar("#ffd21a", "#f2a81a", label="#fff", fill=.6) + txt(32, 43, "D", "#f2a81a", 12))
P_("Hustenbonbons", candy(("#3ac85a", "#5ac8fa", "#3ac85a", "#5ac8fa"), "wrap"))
P_("Nasenspray", '<rect x="22" y="26" width="20" height="32" rx="4" fill="#fff"/><path d="M26 26 L28 8 L36 8 L38 26Z" fill="#2a7ad8"/><rect x="24" y="34" width="16" height="14" rx="2" fill="#5ac8fa"/>')
P_("Augentropfen", '<path d="M24 58 L24 30 L28 22 L36 22 L40 30 L40 58Z" fill="#fff"/><path d="M28 22 L30 8 L34 8 L36 22Z" fill="#5ac8fa"/><rect x="26" y="36" width="12" height="14" rx="2" fill="#2a7ad8"/>', "👁️")
P_("Pflaster", '<rect x="6" y="24" width="52" height="18" rx="9" fill="#f2c8a0" transform="rotate(-25 32 33)"/><rect x="22" y="26" width="20" height="14" rx="2" fill="#fbecd8" transform="rotate(-25 32 33)"/>' + dots(32, 33, 6, 6, "#e8b890", .9, 2))
P_("Verband", '<rect x="10" y="20" width="30" height="34" rx="15" fill="#fbfbf6"/><ellipse cx="25" cy="20" rx="15" ry="5" fill="#f2f2ea"/><path d="M40 30 L58 36 L58 48 L40 44Z" fill="#fbfbf6"/>' + ''.join(f'<path d="M{x} 22 L{x} 54" stroke="#e8e8e0" stroke-width="1"/>' for x in (16, 22, 28, 34)))
P_("Fiebermesser", '<rect x="8" y="26" width="44" height="12" rx="6" fill="#fff" transform="rotate(-30 30 32)"/><rect x="18" y="27" width="16" height="10" rx="2" fill="#5ac8fa" transform="rotate(-30 30 32)"/><path d="M48 18 L58 12" stroke="#c8ccd2" stroke-width="4" stroke-linecap="round"/>' + txt(26, 37, "37°", "#1a1a1a", 6))
P_("Masken", '<path d="M12 24 Q32 16 52 24 L50 42 Q32 52 14 42Z" fill="#8ac8f0"/><path d="M16 30 L48 30 M16 36 L48 36" stroke="#5aa8e0" stroke-width="1.4"/><path d="M12 26 Q2 32 12 40 M52 26 Q62 32 52 40" stroke="#fff" stroke-width="2" fill="none"/>')
P_("Mückenschutz", spray("#3aa85a", "#f2c21a"), "🦟")
P_("Wundsalbe", tube("#fff", "#3aa85a", "#3aa85a"), "🩹")
P_("Windeln", '<path d="M8 20 L56 20 Q56 34 48 38 Q42 54 32 54 Q22 54 16 38 Q8 34 8 20Z" fill="#fff"/><path d="M8 20 L56 20 L56 26 L8 26Z" fill="#8ac8f0"/><path d="M22 36 Q32 44 42 36" stroke="#e8eaee" stroke-width="2" fill="none"/>' + dots(32, 30, 10, 6, "#f2c21a", 1.4, 4), "👶")
P_("Feuchttücher", '<rect x="6" y="24" width="52" height="28" rx="8" fill="#8ad8f0"/><rect x="18" y="18" width="28" height="10" rx="4" fill="#2a8ad8"/><path d="M26 22 Q32 10 38 22" fill="#fff"/>', "👶")
P_("Babybrei", jar("#f2a83a", "#fff", label="#fff", fill=.85), "👶")
P_("Babymilch", can("#f8f4e8", band="#8ac8f0", tall=True), "🍼")

# Tier
P_("Katzenfutter nass", '<rect x="10" y="26" width="44" height="24" rx="4" fill="#c8ccd2"/><rect x="10" y="26" width="44" height="6" fill="#9aa0a8"/><rect x="14" y="34" width="36" height="12" rx="2" fill="#8a5ad8"/>', "🐈")
P_("Katzenfutter trocken", bag("#8a5ad8", win="#c8843a"), "🐈")
P_("Katzensnacks", bag("#f28ab8", win="#c8843a"), "🐟")
P_("Katzenstreu", bag("#9aa0a8", win="#e8e2d8"), "🐈")
P_("Katzenmilch", carton("#f8f4e8", top="#8a5ad8"), "🐈")
P_("Hundefutter nass", can("#c8302a", band="#fff"), "🐕")
P_("Hundefutter trocken", bag("#c8302a", win="#a8683a"), "🐕")
P_("Hundesnacks", bag("#f2a81a", win="#a8683a"), "🦴")
P_("Kauknochen", '<path d="M14 40 L50 24" stroke="#f5efe2" stroke-width="9" stroke-linecap="round"/><circle cx="12" cy="36" r="6" fill="#f5efe2"/><circle cx="16" cy="46" r="6" fill="#f5efe2"/><circle cx="48" cy="18" r="6" fill="#f5efe2"/><circle cx="52" cy="28" r="6" fill="#f5efe2"/>' + hl(30, 30, 10, 2, .4, -24))
P_("Robidog-Säckli", '<rect x="16" y="24" width="32" height="18" rx="9" fill="#3aa85a"/><ellipse cx="48" cy="33" rx="4" ry="9" fill="#2a7a3a"/><path d="M14 42 L46 42 L50 56 L18 56Z" fill="#5ac87a"/>', "🐕")
P_("Hundeshampoo", bottle("#f2c21a", "#2a7ad8", "squeeze", label="#fff"), "🐕")
P_("Kaninchenfutter", bag("#3aa85a", win="#c8a050"), "🐇")
P_("Nagerfutter", bag("#f2a81a", win="#c8a050"), "🐹")
P_("Heu", '<path d="M8 56 Q32 18 56 56Z" fill="#d8c060"/>' + ''.join(f'<path d="M{x} 56 Q{x+4} 40 {x+10} 30" stroke="#b8a040" stroke-width="1.4" fill="none"/>' for x in range(12, 50, 5)))
P_("Einstreu", bag("#c8a070", win="#e8d8b0"), "🐹")
P_("Vogelfutter", bag("#5ac8fa", win="#e8c870") + dots(32, 44, 9, 14, "#8a5a2a", 1.2, 4), "🐦")
P_("Meisenknödel", '<path d="M32 6 L32 18" stroke="#3aa85a" stroke-width="2"/><circle cx="32" cy="36" r="18" fill="#c8a870"/>' + dots(32, 36, 15, 40, "#6a4a2a", 1.4, 4) + '<path d="M14 30 L50 30 M14 40 L50 40 M32 18 L32 54" stroke="#3aa85a" stroke-width="1.6"/>', "🐦")
P_("Fischfutter", can("#2a8ad8", band="#f2c21a", tall=True), "🐠")
P_("Schildkrötenfutter", can("#3aa85a", band="#fff", tall=True), "🐢")
P_("Tierspielzeug", '<circle cx="32" cy="36" r="18" fill="#e8302a"/><path d="M14 36 Q32 26 50 36 M14 36 Q32 46 50 36" stroke="#fff" stroke-width="3" fill="none"/>' + hl(26, 28, 5, 2.4, .5))
P_("Zecken- & Flohschutz", box("#3aa85a", "#fff", tall=False), "🐾")
P_("Tierbürste", '<path d="M10 56 L30 32" stroke="#8a5a2a" stroke-width="6" stroke-linecap="round"/><rect x="26" y="12" width="30" height="20" rx="6" fill="#a8683a" transform="rotate(-40 41 22)"/>' + ''.join(f'<path d="M{34+k*4} {30-k*4} l4 4" stroke="#2a2a2a" stroke-width="1.4"/>' for k in range(5)))

# Garten / Werkzeug
P_("Blumenerde", bag("#3a2a1a", win="#5a3a22"), "🌸")
P_("Gemüseerde", bag("#4a3a1a", win="#5a3a22"), "🥕")
P_("Kräutererde", bag("#2a3a1a", win="#5a3a22"), "🌿")
P_("Dünger", bottle("#3aa85a", "#2a5a2a", "pet", label="#fff"), "🌱")
P_("Rasendünger", bag("#3aa85a", win="#7ac84a"), "🌱")
P_("Rasensamen", box("#7ac84a", "#fff", tall=False), "🌱")
P_("Gemüsesamen", '<rect x="16" y="10" width="32" height="46" rx="3" fill="#fff"/><rect x="20" y="14" width="24" height="26" rx="2" fill="#e8302a"/>', "🥕")
P_("Kräutersamen", '<rect x="16" y="10" width="32" height="46" rx="3" fill="#fff"/><rect x="20" y="14" width="24" height="26" rx="2" fill="#3aa85a"/>', "🌿")
P_("Blumenzwiebeln", ''.join(f'<path d="M{x} {y-12} Q{x+3} {y-6} {x+9} {y-2} Q{x+10} {y+8} {x} {y+8} Q{x-10} {y+8} {x-9} {y-2} Q{x-3} {y-6} {x} {y-12}Z" fill="#c8945a"/><path d="M{x} {y-12} L{x+2} {y-18}" stroke="#7ac84a" stroke-width="2"/>' for (x, y) in ((22, 44), (42, 46), (32, 30))))
P_("Topfpflanzen", '<path d="M18 40 L46 40 L42 60 L22 60Z" fill="#c8643a"/><rect x="16" y="36" width="32" height="6" rx="2" fill="#a8502a"/>' + ''.join(f'<path d="M32 38 Q{32+dx} 24 {32+dx*1.4} 10" stroke="#3a8a2a" stroke-width="2" fill="none"/><ellipse cx="{32+dx*1.4}" cy="12" rx="5" ry="8" fill="#4caf3f" transform="rotate({dx*3} {32+dx*1.4} 12)"/>' for dx in (-10, 0, 10)), "")
P_("Kräutertöpfe", ''.join(f'<path d="M{x-9} 40 L{x+9} 40 L{x+7} 58 L{x-7} 58Z" fill="#c8643a"/><circle cx="{x}" cy="32" r="9" fill="{c}"/>' + dots(x, 32, 7, 8, sh(c,-.2), 1.4, x) for (x, c) in ((20, "#4caf3f"), (44, "#7ab84a"))))
P_("Blumentöpfe", ''.join(f'<path d="M{x-11} {y} L{x+11} {y} L{x+8} {y+20} L{x-8} {y+20}Z" fill="#c8643a"/><rect x="{x-12}" y="{y-4}" width="24" height="5" rx="1.5" fill="#a8502a"/>' for (x, y) in ((22, 34), (42, 38))))
P_("Untersetzer", ''.join(f'<ellipse cx="32" cy="{44-k*8}" rx="24" ry="7" fill="#c8643a"/><ellipse cx="32" cy="{42-k*8}" rx="20" ry="5" fill="#a8502a"/>' for k in range(3)))
P_("Giesskanne", '<path d="M14 26 L40 26 L42 56 L12 56Z" fill="#3aa85a"/><path d="M40 34 L58 16" stroke="#3aa85a" stroke-width="5" stroke-linecap="round"/><ellipse cx="58" cy="15" rx="4" ry="3" fill="#2a7a3a"/><path d="M16 26 Q26 12 38 26" stroke="#2a7a3a" stroke-width="3.4" fill="none"/><path d="M12 32 Q4 40 12 48" stroke="#2a7a3a" stroke-width="3.4" fill="none"/>')
P_("Gartenschlauch", '<circle cx="30" cy="36" r="20" fill="none" stroke="#3aa85a" stroke-width="6"/><circle cx="30" cy="36" r="12" fill="none" stroke="#2a8a4a" stroke-width="6"/><path d="M48 44 L60 56" stroke="#3aa85a" stroke-width="6" stroke-linecap="round"/><rect x="54" y="50" width="8" height="10" rx="2" fill="#f2a81a" transform="rotate(-45 58 55)"/>')
P_("Gartenschere", '<path d="M30 30 L52 8 L56 12 L34 34Z" fill="#c8ccd2"/><path d="M34 30 L12 8 Q8 12 30 34Z" fill="#9aa0a8"/><path d="M30 34 L14 56" stroke="#e8302a" stroke-width="6" stroke-linecap="round"/><path d="M34 34 L46 58" stroke="#e8302a" stroke-width="6" stroke-linecap="round"/><circle cx="32" cy="32" r="3" fill="#6a7078"/>')
P_("Gartenhandschuhe", '<path d="M18 58 L18 34 L14 20 Q14 16 18 18 L22 28 L22 12 Q24 8 26 12 L28 26 L30 10 Q32 6 34 10 L34 26 L38 14 Q40 10 42 14 L40 34 Q48 30 50 34 Q42 44 40 58Z" fill="#7ac84a"/><rect x="16" y="50" width="26" height="8" fill="#3a8a2a"/>' + dots(30, 30, 10, 10, "#5aa83a", 1.2, 4))
P_("Schneckenkörner", bag("#2a5ad8", win="#5ac8fa"), "🐌")
P_("Grillkohle", bag("#2a2a2a", win="#1a1a1a"), "🔥")
P_("Anzündwürfel", ''.join(f'<path d="M{x-7} {y-4} L{x} {y-8} L{x+7} {y-4} L{x} {y}Z" fill="#f8f4e8"/><path d="M{x-7} {y-4} L{x} {y} L{x} {y+8} L{x-7} {y+4}Z" fill="#e8e2d0"/><path d="M{x} {y} L{x+7} {y-4} L{x+7} {y+4} L{x} {y+8}Z" fill="#d8d0b8"/>' for (x, y) in ((22, 44), (42, 44), (32, 30))) + '<path d="M32 22 Q26 14 32 4 Q34 12 38 10 Q40 18 32 22Z" fill="#ff8a1a"/>')
P_("Gaskartusche", '<ellipse cx="32" cy="52" rx="18" ry="6" fill="#1a5ab8"/><rect x="14" y="26" width="36" height="26" fill="#2a7ad8"/><path d="M14 26 Q14 14 32 14 Q50 14 50 26Z" fill="#3a8ae8"/><rect x="28" y="6" width="8" height="9" rx="1" fill="#c8ccd2"/>' + txt(32, 44, "GAS", "#fff", 8))
P_("Brennholz", ''.join(f'<rect x="{x}" y="{y}" width="44" height="12" rx="6" fill="#a8683a" transform="rotate({a} {x+22} {y+6})"/><ellipse cx="{x+44}" cy="{y+6}" rx="5" ry="6" fill="#e8c890" transform="rotate({a} {x+22} {y+6})"/>' for (x, y, a) in ((8, 40, -8), (8, 26, 6), (10, 12, -4))))
P_("Nägel", ''.join(f'<path d="M{x} 14 L{x} 54" stroke="#9aa0a8" stroke-width="3"/><rect x="{x-5}" y="10" width="10" height="4" rx="1" fill="#6a7078"/><path d="M{x-1.5} 54 L{x} 60 L{x+1.5} 54Z" fill="#9aa0a8"/>' for x in (20, 32, 44)))
P_("Schrauben", ''.join(f'<path d="M{x} 18 L{x} 52" stroke="#c8ccd2" stroke-width="4"/>' + ''.join(f'<path d="M{x-3} {y} L{x+3} {y-3}" stroke="#6a7078" stroke-width="1.2"/>' for y in range(22, 52, 4)) + f'<ellipse cx="{x}" cy="16" rx="7" ry="4" fill="#9aa0a8"/><path d="M{x-4} 16 L{x+4} 16" stroke="#4a5058" stroke-width="1.4"/>' for x in (22, 42)))
P_("Dübel", ''.join(f'<rect x="{x-5}" y="14" width="10" height="38" rx="3" fill="#c8c8c8"/>' + ''.join(f'<path d="M{x-5} {y} L{x+5} {y}" stroke="#9aa0a8" stroke-width="1.6"/>' for y in range(20, 50, 5)) for x in (20, 32, 44)))
P_("Schraubenzieher", '<path d="M8 56 L28 36" stroke="#e8302a" stroke-width="9" stroke-linecap="round"/><path d="M28 36 L52 12" stroke="#9aa0a8" stroke-width="3.4" stroke-linecap="round"/><path d="M50 10 L56 8 L54 14Z" fill="#6a7078"/>')
P_("Hammer", '<path d="M14 58 L38 26" stroke="#c8843a" stroke-width="6" stroke-linecap="round"/><path d="M24 18 L48 10 L54 22 L32 32Z" fill="#6a7078"/><path d="M48 10 L56 8 L58 18 L54 22Z" fill="#4a5058"/>')
P_("Massband", '<rect x="10" y="18" width="34" height="34" rx="8" fill="#f2c21a"/><circle cx="27" cy="35" r="8" fill="#2a2a2a"/><path d="M44 44 L60 44 L60 50 L44 50Z" fill="#f8e88a"/>' + ''.join(f'<path d="M{x} 44 L{x} 47" stroke="#2a2a2a" stroke-width="1"/>' for x in range(46, 60, 3)))
P_("Pinsel", '<path d="M10 58 L30 34" stroke="#c8843a" stroke-width="6" stroke-linecap="round"/><rect x="26" y="22" width="16" height="10" rx="1" fill="#c8ccd2" transform="rotate(-40 34 27)"/><path d="M36 16 L50 4 L60 14 L46 26Z" fill="#2a7ad8"/>')
P_("Farbe", can("#2a7ad8", band="#fff", lid="#9aa0a8") + '<path d="M16 20 Q24 30 28 22 Q32 32 38 22" fill="#2a7ad8"/><path d="M18 20 Q32 6 46 20" stroke="#6a7078" stroke-width="2" fill="none"/>')
P_("Silikon", '<rect x="10" y="24" width="40" height="16" rx="4" fill="#fff"/><path d="M50 28 L60 32 L50 36Z" fill="#e8eaee"/><rect x="14" y="27" width="20" height="10" rx="2" fill="#2a7ad8"/>')
P_("Leim", bottle("#fff", "#e8302a", "squeeze", label="#f2c21a"), "")
P_("WD-40", can("#2a5ad8", band="#f2c21a", tall=True) + '<path d="M28 10 L40 6" stroke="#e8302a" stroke-width="2"/>')
P_("Klebeband (Gewebe)", '<circle cx="32" cy="34" r="20" fill="#9aa0a8"/><circle cx="32" cy="34" r="11" fill="#c8a870"/><circle cx="32" cy="34" r="8" fill="#f5f7f9"/><path d="M50 40 L60 52 L54 56 L46 44Z" fill="#9aa0a8"/>' + hl(24, 24, 6, 2, .4))
P_("LED-Lampen", '<circle cx="32" cy="26" r="16" fill="#f8fafc"/><path d="M24 38 L40 38 L38 46 L26 46Z" fill="#e8eaee"/><rect x="25" y="46" width="14" height="10" rx="2" fill="#9aa0a8"/>' + txt(32, 30, "LED", "#2a7ad8", 8))
P_("Verlängerungskabel", '<path d="M8 50 Q20 20 40 40 Q52 52 56 24" stroke="#fff" stroke-width="4" fill="none"/><rect x="48" y="12" width="14" height="14" rx="3" fill="#fff" stroke="#c8ccd2"/><circle cx="53" cy="19" r="1.4" fill="#4a5058"/><circle cx="57" cy="19" r="1.4" fill="#4a5058"/><rect x="2" y="48" width="12" height="8" rx="2" fill="#fff" stroke="#c8ccd2"/>')
P_("Mehrfachstecker", '<rect x="6" y="24" width="52" height="16" rx="4" fill="#fff" stroke="#c8ccd2"/>' + ''.join(f'<circle cx="{x}" cy="32" r="5" fill="#e8eaee"/><circle cx="{x-1.6}" cy="32" r="1" fill="#4a5058"/><circle cx="{x+1.6}" cy="32" r="1" fill="#4a5058"/>' for x in (16, 30, 44)) + '<rect x="52" y="27" width="4" height="10" rx="1" fill="#e8302a"/>')
P_("Akkus", ''.join(f'<rect x="{x}" y="14" width="12" height="40" rx="2" fill="#3aa85a"/><rect x="{x+3}" y="10" width="6" height="5" rx="1" fill="#c8ccd2"/><path d="M{x+6} 24 l-3 8 h6 l-3 8" stroke="#fff" stroke-width="1.6" fill="none"/>' for x in (16, 36)))
P_("Taschenlampe", '<path d="M8 40 L36 28 L40 38 L12 50Z" fill="#2a2a2a"/><path d="M36 26 L48 20 L54 36 L42 42Z" fill="#4a5058"/><path d="M50 18 L62 10 L62 46 L54 38Z" fill="#ffe46a" opacity=".7"/>')
P_("Leiter", '<path d="M18 6 L12 60 M46 6 L52 60" stroke="#c8ccd2" stroke-width="4"/>' + ''.join(f'<path d="M{17-k*0.6} {14+k*10} L{47+k*0.6} {14+k*10}" stroke="#9aa0a8" stroke-width="3"/>' for k in range(5)))
P_("Schleifpapier", ''.join(f'<rect x="{12+k*4}" y="{16+k*6}" width="34" height="26" rx="2" fill="{["#e8b060","#c8843a","#a8682a"][k]}"/>' for k in range(3)) + dots(38, 40, 14, 30, "#7a4a1a", .8, 4))
P_("Eimer", '<path d="M12 22 L52 22 L46 58 L18 58Z" fill="#2a7ad8"/><path d="M44 22 L52 22 L46 58 L41 58Z" fill="#1a5ab8"/><ellipse cx="32" cy="22" rx="20" ry="5" fill="#5aa8f8"/><path d="M12 24 Q32 0 52 24" stroke="#9aa0a8" stroke-width="2.4" fill="none"/>')

json.dump(I, open('/home/claude/build/icons/icons2.json', 'w'), ensure_ascii=False)
print(len(I))
