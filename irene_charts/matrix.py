"""Model-by-model checkmark matrix: quadrupeds vs humanoids (ChinaTalk style)."""
COLS = ["Weight", "Temp.", "Radio", "Speed", "Range", "Jump", "Climb"]

QUAD = [  # weight, temp, radio, speed, range, jump, climb
    ("Unitree B2",                 "1101111"),
    ("Unitree A2",                 "1101101"),
    ("Unitree B2-W",               "1101101"),
    ("DEEP Robotics Lynx M20S",    "1101101"),
    ("DEEP Robotics Lynx M20 Pro", "1101101"),
    ("Unitree As2 X / EDU",        "1101101"),
    ("Unitree As2 PRO",            "1101101"),
    ("AgiBot D1 MaxPro",           "1101101"),
    ("DEEP Robotics X30",          "1101101"),
    ("AgiBot D1 Ultra",            "1101001"),
    ("Unitree Go2 X / EDU",        "1001001"),
    ("Unitree Go2 PRO",            "1001001"),
]
HUM = [
    ("AgiBot A2 Ultra",   "1101001"),
    ("AgiBot X2",         "1101000"),
    ("UBTech Walker S2",  "1100000"),
    ("Unitree H1",        "1001000"),
    ("Unitree H1-2",      "1001000"),
    ("AgiBot A2-Max",     "1001000"),
    ("EngineAI T800",     "1001000"),
    ("Fourier GR-3",      "1001000"),
    ("LimX Oli",          "1001000"),
    ("Unitree G1",        "1000000"),
    ("Unitree H2",        "1000000"),
    ("Unitree R1",        "1000000"),
]
for name, s in QUAD + HUM:
    assert len(s) == 7, name

RED, GOLD, INK, GRAPHITE, RULE = "#810404", "#FCB02A", "#1A1512", "#5C544C", "#D9CFC0"
W, H = 2136, 990
NAME_X, COLW = 0, 86
TOP_HEAD, ROW0, ROWH, R = 120, 168, 62, 19


def half(x0, COL0, title, title_col, rows, fill, check_col):
    p = [f'<text x="{x0}" y="62" font-size="42" font-weight="700" fill="{title_col}">{title}</text>']
    for i, c in enumerate(COLS):
        cx = x0 + COL0 + i * COLW + COLW / 2
        p.append(f'<text x="{cx}" y="{TOP_HEAD}" font-size="25" fill="{GRAPHITE}" text-anchor="middle">{c}</text>')
    for r, (name, s) in enumerate(rows):
        cy = ROW0 + r * ROWH + ROWH / 2
        if r:
            p.append(f'<line x1="{x0}" y1="{ROW0 + r*ROWH}" x2="{x0 + COL0 + 7*COLW}" y2="{ROW0 + r*ROWH}" stroke="{RULE}" stroke-width="1.5"/>')
        p.append(f'<text x="{x0 + NAME_X}" y="{cy + 10}" font-size="28" fill="{INK}">{name}</text>')
        for i, bit in enumerate(s):
            cx = x0 + COL0 + i * COLW + COLW / 2
            if bit == "1":
                p.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{fill}"/>'
                         f'<path d="M{cx-9} {cy+1} L{cx-3} {cy+8} L{cx+10} {cy-7}" fill="none" stroke="{check_col}" '
                         f'stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>')
            else:
                p.append(f'<circle cx="{cx}" cy="{cy}" r="{R-2}" fill="none" stroke="{RULE}" stroke-width="3"/>')
    return "".join(p)


left = half(40, 430, "Quadrupeds", RED, QUAD, RED, "#FFFFFF")
right = half(1130, 300, "Humanoids", "#8A4A08", HUM, GOLD, INK)
ly = ROW0 + 12 * ROWH + 52
legend = (f'<circle cx="{40+19}" cy="{ly-9}" r="{R}" fill="{GRAPHITE}"/>'
          f'<path d="M{40+10} {ly-8} L{40+16} {ly-1} L{40+29} {ly-16}" fill="none" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<text x="{40+52}" y="{ly}" font-size="28" fill="{GRAPHITE}">Listed on official spec sheet</text>'
          f'<circle cx="{40+520}" cy="{ly-9}" r="{R-2}" fill="none" stroke="{RULE}" stroke-width="3"/>'
          f'<text x="{40+553}" y="{ly}" font-size="28" fill="{GRAPHITE}">Not listed</text>'
          f'<text x="{40+770}" y="{ly}" font-size="28" fill="{GRAPHITE}">Radio = radio set or satellite link  ·  Range = distance, not battery hours</text>')
svg = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{left}{right}{legend}</svg>'

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:CTInter;src:url(Inter-Regular.ttf);font-weight:400}}
@font-face{{font-family:CTInter;src:url(Inter-Bold.ttf);font-weight:700}}
*{{margin:0;padding:0}}
body{{width:2400px;height:1500px;background:#F8F3EA;font-family:CTInter,sans-serif;color:{INK};position:relative;overflow:hidden}}
#logo{{position:absolute;right:84px;top:62px;height:130px}}
h1{{position:absolute;left:180px;top:80px;width:1820px;font-size:62px;font-weight:700;line-height:1.12;letter-spacing:-0.5px}}
.sub{{position:absolute;left:180px;top:262px;font-size:38px;color:{GRAPHITE}}}
.panel{{position:absolute;left:180px;top:350px;width:{W}px;height:{H}px;background:#FFFFFF}}
.src{{position:absolute;left:180px;top:1398px;font-size:30px;color:{GRAPHITE}}}
svg text{{font-family:CTInter,sans-serif}}
</style></head><body>
<img id="logo" src="ct_logo_crop.png">
<h1>Robotics companies publish most export-controlled specs for quadrupeds, but not for humanoids</h1>
<div class="sub">Export-control metrics listed on each model’s official spec sheet, 12 recent Chinese models of each</div>
<div class="panel">{svg}</div>
<div class="src">Source: Manufacturer spec sheets and manuals; MOFCOM and GAC Announcement No. 63 (2026)  ·  chinatalk.media</div>
</body></html>"""
open("matrix.html", "w").write(html)