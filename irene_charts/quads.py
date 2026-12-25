"""All current quadrupeds from notable Chinese makers vs 2B905.a thresholds (ChinaTalk, portrait).

Codes per metric (Weight, Temp, Radio, Speed, Range, Jump, Climb):
  X = published figure meets the line   o = published, below it   - = not published
Footed: >=80 kg (w/ battery) or >=65 kg (w/o) | >=55C or <=-30C | radio set/satellite |
        >=20 km/h | >=15 km | >=60 cm jump length | >=30 cm climb
Wheel-legged: same first three | >=25 km/h | >=25 km | >=100 cm | >=80 cm
Rules: weight excludes payload; open-ended (">=4 m/s") and upper-bound ("<=100 kg") figures count as
below; lab-tested and "extreme" maxima count; the top of a published range counts (A2/A2-W climb 0.5-1 m).
"""
YES = [  # (name, type, codes)
    ("Unitree B2",                       "Footed", "oX-XXXX"),  # 60kg; -20..55; >6 m/s; >20 km; >1.6 m; 40 cm
    ("AgiBot D1 Max",                    "Wheel",  "oX-XX-X"),  # 41kg; -20..55; 8 m/s; 29 km; 80 cm obstacle
    ("Unitree A2",                       "Footed", "oX-oX-X"),  # 42kg; -20..55; ~5 m/s; ~20 km; 30 cm stairs, 0.5-1 m
    ("Unitree A2-W",                     "Wheel",  "oX-oX-X"),  # 52kg; -20..55; ~6 m/s; 25/35 km; 0.5-1 m
    ("Unitree As2-W",                    "Wheel",  "oX-oX-X"),  # 25kg; -20..55; ~6 m/s; ~30 km; 80 cm obstacle
    ("Unitree B2-W",                     "Wheel",  "XX-oX-o"),  # 85kg; -20..55; 15 km/h; 25 km (40 kg); 40 cm
    ("DEEP Robotics Lynx M20S",          "Wheel",  "oX-Xo-X"),  # 36kg; -30..55; 9 m/s tested; 16-20 km; 100 cm
    ("AgiBot D1 MaxPro",                 "Footed", "oX-oX-X"),  # 68kg; -20..55; 3 m/s; 21 km; 30 cm
    ("Unitree B2-Ex",                    "Footed", "XX-o--o"),  # 130kg chassis; -20..55; 1 m/s; 20-25 cm
    ("Unitree As2 X / EDU",              "Footed", "oX-oX-o"),  # 20kg; -20..55; ~5 m/s; ~20 km; 25 cm
    ("DEEP Robotics Lynx M20 Pro",       "Wheel",  "oX-oo-X"),  # 35kg; -20..55; 5 m/s tested; ~15 km; 80 cm
    ("Unitree As2 PRO",                  "Footed", "oo-oX-o"),  # 20kg; -20..50; 3.7 m/s; ~20 km; 25 cm
    ("DEEP Robotics X50",                "Footed", "oX-o--o"),  # 57.5kg; -20..55; 4.5 m/s; hours only (2 km sprint at 50 kg is not range); 25 cm
    ("DEEP Robotics X30",                "Footed", "oX-oo-o"),  # 59kg; -20..55; >=4 m/s; >=10 km; >=20 cm
    ("DEEP Robotics Lynx S10 / S10 Pro", "Wheel",  "oX-oo-o"),  # 21kg; -20..55; 6.8 m/s tested; 14 km; 50 cm
    ("LimX Dynamics W1",                 "Wheel",  "o--X---"),  # 40kg; 5.98 m/s, optional 10 m/s
]
NO = [
    ("Unitree As2 AIR",                  "Footed", "oo-oo-o"),  # 20kg; -20..50; 3 m/s; ~10 km; 20 cm
    ("Unitree Go2 (all versions)",       "Footed", "o--o--o"),  # 15kg; <=~5 m/s; ~16 cm
    ("Unitree Go2-W",                    "Wheel",  "o--o--o"),  # 18kg; 2.5 m/s; <70 cm
    ("DEEP Robotics Lite3 (all versions)", "Footed", "oo-o--o"),  # 12-13.5kg; 0..40; 2.5 m/s; 15 cm
    ("AgiBot D1 Ultra",                  "Footed", "oo-oo-o"),  # 16kg; 0..40; 3.7 m/s; 6 km; 16 cm
    ("AgiBot D1 Pro / Edu",              "Footed", "oo-oo-o"),  # 15.5kg; 0..40; 3.5 m/s; 6 km; 16 cm
]
YEARS = {'Unitree B2': '2023', 'AgiBot D1 Max': '2026', 'Unitree A2': '2025', 'Unitree A2-W': '2025', 'Unitree As2-W': '2026', 'Unitree B2-W': '2023', 'DEEP Robotics Lynx M20S': '2026', 'AgiBot D1 MaxPro': '2026', 'Genisom M1 (all versions)': '2025', 'Unitree B2-Ex': 'n/a', 'Unitree As2 X / EDU': '2026', 'DEEP Robotics Lynx M20 Pro': '2025', 'Genisom L2': '2026', 'Micbot MOVENEW P1 / P2': 'n/a', 'Micbot MOVENEW P3S': '2026', 'Unitree As2 PRO': '2026', 'DEEP Robotics X50': '2026', 'DEEP Robotics X30': '2023', 'DEEP Robotics Lynx S10 / S10 Pro': '2026', 'Genisom L2-W / L2-W Ultra': '2026', 'Genisom SP1': '2026', 'Micbot MOVENEW T1': '2025', 'LimX Dynamics W1': '2023', 'Unitree As2 AIR': '2026', 'Unitree Go2 (all versions)': '2023', 'Unitree Go2-W': '2024', 'DEEP Robotics Lite3 (all versions)': '2023', 'AgiBot D1 Ultra': '2025', 'AgiBot D1 Pro / Edu': '2025', 'Genisom L1': '2025', 'Genisom L1-W': 'n/a'}
ORDER = {"DEEP Robotics Lite3 (all versions)":(2023,3),"Unitree Go2 (all versions)":(2023,7),"LimX Dynamics W1":(2023,9),
 "DEEP Robotics X30":(2023,10),"Unitree B2":(2023,11),"Unitree B2-W":(2023,12),"Unitree Go2-W":(2024,8),
 "DEEP Robotics Lynx M20 Pro":(2025,4),"Unitree A2":(2025,8),"Unitree A2-W":(2025,8),"AgiBot D1 Ultra":(2025,8),
 "AgiBot D1 Pro / Edu":(2025,8),"Unitree As2 AIR":(2026,2),"Unitree As2 PRO":(2026,2),"Unitree As2 X / EDU":(2026,2),
 "AgiBot D1 Max":(2026,3),"AgiBot D1 MaxPro":(2026,4),"DEEP Robotics Lynx M20S":(2026,4),
 "DEEP Robotics Lynx S10 / S10 Pro":(2026,5),"Unitree As2-W":(2026,7),"DEEP Robotics X50":(2026,11),"Unitree B2-Ex":(9999,0)}
YES.sort(key=lambda r: ORDER[r[0]]); NO.sort(key=lambda r: ORDER[r[0]])
for n, t, s in YES + NO:
    assert n in YEARS and n in ORDER, n
    assert len(s) == 7 and t in ("Footed", "Wheel"), n
for n, t, s in YES:
    assert "X" in s, n
for n, t, s in NO:
    assert "X" not in s, n

COLS = ["Weight", "Temp.", "Radio", "Speed", "Range", "Jump", "Climb"]
RED, INK, GRAPHITE, RULE, MUTED = "#810404", "#1A1512", "#5C544C", "#D9CFC0", "#B9AE9E"
CW, CH = 2160, 2700
PX, PY, PW = 184, 330, 2160 - 184 - 97      # panel: left 8.5%, right 4.5%
PH = 2700 - PY - 140
NAME_X, TYPE_X, YEAR_X, COL0, COLW = 44, 715, 990, 1080, 108
HEAD_Y, START, ROWH, SUBH, R = 64, 96, 80, 66, 21
FS_NAME, FS_SMALL = 36, 31


def marker(cx, cy, code, fill=RED):
    if code == "X":
        return (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{fill}"/>'
                f'<path d="M{cx-10} {cy+1} L{cx-3} {cy+9} L{cx+11} {cy-8}" fill="none" stroke="#FFFFFF" '
                f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    if code == "o":
        return f'<circle cx="{cx}" cy="{cy}" r="{R-2}" fill="none" stroke="{MUTED}" stroke-width="3.5"/>'
    return f'<line x1="{cx-9}" y1="{cy}" x2="{cx+9}" y2="{cy}" stroke="{RULE}" stroke-width="3.5" stroke-linecap="round"/>'


right = COL0 + 7 * COLW
p = []
p.append(f'<text x="{TYPE_X}" y="{HEAD_Y}" font-size="{FS_SMALL}" fill="{GRAPHITE}">Type</text>'
         f'<text x="{YEAR_X}" y="{HEAD_Y}" font-size="{FS_SMALL}" fill="{GRAPHITE}" text-anchor="middle">Launched</text>')
for i, c in enumerate(COLS):
    cx = COL0 + i * COLW + COLW / 2
    p.append(f'<text x="{cx}" y="{HEAD_Y}" font-size="{FS_SMALL}" fill="{GRAPHITE}" text-anchor="middle">{c}</text>')
y = START
for label, rows in ((f"Meet at least one line ({len(YES)})", YES), (f"Meet none ({len(NO)})", NO)):
    p.append(f'<text x="{NAME_X}" y="{y + 40}" font-size="{FS_SMALL}" font-weight="700" fill="{GRAPHITE}">{label}</text>')
    p.append(f'<line x1="{NAME_X}" y1="{y + SUBH - 6}" x2="{right}" y2="{y + SUBH - 6}" stroke="{INK}" stroke-width="2"/>')
    y += SUBH
    for r, (name, typ, s) in enumerate(rows):
        cy = y + ROWH / 2
        if r:
            p.append(f'<line x1="{NAME_X}" y1="{y}" x2="{right}" y2="{y}" stroke="{RULE}" stroke-width="1.5"/>')
        p.append(f'<text x="{NAME_X}" y="{cy + 12}" font-size="{FS_NAME}" fill="{INK}">{name}</text>')
        p.append(f'<text x="{TYPE_X}" y="{cy + 11}" font-size="{FS_SMALL}" fill="{GRAPHITE}">{"Wheel-legged" if typ == "Wheel" else "Footed"}</text>')
        yr = YEARS[name]
        p.append(f'<text x="{YEAR_X}" y="{cy + 11}" font-size="{FS_SMALL}" fill="{GRAPHITE if yr != "n/a" else MUTED}" text-anchor="middle">{yr}</text>')
        for i, code in enumerate(s):
            p.append(marker(COL0 + i * COLW + COLW / 2, cy, code))
        y += ROWH
    y += 16
ly = y + 40
p.append(marker(NAME_X + 20, ly - 11, "X", GRAPHITE)
         + f'<text x="{NAME_X+54}" y="{ly}" font-size="{FS_SMALL}" fill="{GRAPHITE}">Published figure meets the line</text>'
         + marker(NAME_X + 560, ly - 11, "o")
         + f'<text x="{NAME_X+594}" y="{ly}" font-size="{FS_SMALL}" fill="{GRAPHITE}">Published, below the line</text>'
         + marker(NAME_X + 1010, ly - 11, "-")
         + f'<text x="{NAME_X+1038}" y="{ly}" font-size="{FS_SMALL}" fill="{GRAPHITE}">Not published</text>')
ly2 = ly + 52
p.append(f'<text x="{NAME_X}" y="{ly2}" font-size="{FS_SMALL}" fill="{GRAPHITE}">Wheel-legged robots are judged on their own, higher speed, range, jump and climb lines. Weight excludes payload.</text>')
ly3 = ly2 + 44
p.append(f'<text x="{NAME_X}" y="{ly3}" font-size="{FS_SMALL}" fill="{GRAPHITE}">Launched = year of official release; n/a = no launch date found.</text>')
panel_h = ly3 + 50
assert panel_h <= PH, (panel_h, PH)
svg = f'<svg width="{PW}" height="{panel_h}" viewBox="0 0 {PW} {panel_h}">{"".join(p)}</svg>'

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:CTInter;src:url(Inter-Regular.ttf);font-weight:400}}
@font-face{{font-family:CTInter;src:url(Inter-Bold.ttf);font-weight:700}}
*{{margin:0;padding:0}}
body{{width:{CW}px;height:{CH}px;background:#F8F3EA;font-family:CTInter,sans-serif;color:{INK};position:relative;overflow:hidden}}
#logo{{position:absolute;right:97px;top:80px;height:185px}}
h1{{position:absolute;left:{PX}px;top:96px;width:1560px;font-size:74px;font-weight:700;line-height:1.12;letter-spacing:-0.5px}}
.sub{{position:absolute;left:{PX}px;top:290px;width:1880px;font-size:44px;line-height:1.3;color:{GRAPHITE}}}
.panel{{position:absolute;left:{PX}px;top:{PY}px;width:{PW}px;height:{panel_h}px;background:#FFFFFF}}
.src{{position:absolute;left:{PX}px;top:{PY + panel_h + 40}px;width:1880px;font-size:34px;line-height:1.35;color:{GRAPHITE}}}
svg text{{font-family:CTInter,sans-serif}}
</style></head><body>
<img id="logo" src="ct_logo_crop.png">
<h1>Most new quadrupeds meet MOFCOM export&#8209;control thresholds</h1>
<div class="panel">{svg}</div>
<div class="src">Source: Manufacturer spec sheets and manuals; MOFCOM and GAC Announcement No. 63 (2026)  ·  chinatalk.media</div>
</body></html>"""
open("quads.html", "w").write(html)
print(len(YES), len(NO), panel_h, PY + panel_h + 40)