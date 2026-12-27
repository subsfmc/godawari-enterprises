"""Draws Godawari's own flat illustrations of cabins and containers as SVG files.
No photos: every picture here is drawn from shapes, so it can be used freely."""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "site/img"
os.makedirs(OUT, exist_ok=True)

C = dict(
    teal="#0B5563", tealD="#083F49", tealL="#2E7E8A",
    orange="#F26B1D", orangeD="#C2520F", orangeL="#F7935A",
    white="#F7F6F2", whiteD="#D9D6CC", whiteL="#FFFFFF",
    grey="#8A9296", greyD="#5E666A", greyL="#B9BFC1",
    blue="#2F5D8C", blueD="#21456A", blueL="#4E7DAE",
    ink="#15191B", glass="#BFDCE2", glassD="#8FBCC6",
    ground="#D7D3C8", shadow="#000000",
)
K = 0.55  # depth slope


def shade(c):
    return {"teal": ("teal", "tealD", "tealL"), "orange": ("orange", "orangeD", "orangeL"),
            "white": ("white", "whiteD", "whiteL"), "grey": ("grey", "greyD", "greyL"),
            "blue": ("blue", "blueD", "blueL")}[c]


def box(x, y, w, h, d, col, rib=True, ribgap=9):
    f, s, t = [C[k] for k in shade(col)]
    dy = d * K
    o = []
    o.append(f'<polygon points="{x+w},{y} {x+w+d},{y-dy} {x+w+d},{y+h-dy} {x+w},{y+h}" fill="{s}"/>')
    o.append(f'<polygon points="{x},{y} {x+d},{y-dy} {x+w+d},{y-dy} {x+w},{y}" fill="{t}"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>')
    if rib:
        i = x + ribgap
        while i < x + w - 2:
            o.append(f'<line x1="{i:.1f}" y1="{y+3}" x2="{i:.1f}" y2="{y+h-3}" stroke="#000" stroke-opacity=".09" stroke-width="2"/>')
            i += ribgap
        j = 6
        while j < d:
            o.append(f'<line x1="{x+w+j:.1f}" y1="{y-j*K+3:.1f}" x2="{x+w+j:.1f}" y2="{y+h-j*K-3:.1f}" stroke="#000" stroke-opacity=".08" stroke-width="2"/>')
            j += ribgap
    # top rail and bottom rail
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="4" fill="#000" fill-opacity=".12"/>')
    o.append(f'<rect x="{x}" y="{y+h-6}" width="{w}" height="6" fill="#000" fill-opacity=".18"/>')
    return "".join(o)


def window(x, y, w, h):
    return (f'<rect x="{x-3}" y="{y-3}" width="{w+6}" height="{h+6}" fill="{C["ink"]}" fill-opacity=".85"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C["glass"]}"/>'
            f'<polygon points="{x},{y+h*.65} {x+w*.45},{y} {x+w*.7},{y} {x},{y+h}" fill="#fff" fill-opacity=".45"/>'
            f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{C["ink"]}" stroke-opacity=".7" stroke-width="2"/>')


def door(x, y, w, h, col="#2A3134"):
    return (f'<rect x="{x-2}" y="{y-2}" width="{w+4}" height="{h+2}" fill="{C["ink"]}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
            f'<rect x="{x+w*.2}" y="{y+h*.12}" width="{w*.6}" height="{h*.28}" fill="{C["glass"]}" fill-opacity=".9"/>'
            f'<rect x="{x+w-9}" y="{y+h*.55}" width="5" height="12" rx="2" fill="#C9CDCF"/>')


def ac(x, y):
    o = [f'<rect x="{x}" y="{y}" width="34" height="24" rx="2" fill="#E9ECEC" stroke="{C["ink"]}" stroke-opacity=".3"/>']
    for i in range(4):
        o.append(f'<line x1="{x+5}" y1="{y+5+i*4.5}" x2="{x+29}" y2="{y+5+i*4.5}" stroke="#7C8588" stroke-width="1.5"/>')
    return "".join(o)


def shadow(x, y, w, d):
    return f'<ellipse cx="{x+w/2+d/2}" cy="{y+6}" rx="{w/2+d*.8}" ry="{10+d*.12}" fill="#000" fill-opacity=".14"/>'


def skids(x, y, w):
    return (f'<rect x="{x+6}" y="{y}" width="{w-12}" height="7" fill="{C["ink"]}" fill-opacity=".8"/>')


def office_cabin(x, y, w=300, h=120, d=70, col="white", acu=True):
    g = shadow(x, y + h + 7, w, d) + skids(x, y + h, w) + box(x, y, w, h, d, col)
    g += door(x + w * .14, y + h * .2, 40, h * .8 - 6)
    g += window(x + w * .42, y + h * .25, 70, 44) + window(x + w * .7, y + h * .25, 64, 44)
    if acu:
        g += ac(x + w * .7 + 14, y + h * .25 + 54)
    return g


def container(x, y, w=300, h=125, d=80, col="blue"):
    g = shadow(x, y + h + 3, w, d) + box(x, y, w, h, d, col, ribgap=7)
    # end doors on the side face
    dy = d * K
    f, s, t = [C[k] for k in shade(col)]
    for k in (0.12, 0.52):
        xa = x + w + d * k
        xb = x + w + d * (k + 0.36)
        g += f'<line x1="{xa+3:.1f}" y1="{y - (xa+3-(x+w))*K + 8:.1f}" x2="{xa+3:.1f}" y2="{y+h-(xa+3-(x+w))*K - 8:.1f}" stroke="#C9CDCF" stroke-width="2.5"/>'
        g += f'<line x1="{xb-3:.1f}" y1="{y - (xb-3-(x+w))*K + 8:.1f}" x2="{xb-3:.1f}" y2="{y+h-(xb-3-(x+w))*K - 8:.1f}" stroke="#C9CDCF" stroke-width="2.5"/>'
    g += window(x + w * .55, y + h * .3, 80, 46)
    return g


def security_cabin(x, y, w=110, h=150, d=70, col="orange"):
    g = shadow(x, y + h + 3, w, d) + box(x, y - 8, w + 8, 10, d, "grey", rib=False)
    g += box(x, y, w, h, d, col, rib=False)
    g += window(x + 12, y + 30, w - 24, 52)
    g += f'<rect x="{x+8}" y="{y+96}" width="{w-16}" height="6" fill="#000" fill-opacity=".18"/>'
    # side window
    g += f'<polygon points="{x+w+12},{y+30-12*K} {x+w+d-12},{y+30-(d-12)*K} {x+w+d-12},{y+82-(d-12)*K} {x+w+12},{y+82-12*K}" fill="{C["glassD"]}"/>'
    return g


def toilet(x, y, w=80, h=170, d=70, col="teal"):
    g = shadow(x, y + h + 3, w, d) + box(x, y, w, h, d, col, rib=False)
    g += box(x - 4, y - 10, w + 8, 10, d, "white", rib=False)
    g += door(x + 12, y + 28, w - 24, h - 34, col="#0F3F48")
    for i in range(3):
        g += f'<rect x="{x+w*.25}" y="{y+8+i*5}" width="{w*.5}" height="2.5" fill="#000" fill-opacity=".3"/>'
    return g


def bunk_house(x, y, w=420, h=120, d=70, col="teal"):
    g = shadow(x, y + h + 7, w, d) + skids(x, y + h, w) + box(x, y, w, h, d, col)
    g += door(x + 24, y + h * .2, 40, h * .8 - 6) + door(x + w - 70, y + h * .2, 40, h * .8 - 6)
    for i in range(3):
        g += window(x + 100 + i * 82, y + 30, 54, 40)
    return g


def double_storey(x, y, w=320, h=110, d=70):
    g = shadow(x, y + 2 * h + 10, w, d) + skids(x, y + 2 * h + 3, w)
    g += box(x, y + h + 3, w, h, d, "white")
    g += door(x + 30, y + h + 25, 38, h - 28) + window(x + 120, y + h + 30, 64, 40) + window(x + 215, y + h + 30, 64, 40)
    g += box(x, y, w, h, d, "white")
    g += door(x + w - 70, y + 22, 38, h - 28) + window(x + 30, y + 28, 64, 40) + window(x + 120, y + 28, 64, 40)
    # walkway and stairs
    g += f'<rect x="{x-6}" y="{y+h-2}" width="{w+12}" height="7" fill="{C["greyD"]}"/>'
    for i in range(0, w + 1, 16):
        g += f'<line x1="{x+i}" y1="{y+h-28}" x2="{x+i}" y2="{y+h-2}" stroke="{C["greyD"]}" stroke-width="2"/>'
    g += f'<line x1="{x-6}" y1="{y+h-28}" x2="{x+w+6}" y2="{y+h-28}" stroke="{C["greyD"]}" stroke-width="3"/>'
    sx = x - 10
    g += f'<polygon points="{sx},{y+h+3} {sx-90},{y+2*h+3} {sx-78},{y+2*h+3} {sx+10},{y+h+3}" fill="{C["greyD"]}"/>'
    for i in range(1, 8):
        px = sx - i * 11.2
        py = y + h + 3 + i * h / 8
        g += f'<rect x="{px-4}" y="{py-3}" width="18" height="4" fill="{C["grey"]}"/>'
    return g


def shop_cabin(x, y, w=240, h=130, d=70, col="orange"):
    g = shadow(x, y + h + 7, w, d) + skids(x, y + h, w) + box(x, y, w, h, d, col)
    # serving window with awning
    g += f'<rect x="{x+24}" y="{y+30}" width="{w-48}" height="58" fill="{C["ink"]}"/>'
    g += f'<rect x="{x+28}" y="{y+34}" width="{w-56}" height="50" fill="#F2E7C9"/>'
    g += f'<polygon points="{x+16},{y+30} {x+w-16},{y+30} {x+w-4},{y+8} {x+4},{y+8}" fill="{C["white"]}"/>'
    for i in range(6):
        g += f'<polygon points="{x+16+i*(w-32)/6},{y+30} {x+16+(i+.5)*(w-32)/6},{y+30} {x+12+(i+.5)*(w-24)/6},{y+8} {x+4+i*(w-8)/6},{y+8}" fill="{C["orangeD"]}" fill-opacity=".8"/>'
    g += f'<rect x="{x+20}" y="{y+88}" width="{w-40}" height="8" fill="{C["greyD"]}"/>'
    return g


def frp_cabin(x, y, w=120, h=140, d=60):
    g = shadow(x, y + h + 3, w, d) + box(x, y, w, h, d, "white", rib=False)
    g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{C["white"]}"/>'
    g += window(x + 16, y + 26, w - 32, 50)
    g += f'<rect x="{x}" y="{y+h-26}" width="{w}" height="10" fill="{C["teal"]}"/>'
    return g


def acp_cabin(x, y, w=300, h=125, d=70):
    g = shadow(x, y + h + 7, w, d) + skids(x, y + h, w) + box(x, y, w, h, d, "grey", rib=False)
    for i in range(1, 5):
        g += f'<line x1="{x+i*w/5}" y1="{y}" x2="{x+i*w/5}" y2="{y+h}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>'
    g += f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>'
    g += door(x + 26, y + 26, 42, h - 32, col="#1F2629")
    g += f'<rect x="{x+100}" y="{y+22}" width="{w-130}" height="64" fill="{C["ink"]}"/>'
    g += f'<rect x="{x+104}" y="{y+26}" width="{w-138}" height="56" fill="{C["glass"]}"/>'
    g += f'<polygon points="{x+104},{y+70} {x+160},{y+26} {x+190},{y+26} {x+104},{y+82}" fill="#fff" fill-opacity=".4"/>'
    return g


def svg(w, h, body, bg=None, title=""):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{b}{body}</svg>')


def ground(w, y, h):
    return f'<rect x="0" y="{y}" width="{w}" height="{h}" fill="{C["ground"]}"/>'


def card_scene(fn, title, bg="#E4E1D8"):
    W, H = 480, 320
    body = f'<rect width="{W}" height="{H}" fill="{bg}"/>' + ground(W, 250, 70)
    body += fn()
    return svg(W, H, body, title=title)


items = {
    "office-cabin": (lambda: office_cabin(60, 120, 300, 125, 70, "white"), "Portable site office cabin"),
    "container": (lambda: container(55, 120, 300, 128, 80, "blue"), "Modified cargo container office"),
    "security-cabin": (lambda: security_cabin(165, 96, 120, 152, 70, "orange"), "Security cabin"),
    "toilet": (lambda: toilet(130, 78, 80, 170, 60, "teal") + toilet(250, 78, 80, 170, 60, "white"), "Portable toilet units"),
    "bunk-house": (lambda: bunk_house(30, 125, 350, 120, 70, "teal"), "Bunk house for labour camps"),
    "double-storey": (lambda: double_storey(120, 30, 260, 104, 60), "Double storey portable cabin"),
    "shop-cabin": (lambda: shop_cabin(95, 118, 240, 130, 70, "orange"), "Shop and kitchen stall cabin"),
    "frp-cabin": (lambda: frp_cabin(170, 108, 120, 140, 60), "FRP security cabin"),
    "acp-cabin": (lambda: acp_cabin(60, 120, 300, 128, 70), "ACP premium cabin"),
    "gi-cabin": (lambda: office_cabin(60, 120, 300, 125, 70, "grey", acu=False), "GI modular cabin"),
}
for k, (fn, t) in items.items():
    open(f"{OUT}/{k}.svg", "w").write(card_scene(fn, t))

# Hero scene: a delivered site camp on a teal ground.
W, H = 960, 560
b = f'<rect width="{W}" height="{H}" fill="#0E6170"/>'
b += f'<circle cx="790" cy="140" r="84" fill="{C["orange"]}"/>'
b += f'<path d="M0 360 C 160 310 300 340 430 320 C 560 300 700 340 960 310 L960 560 L0 560 Z" fill="#0A4E5A"/>'
b += f'<rect x="0" y="410" width="{W}" height="150" fill="#D7D3C8"/>'
b += f'<rect x="0" y="410" width="{W}" height="8" fill="#C4BFB1"/>'
b += f'<rect x="126" y="100" width="12" height="310" fill="#083F49"/><rect x="70" y="100" width="300" height="10" fill="#083F49"/>'
b += f'<line x1="132" y1="52" x2="70" y2="102" stroke="#083F49" stroke-width="4"/><line x1="132" y1="52" x2="360" y2="102" stroke="#083F49" stroke-width="4"/>'
b += f'<line x1="320" y1="110" x2="320" y2="200" stroke="#083F49" stroke-width="2"/>'
b += toilet(28, 240, 66, 150, 40, "teal")
b += container(140, 270, 280, 124, 74, "blue")
b += office_cabin(510, 270, 290, 124, 70, "white")
b += security_cabin(380, 352, 96, 136, 52, "orange")
open(f"{OUT}/hero.svg", "w").write(svg(W, H, b, title="A site camp of Godawari cabins: container office, site office, security cabin and toilet"))

# Logo mark
mark = svg(64, 64, f'<rect width="64" height="64" rx="12" fill="{C["teal"]}"/>' + box(12, 26, 30, 22, 12, "orange", ribgap=6), title="Godawari Enterprises")
open(f"{OUT}/mark.svg", "w").write(mark)


# ---------------- steel buildings, sheds, modular blocks and fabrication (v3) ----------------
def peb(x, y, w=300, h=120, r=60, d=150, wall="white", roof="teal"):
    """Pre-engineered steel building: gable end facing us, depth running back to the right."""
    dy = d * K
    rf, rs, rt = [C[k] for k in shade(roof)]
    wf, ws, wt = [C[k] for k in shade(wall)]
    g = f'<ellipse cx="{x+w/2+d/2}" cy="{y+h+6}" rx="{w/2+d*.7}" ry="{14+d*.1}" fill="#000" fill-opacity=".14"/>'
    # far roof slope, near roof slope
    g += f'<polygon points="{x},{y} {x+w/2},{y-r} {x+w/2+d},{y-r-dy} {x+d},{y-dy}" fill="{rs}"/>'
    g += f'<polygon points="{x+w/2},{y-r} {x+w},{y} {x+w+d},{y-dy} {x+w/2+d},{y-r-dy}" fill="{rf}"/>'
    for i in range(1, 6):  # roof sheet ribs
        t = i / 6
        g += f'<line x1="{x+w/2+(w/2)*t:.1f}" y1="{y-r+r*t:.1f}" x2="{x+w/2+(w/2)*t+d:.1f}" y2="{y-r+r*t-dy:.1f}" stroke="#000" stroke-opacity=".1" stroke-width="2"/>'
    # skylight strip and ridge vents
    g += f'<polygon points="{x+w/2+w*.08},{y-r+r*.16} {x+w/2+w*.14},{y-r+r*.28} {x+w/2+w*.14+d*.8},{y-r+r*.28-dy*.8} {x+w/2+w*.08+d*.8},{y-r+r*.16-dy*.8}" fill="{C["glass"]}" fill-opacity=".85"/>'
    for i in range(1, 4):
        cx, cy = x + w / 2 + d * i / 4, y - r - dy * i / 4
        g += f'<rect x="{cx-7}" y="{cy-16}" width="14" height="14" rx="3" fill="{C["greyL"]}"/><rect x="{cx-9}" y="{cy-19}" width="18" height="5" rx="2" fill="{C["greyD"]}"/>'
    # side wall with ribs and windows
    g += f'<polygon points="{x+w},{y} {x+w+d},{y-dy} {x+w+d},{y+h-dy} {x+w},{y+h}" fill="{ws}"/>'
    j = 8
    while j < d:
        g += f'<line x1="{x+w+j:.1f}" y1="{y-j*K+3:.1f}" x2="{x+w+j:.1f}" y2="{y+h-j*K-3:.1f}" stroke="#000" stroke-opacity=".07" stroke-width="2"/>'
        j += 9
    for k in (0.15, 0.45, 0.75):
        xa = x + w + d * k
        g += f'<polygon points="{xa},{y+16-d*k*K} {xa+d*.16},{y+16-(d*k+d*.16)*K} {xa+d*.16},{y+38-(d*k+d*.16)*K} {xa},{y+38-d*k*K}" fill="{C["glassD"]}"/>'
    # gable end wall
    g += f'<polygon points="{x},{y} {x+w/2},{y-r} {x+w},{y} {x+w},{y+h} {x},{y+h}" fill="{wf}"/>'
    i = x + 9
    while i < x + w - 2:
        top = y - r * (1 - abs((i - x) - w / 2) / (w / 2))
        g += f'<line x1="{i:.1f}" y1="{top+4:.1f}" x2="{i:.1f}" y2="{y+h-3}" stroke="#000" stroke-opacity=".07" stroke-width="2"/>'
        i += 9
    g += f'<polyline points="{x},{y} {x+w/2},{y-r} {x+w},{y}" fill="none" stroke="{C["tealD"]}" stroke-width="7" stroke-linejoin="round"/>'
    for cxp in (x + 4, x + w - 4):
        g += f'<rect x="{cxp-5}" y="{y}" width="10" height="{h}" fill="{C["tealD"]}"/>'
    # rolling shutter and personnel door
    sw, sh = w * .42, h * .72
    sx = x + w * .29
    g += f'<rect x="{sx-4}" y="{y+h-sh-6}" width="{sw+8}" height="{sh+6}" fill="{C["ink"]}"/>'
    g += f'<rect x="{sx}" y="{y+h-sh}" width="{sw}" height="{sh}" fill="{C["greyL"]}"/>'
    for t in range(1, 12):
        g += f'<line x1="{sx}" y1="{y+h-sh+t*sh/12:.1f}" x2="{sx+sw}" y2="{y+h-sh+t*sh/12:.1f}" stroke="{C["greyD"]}" stroke-width="1.5"/>'
    g += door(x + w * .8 - 14, y + h * .45, 30, h * .55 - 4)
    g += f'<rect x="{x+w*.36}" y="{y-r*.42}" width="{w*.28}" height="12" fill="{C["glass"]}"/>'
    g += f'<rect x="{x-2}" y="{y+h-6}" width="{w+4}" height="6" fill="#000" fill-opacity=".18"/>'
    return g


def shed(x, y, w=320, h=110, r=42, d=150):
    """Open-sided industrial shed: steel columns, truss roof, goods inside."""
    dy = d * K
    g = f'<ellipse cx="{x+w/2+d/2}" cy="{y+h+6}" rx="{w/2+d*.75}" ry="{14+d*.1}" fill="#000" fill-opacity=".12"/>'
    # floor slab
    g += f'<polygon points="{x-6},{y+h} {x+w+6},{y+h} {x+w+d+6},{y+h-dy} {x+d-6},{y+h-dy}" fill="#C4BFB1"/>'
    # back columns
    for t in (0, 0.5, 1):
        bx, by = x + d + w * t, y - dy
        g += f'<rect x="{bx-4}" y="{by}" width="8" height="{h}" fill="{C["greyD"]}"/>'
    # goods: pallets and coils
    for i, (px, col) in enumerate(((x + 40, "orange"), (x + 120, "blue"), (x + 200, "white"))):
        g += box(px + 20, y + h - 46, 56, 40, 34, col, ribgap=8)
    g += f'<ellipse cx="{x+w-30}" cy="{y+h-20}" rx="22" ry="20" fill="{C["greyD"]}"/><ellipse cx="{x+w-30}" cy="{y+h-20}" rx="9" ry="8" fill="{C["ground"]}"/>'
    # roof slopes
    g += f'<polygon points="{x},{y} {x+w/2},{y-r} {x+w/2+d},{y-r-dy} {x+d},{y-dy}" fill="{C["orangeD"]}"/>'
    g += f'<polygon points="{x+w/2},{y-r} {x+w},{y} {x+w+d},{y-dy} {x+w/2+d},{y-r-dy}" fill="{C["orange"]}"/>'
    for i in range(1, 7):
        t = i / 7
        g += f'<line x1="{x+w/2+(w/2)*t:.1f}" y1="{y-r+r*t:.1f}" x2="{x+w/2+(w/2)*t+d:.1f}" y2="{y-r+r*t-dy:.1f}" stroke="#000" stroke-opacity=".12" stroke-width="2"/>'
    # front truss
    g += f'<polyline points="{x},{y} {x+w/2},{y-r} {x+w},{y}" fill="none" stroke="{C["tealD"]}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="{C["tealD"]}" stroke-width="5"/>'
    n = 8
    for i in range(n + 1):
        px = x + w * i / n
        top = y - r * (1 - abs(px - x - w / 2) / (w / 2))
        g += f'<line x1="{px:.1f}" y1="{y}" x2="{px:.1f}" y2="{top:.1f}" stroke="{C["tealD"]}" stroke-width="2.5"/>'
        if i < n:
            nx = x + w * (i + 1) / n
            ntop = y - r * (1 - abs(nx - x - w / 2) / (w / 2))
            g += f'<line x1="{px:.1f}" y1="{y}" x2="{nx:.1f}" y2="{ntop:.1f}" stroke="{C["tealD"]}" stroke-width="2"/>'
    # front columns
    for t in (0, 0.5, 1):
        g += f'<rect x="{x+w*t-6}" y="{y}" width="12" height="{h}" fill="{C["tealD"]}"/><rect x="{x+w*t-10}" y="{y+h-6}" width="20" height="6" fill="{C["ink"]}"/>'
    return g


def modular(x, y, cols=3, rows=2, mw=110, mh=86, d=70):
    """Modular block: factory-built modules stacked into a two-storey building."""
    g = shadow(x, y + rows * mh + 6, cols * mw, d)
    for rr in range(rows - 1, -1, -1):
        for cc in range(cols):
            col = "white" if (cc + rr) % 2 == 0 else "grey"
            bx, by = x + cc * mw, y + rr * mh
            if cc < cols - 1:
                g += f'<rect x="{bx}" y="{by}" width="{mw}" height="{mh}" fill="{C[col]}"/>'
            else:
                g += box(bx, by, mw, mh, d, col, ribgap=10)
            g += f'<rect x="{bx}" y="{by}" width="{mw}" height="{mh}" fill="none" stroke="{C["ink"]}" stroke-opacity=".35" stroke-width="2"/>'
            if not (rr == rows - 1 and cc == 1):
                g += window(bx + 22, by + 22, mw - 44, mh - 50)
    # top roof over all modules
    g += f'<polygon points="{x},{y} {x+d},{y-d*K} {x+cols*mw+d},{y-d*K} {x+cols*mw},{y}" fill="{C["whiteL"]}"/>'
    g += f'<rect x="{x-4}" y="{y-8}" width="{cols*mw+8}" height="10" fill="{C["teal"]}"/>'
    # entrance canopy and door on ground floor middle
    ex = x + mw + 20
    ey = y + (rows - 1) * mh
    g += door(ex + 14, ey + 18, 42, mh - 22, col="#0F3F48")
    g += f'<rect x="{ex}" y="{ey+8}" width="70" height="8" fill="{C["orange"]}"/>'
    g += f'<rect x="{x-6}" y="{y+rows*mh-4}" width="{cols*mw+12}" height="8" fill="{C["greyD"]}"/>'
    return g


def ibeam(x, y, L, horiz=True, col="#5E666A"):
    if horiz:
        return (f'<rect x="{x}" y="{y}" width="{L}" height="5" fill="{col}"/><rect x="{x}" y="{y+5}" width="{L}" height="8" fill="{C["greyL"]}"/>'
                f'<rect x="{x}" y="{y+13}" width="{L}" height="5" fill="{col}"/>')
    return f'<rect x="{x}" y="{y}" width="12" height="{L}" fill="{col}"/><rect x="{x+4}" y="{y}" width="4" height="{L}" fill="{C["greyL"]}"/>'


def fabrication(x, y):
    """Structural steel frame going up, crane lifting a beam, stock and welding sparks."""
    g = f'<ellipse cx="{x+170}" cy="{y+196}" rx="200" ry="20" fill="#000" fill-opacity=".1"/>'
    # back frame (offset), front frame
    for off, op in ((60, ".55"), (0, "1")):
        ox, oy = x + off, y - off * K
        for c in (0, 110, 220):
            g += f'<g opacity="{op}">' + ibeam(ox + c, oy + 40, 150, False, C["tealD"]) + '</g>'
        g += f'<g opacity="{op}">' + ibeam(ox, oy + 40, 232, True, C["tealD"]) + ibeam(ox, oy + 110, 232, True, C["tealD"]) + '</g>'
    # depth beams
    for c in (0, 110, 220):
        g += f'<line x1="{x+c+6}" y1="{y+49}" x2="{x+c+66}" y2="{y+49-60*K}" stroke="{C["tealD"]}" stroke-width="9"/>'
    # cross bracing
    g += f'<line x1="{x+12}" y1="{y+58}" x2="{x+110}" y2="{y+110}" stroke="{C["orange"]}" stroke-width="4"/><line x1="{x+110}" y1="{y+58}" x2="{x+12}" y2="{y+110}" stroke="{C["orange"]}" stroke-width="4"/>'
    # crane hook lifting a beam
    g += f'<line x1="{x+300}" y1="{y-90}" x2="{x+300}" y2="{y-12}" stroke="{C["ink"]}" stroke-width="3"/>'
    g += f'<path d="M{x+300} {y-12} q 10 0 10 10 q 0 10 -10 10" fill="none" stroke="{C["ink"]}" stroke-width="5"/>'
    g += f'<line x1="{x+300}" y1="{y+6}" x2="{x+250}" y2="{y+24}" stroke="{C["ink"]}" stroke-width="2"/><line x1="{x+300}" y1="{y+6}" x2="{x+350}" y2="{y+24}" stroke="{C["ink"]}" stroke-width="2"/>'
    g += ibeam(x + 230, y + 24, 140, True, C["orange"])
    # stacked stock
    for i in range(3):
        g += ibeam(x - 30 + i * 6, y + 170 - i * 18, 150, True, C["greyD"])
    # welding sparks
    sx, sy = x + 116, y + 112
    for a in range(0, 360, 30):
        import math
        g += f'<line x1="{sx}" y1="{sy}" x2="{sx+14*math.cos(math.radians(a)):.1f}" y2="{sy+14*math.sin(math.radians(a)):.1f}" stroke="{C["orangeL"]}" stroke-width="2.5" stroke-linecap="round"/>'
    g += f'<circle cx="{sx}" cy="{sy}" r="5" fill="#FFF3B0"/>'
    return g


v3 = {
    "peb": (lambda: peb(50, 150, 220, 92, 46, 140), "Pre-engineered steel building"),
    "shed": (lambda: shed(40, 160, 250, 88, 34, 140), "Prefabricated industrial shed"),
    "modular": (lambda: modular(70, 80, 3, 2, 96, 82, 60), "Modular prefabricated building"),
    "fabrication": (lambda: fabrication(80, 80), "Structural steel fabrication"),
    "labour-camp": (lambda: bunk_house(150, 90, 270, 92, 50, "white") + bunk_house(20, 150, 300, 100, 56, "teal") + toilet(360, 140, 56, 112, 40, "orange"), "Prefabricated labour accommodation"),
    "container-utility": (lambda: container(70, 158, 280, 92, 70, "blue") + container(110, 66, 230, 92, 60, "orange"), "Container office and utility units"),
    "security-utility": (lambda: security_cabin(80, 110, 110, 138, 56, "orange") + toilet(250, 82, 70, 166, 50, "teal") + toilet(340, 82, 70, 166, 50, "white"), "Security cabin and utility units"),
}
for k, (fn, t) in v3.items():
    open(f"{OUT}/{k}.svg", "w").write(card_scene(fn, t))

# Hero with a steel building behind the cabins
W, H = 960, 560
b = f'<rect width="{W}" height="{H}" fill="#0E6170"/>'
b += f'<circle cx="820" cy="120" r="70" fill="{C["orange"]}"/>'
b += f'<path d="M0 340 C 160 300 300 330 430 310 C 560 290 700 330 960 300 L960 560 L0 560 Z" fill="#0A4E5A"/>'
b += f'<rect x="0" y="420" width="{W}" height="140" fill="#D7D3C8"/><rect x="0" y="420" width="{W}" height="8" fill="#C4BFB1"/>'
b += peb(70, 250, 330, 150, 64, 230, "white", "teal")
b += f'<rect x="742" y="70" width="12" height="350" fill="#083F49"/><rect x="560" y="70" width="300" height="10" fill="#083F49"/>'
b += f'<line x1="748" y1="26" x2="560" y2="72" stroke="#083F49" stroke-width="4"/><line x1="748" y1="26" x2="860" y2="72" stroke="#083F49" stroke-width="4"/>'
b += f'<line x1="600" y1="80" x2="600" y2="190" stroke="#083F49" stroke-width="2"/>' + ibeam(540, 190, 120, True, C["orange"])
b += container(440, 300, 250, 112, 64, "blue")
b += office_cabin(600, 330, 250, 108, 60, "white")
b += security_cabin(380, 372, 80, 112, 44, "orange")
open(f"{OUT}/hero.svg", "w").write(svg(W, H, b, title="Godawari site: a steel building, container office, site office cabin and security cabin"))

# Concept logo mark (draft: the client's real logo replaces it)
mk = (f'<rect width="64" height="64" rx="14" fill="{C["teal"]}"/>'
      f'<path d="M12 50 V28 L32 14 L52 28 V50" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
      f'<rect x="22" y="34" width="20" height="16" rx="2" fill="{C["orange"]}"/><rect x="22" y="34" width="20" height="4" fill="{C["orangeD"]}"/>'
      f'<rect x="10" y="49" width="44" height="4" rx="2" fill="#fff"/>')
open(f"{OUT}/mark.svg", "w").write(svg(64, 64, mk, title="Godawari Enterprises concept logo"))

# Nagpur-centred delivery map (schematic, not to scale)
W, H = 560, 560
b = f'<rect width="{W}" height="{H}" fill="none"/>'
cities = [("Mumbai", 70, 330), ("Pune", 110, 390), ("Hyderabad", 250, 450), ("Raipur", 440, 285), ("Bhopal", 215, 120),
          ("Jabalpur", 335, 115), ("Indore", 110, 175), ("Chandrapur", 300, 375), ("Amravati", 150, 255), ("Bilaspur", 450, 200)]
cx, cy = 290, 270
for r in (90, 170, 250):
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#0B5563" stroke-opacity=".25" stroke-dasharray="4 6" stroke-width="2"/>'
for n, x, y in cities:
    b += f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="#0B5563" stroke-opacity=".5" stroke-width="2"/>'
    b += f'<circle cx="{x}" cy="{y}" r="6" fill="#0B5563"/>'
    b += f'<text x="{x+10}" y="{y+5}" font-family="Inter, sans-serif" font-size="15" font-weight="600" fill="#15191B">{n}</text>'
b += f'<circle cx="{cx}" cy="{cy}" r="16" fill="#F26B1D"/><circle cx="{cx}" cy="{cy}" r="6" fill="#fff"/>'
b += f'<rect x="{cx-58}" y="{cy+24}" width="116" height="46" rx="8" fill="#15191B"/>'
b += f'<text x="{cx}" y="{cy+44}" text-anchor="middle" font-family="Archivo, sans-serif" font-size="17" font-weight="800" fill="#fff">Nagpur</text>'
b += f'<text x="{cx}" y="{cy+62}" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" fill="#E4E1D8">Factory, Kamptee</text>'
open(f"{OUT}/map.svg", "w").write(svg(W, H, b, title="Schematic map: Nagpur at the centre with routes to nearby cities"))
print("ok", len(os.listdir(OUT)))
