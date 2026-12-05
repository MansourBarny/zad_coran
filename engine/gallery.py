"""Quick visual test of the illustration kit: renders a few composed scenes to PNG."""
import json, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
scenes = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    try:
        b = p.chromium.launch(channel="chrome")
    except Exception:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    pg = b.new_page(viewport={"width": 1080, "height": 1200})
    pg.goto((ROOT / "kit.html").as_uri()); pg.wait_for_timeout(300)
    pg.evaluate("document.fonts.ready")
    for name, items in scenes.items():
        pg.evaluate("([it]) => setItems(it)", [items])
        pg.wait_for_timeout(50)
        pg.screenshot(path=str(out / f"{name}.png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1200}, omit_background=True)
        print("ok", name)
    b.close()
