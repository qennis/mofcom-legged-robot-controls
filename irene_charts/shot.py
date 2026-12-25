import sys
from playwright.sync_api import sync_playwright
# usage: python3 shot.py in.html out.png [width height]   (venn/matrix: 2400 1500, quads: 2160 2700)
w, h = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (2400, 1500)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h})
    pg.goto("file://" + sys.argv[1]); pg.wait_for_timeout(500)
    pg.screenshot(path=sys.argv[2]); b.close()
