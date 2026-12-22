"""Builds img/share-card.png (1200x630), the picture shown when the link is texted.

iMessage shows only this picture, the page title and the domain, so the card has
to say what the app is. Needs: pip install playwright pillow
    python3 scripts/build_share_card.py
"""
import asyncio, os, pathlib
from PIL import Image
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parent.parent
PAGE = f"""<meta charset=utf-8><style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=DM+Sans:wght@600&display=swap');
@font-face{{font-family:'MM';src:url('{(R/'scripts/fonts/martian-mono-800.woff2').as_uri()}');font-weight:800}}
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;background:#08080A;color:#F5F2EA;position:relative;overflow:hidden}}
.t{{position:absolute;left:0;right:0;bottom:0;height:24px;background:repeating-linear-gradient(135deg,#FF5A1F 0 24px,#08080A 24px 48px)}}
.c{{position:absolute;left:56px;top:50px}}
.w{{font:400 60px/1 'Archivo Black';letter-spacing:-.04em}} .w b{{color:#FF5A1F;font-weight:400}}
h1{{font:400 100px/.95 'Archivo Black';letter-spacing:-.04em;text-transform:uppercase;margin:42px 0 34px}}
.f{{display:inline-block;background:#FF5A1F;color:#08080A;font:800 30px/1 'MM',monospace;text-transform:uppercase;padding:16px 20px;border-radius:999px}}
.d{{font:600 38px/1.2 'DM Sans';margin-top:24px}}
.p{{position:absolute;left:744px;top:40px;width:330px;border:3px solid #2C2C34;border-radius:52px;padding:8px;background:#000}}
.p img{{display:block;width:100%;border-radius:42px}}
.a{{position:absolute;left:932px;top:262px;width:232px;border:3px solid #2C2C34;border-radius:62px;padding:11px;background:#000;box-shadow:0 0 0 9px #08080A}}
.a img{{display:block;width:100%;border-radius:48px}}
</style><div class=t></div><div class=c><div class=w>MURPH<b>+</b></div><h1>Time your<br>Murph.</h1><div class=f>Free</div>
<div class=d>For iPhone and Apple Watch</div></div>
<div class=p><img src="{(R/'img/02-live.webp').as_uri()}"></div><div class=a><img src="{(R/'img/watch-03-complete.webp').as_uri()}"></div>"""
async def main():
    async with async_playwright() as p:
        c = os.environ.get("CHROME"); b = await p.chromium.launch(**({"executable_path": c} if c else {}))
        g = await b.new_page(viewport={"width": 1200, "height": 630}); f = R / "_card.html"; f.write_text(PAGE)
        await g.goto(f.as_uri(), wait_until="networkidle"); await g.screenshot(path=str(R/"img/share-card.png")); f.unlink(); await b.close()
    i = Image.open(R/"img/share-card.png").convert("RGB"); i.save(R/"img/share-card.png"); print(i.size)
asyncio.run(main())
