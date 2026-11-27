from PIL import Image
from playwright.sync_api import sync_playwright
import re
R="/home/claude/beyondp/ig/reels"; S="/home/claude/beyondp/ig/stories"
items=[("2026-11-28_missingdata","NEW REEL · Missing data"),("2026-11-30_reviewerresponse","NEW REEL · Reviewer response"),("2026-12-02_nonsignificant","NEW REEL · Myth vs reality")]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    for k,lab in items:
        im=Image.open(f"{R}/{k}_reel_cover.jpg").crop((0,330,1080,1680)); crop=f"/tmp/claude-0/-home-claude-beyondp/032ea075-94c6-57cf-a8a0-d5a855e298df/scratchpad/gen/{k}_crop.jpg"; im.save(crop,quality=92)
        h=open(f"html/{k}_story.html").read()
        h=re.sub(r'<div class="lab">.*?</div>',f'<div class="lab">{lab}</div>',h)
        h=re.sub(r'src="file://[^"]+"',f'src="file://{crop}"',h)
        h=h.replace("Full post on our profile ↑","▶ Watch the full reel on our profile ↑")
        open(f"html/{k}_story2.html","w").write(h); pg.goto(f"file://{__import__('os').getcwd()}/html/{k}_story2.html"); pg.wait_for_timeout(200)
        pg.screenshot(path=f"{S}/{k}_story.jpg",type="jpeg",quality=92)
    b.close()
