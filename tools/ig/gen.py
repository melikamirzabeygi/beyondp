import os, sys
from playwright.sync_api import sync_playwright

OUT = "/home/claude/beyondp/ig"
SOUT = OUT + "/stories"
HTMLDIR = os.path.dirname(os.path.abspath(__file__)) + "/html"
os.makedirs(HTMLDIR, exist_ok=True)

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Atkinson Hyperlegible','Liberation Sans',Arial,sans-serif;}
.s{position:relative;width:1080px;height:1350px;padding:0 92px;display:flex;flex-direction:column;justify-content:center}
.dark{background:radial-gradient(circle at 85% 0%,#1d7a66 0%,rgba(23,105,90,.55) 22%,rgba(15,61,52,0) 55%),linear-gradient(180deg,#0f3d34 0%,#0a2a24 70%);color:#fff}
.light{background:#f7f6f2;color:#14201d}
.green{background:linear-gradient(160deg,#17695a 0%,#0f3d34 100%);color:#fff}
.kick{font-weight:700;letter-spacing:.2em;text-transform:uppercase;font-size:30px;margin-bottom:34px}
.dark .kick,.green .kick{color:#f3c48f}
.light .kick{color:#9a5212}
h1{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;line-height:1.02;font-size:120px;letter-spacing:-.01em}
h2{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;line-height:1.05;font-size:92px;letter-spacing:-.01em}
em{font-style:italic}
.dark em,.green em{color:#f3c48f}
.light em{color:#17695a}
.sub{font-size:40px;line-height:1.6;margin-top:40px}
.dark .sub,.green .sub{color:#e6ebe8}
.light .sub{color:#4d5a56}
.foot{position:absolute;left:92px;right:92px;bottom:92px;display:flex;justify-content:space-between;align-items:center}
.brand{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:40px}
.dark .brand,.green .brand{color:#cfd8d4}.dark .brand b,.green .brand b{color:#f3c48f}
.light .brand{color:#4d5a56}.light .brand b{color:#17695a}
.cnt{font-weight:700;font-size:28px}
.dark .cnt,.green .cnt{color:#cfd8d4}.light .cnt{color:#4d5a56}
ul{list-style:none;margin-top:44px}
li{font-size:38px;line-height:1.45;padding:18px 0 18px 58px;position:relative;border-top:1px solid rgba(20,32,29,.12)}
.dark li,.green li{border-top:1px solid rgba(255,255,255,.14)}
li:before{content:'';position:absolute;left:0;top:34px;width:26px;height:26px;border-radius:50%;background:#17695a}
.dark li:before,.green li:before{background:#f3c48f}
.box{margin-top:44px;border-left:8px solid #9a5212;background:#efe9df;padding:30px 36px;font-size:34px;line-height:1.5;color:#3a2a1c}
.ex{font-size:34px;line-height:1.5;margin-top:28px;color:#4d5a56}
.ref{position:absolute;left:92px;right:92px;bottom:170px;font-size:24px;line-height:1.4}
.light .ref{color:#6b7773}.dark .ref{color:#a9b8b3}
.curve{position:absolute;right:70px;bottom:150px;opacity:.35}
.tag{display:inline-block;align-self:flex-start;font-size:26px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:8px 18px;border-radius:40px;margin-bottom:30px}
.light .tag{background:#9a5212;color:#f7f6f2}
.dark .tag{background:#f3c48f;color:#0f3d34}
.price{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-size:64px;font-weight:700;color:#f3c48f;margin-top:40px}
svg text{font-family:'Atkinson Hyperlegible','Liberation Sans',Arial,sans-serif}
"""

CURVE = '<svg class="curve" width="360" height="130" viewBox="0 0 360 130"><path d="M0 115 C 90 115, 120 0, 180 0 S 270 115, 360 115" fill="none" stroke="#f3c48f" stroke-width="5"/><line x1="180" y1="0" x2="180" y2="115" stroke="#f3c48f" stroke-width="3" stroke-dasharray="6 8"/></svg>'

def foot(i, n):
    arrow = " →" if i < n else ""
    return f'<div class="foot"><div class="brand">Beyond<b>P</b></div><div class="cnt">{i}/{n}{arrow}</div></div>'

def page(body, w=1080, h=1350, extra=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body>{body}</body></html>"

def slide(theme, inner, i, n, curve=False):
    return page(f'<div class="s {theme}">{inner}{CURVE if curve else ""}{foot(i,n)}</div>')

STORY_CSS = """
html,body{width:1080px;height:1920px}
.st{width:1080px;height:1920px;background:linear-gradient(180deg,#17695a 0%,#0f3d34 60%,#0a2a24 100%);position:relative;color:#fff;text-align:center}
.lab{position:absolute;top:250px;left:0;right:0;font-weight:700;font-size:46px;color:#f3c48f;letter-spacing:.02em}
.frame{position:absolute;top:380px;left:100px;width:880px;height:1100px;border:5px solid #f3c48f;border-radius:10px;overflow:hidden}
.frame img{width:100%;height:100%;display:block}
.cta{position:absolute;top:1560px;left:0;right:0;font-weight:700;font-size:44px}
.hand{position:absolute;top:1690px;left:0;right:0;font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:72px}
"""

def story(label, img_path):
    body = f'<div class="st"><div class="lab">{label}</div><div class="frame"><img src="file://{img_path}"></div><div class="cta">Full post on our profile ↑</div><div class="hand">@beyondp.studio</div></div>'
    return page(body, extra=STORY_CSS)

D1, D2, D3, D4 = "2026-11-28", "2026-11-30", "2026-12-02", "2026-12-03"

posts = {}

# ---------- Post 1: Missing data (educational carousel, 5 slides)
n = 5
posts[f"{D1}_missingdata"] = [
 slide("dark", '<div class="kick">Stats in 60 seconds</div><h1>Missing data:<br><em>3 types,</em><br>3 different fixes</h1><div class="sub">Read this before you hit “listwise delete”.</div>', 1, n, curve=True),
 slide("light", '<div class="kick">1 · MCAR</div><h2>Missing <em>completely</em> at random</h2><div class="sub">Missingness has nothing to do with any data, observed or not.</div><div class="ex">e.g. a blood sample is lost in transit.</div><div class="box">Complete-case analysis stays unbiased, but you lose power.</div>', 2, n),
 slide("light", '<div class="kick">2 · MAR</div><h2>Missing at random <em>(given what you measured)</em></h2><div class="sub">Missingness depends on variables you <b>did</b> record.</div><div class="ex">e.g. younger participants skip follow-up, and age is in your dataset.</div><div class="box">Multiple imputation using those variables is the usual fix; complete-case analysis can be biased.</div>', 3, n),
 slide("light", '<div class="kick">3 · MNAR</div><h2>Missing <em>not</em> at random</h2><div class="sub">Missingness depends on the missing value itself.</div><div class="ex">e.g. people with the most severe symptoms skip the symptom questionnaire.</div><div class="box">No method fully fixes this. Run sensitivity analyses and say so.</div>', 4, n),
 slide("dark", '<div class="kick">Before you submit</div><h2>Your missing-data <em>checklist</em></h2><ul><li>Report how much is missing, per variable and per arm</li><li>State which assumption you are making (MCAR / MAR / MNAR)</li><li>Use multiple imputation with auxiliary variables when MAR is plausible</li><li>Add a sensitivity analysis for departures from MAR</li></ul><div class="ref" style="bottom:160px">Sterne et al. BMJ 2009;338:b2393 · Save 📌</div>', 5, n),
]

# ---------- Post 2: Reviewer response service (3 slides)
n = 3
posts[f"{D2}_reviewerresponse"] = [
 slide("dark", '<div class="kick">Service · Reviewer response</div><h1>Got <em>“major revisions”</em>?</h1><div class="sub">We help you answer every comment clearly, and send back a stronger paper.</div><div class="price">from $200</div>', 1, n, curve=True),
 slide("light", '<div class="kick">What you get</div><h2>A response reviewers can <em>sign off</em></h2><ul><li>Point-by-point response letter</li><li>Re-analyses reviewers ask for (scoped in your quote)</li><li>Tracked-changes edits to the manuscript</li><li>Polite, evidence-based replies when you disagree</li></ul>', 2, n),
 slide("dark", '<div class="kick">How it works</div><h2>Four steps, <em>no surprises</em></h2><ul><li>Send the decision letter and your manuscript</li><li>Free assessment of what is needed</li><li>Written scope and fixed quote before any work</li><li>Delivery plus one revision round</li></ul><div class="sub" style="font-size:32px;margin-top:30px">melikamirzabeygi.github.io/beyondp</div>', 3, n),
]

# ---------- Post 3: Myth: p > .05 means no effect (4 slides)
n = 4
ci_svg = '''<svg width="896" height="300" viewBox="0 0 896 300" style="margin-top:40px">
<line x1="40" y1="150" x2="856" y2="150" stroke="#b9c2bf" stroke-width="3"/>
<!-- scale: x = 40 + (v+2)*85.7 for v in -2..7.5 -->
<line x1="211" y1="60" x2="211" y2="240" stroke="#14201d" stroke-width="3" stroke-dasharray="8 8"/>
<text x="211" y="285" text-anchor="middle" font-size="28" fill="#14201d">0 = no effect</text>
<line x1="640" y1="60" x2="640" y2="240" stroke="#9a5212" stroke-width="4" stroke-dasharray="8 8"/>
<text x="640" y="285" text-anchor="middle" font-size="28" fill="#9a5212" font-weight="700">MCID = 5</text>
<line x1="168" y1="150" x2="768" y2="150" stroke="#17695a" stroke-width="12" stroke-linecap="round"/>
<circle cx="468" cy="150" r="20" fill="#17695a"/>
<text x="468" y="110" text-anchor="middle" font-size="30" fill="#17695a" font-weight="700">3.0 (95% CI −0.5 to 6.5)</text>
</svg>'''
posts[f"{D3}_nonsignificant"] = [
 slide("dark", '<div class="kick">Myth vs reality</div><h1><em>p &gt; .05</em> means “no effect”</h1><div class="sub">One of the most common misreadings in clinical papers.</div><div class="tag" style="margin-top:44px">Myth</div>', 1, n, curve=True),
 slide("light", '<div class="kick">Reality</div><h2>Absence of evidence is not evidence of <em>absence</em></h2><div class="sub">A non-significant result means your data are compatible with no effect <b>and</b> with effects that might matter. The confidence interval tells you which.</div>', 2, n),
 slide("light", '<div class="kick">Illustrative example</div><h2 style="font-size:76px">Mean difference 3.0, <em>p ≈ .09</em></h2>' + ci_svg + '<div class="box" style="margin-top:30px">The interval includes 0 <b>and</b> the clinically important difference. Verdict: inconclusive, not “no effect”.</div><div class="ex" style="font-size:26px">Numbers are illustrative.</div>', 3, n),
 slide("dark", '<div class="kick">Write this instead</div><h2>Say what the <em>interval</em> says</h2><div class="sub" style="font-size:36px">“We found no clear evidence of a difference (MD 3.0, 95% CI −0.5 to 6.5); the interval includes both no effect and a clinically important benefit.”</div><div class="sub" style="font-size:32px">Want to claim “no meaningful difference”? Plan an equivalence or non-inferiority test.</div><div class="ref" style="bottom:160px">Altman &amp; Bland. BMJ 1995;311:485 · Save 📌</div>', 4, n),
]

QUIZ_CSS = STORY_CSS + """
.q{position:absolute;top:420px;left:100px;right:100px;text-align:left}
.q .k{font-weight:700;letter-spacing:.2em;font-size:34px;color:#f3c48f;text-transform:uppercase;margin-bottom:40px}
.q h2{font-size:96px;line-height:1.05;color:#fff}
.q .ci{margin-top:60px;background:rgba(255,255,255,.08);border:3px solid #f3c48f;border-radius:16px;padding:40px;font-size:46px;line-height:1.5}
.q .opts{margin-top:50px;display:flex;gap:30px}
.q .opts div{flex:1;text-align:center;border:3px solid rgba(255,255,255,.5);border-radius:60px;padding:26px 0;font-size:44px;font-weight:700}
.ans{position:absolute;top:1440px;left:100px;right:100px;text-align:left;font-size:34px;line-height:1.5;color:#e6ebe8;border-top:2px solid rgba(243,196,143,.5);padding-top:34px}
.ans b{color:#f3c48f}
"""
quiz = page('''<div class="st"><div class="lab">QUICK QUIZ · Confidence intervals</div>
<div class="q"><div class="k">Stats in 10 seconds</div><h2>Significant at <em style="color:#f3c48f">α = .05</em>?</h2>
<div class="ci">95% CI for a mean difference:<br><b style="font-size:60px">−0.4 to 2.1</b></div>
<div class="opts"><div>Yes</div><div>No</div></div></div>
<div class="ans"><b>Answer: No.</b> The 95% CI includes 0, so a two-sided test of “no difference” gives p &gt; .05. But check the upper limit too: is 2.1 clinically important?</div>
<div class="hand" style="top:1720px">@beyondp.studio</div></div>''', extra=QUIZ_CSS)

labels = {
 f"{D1}_missingdata": "NEW POST · Missing data",
 f"{D2}_reviewerresponse": "NEW POST · Reviewer response",
 f"{D3}_nonsignificant": "NEW POST · Myth vs reality",
}

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1080,"height":1350})
    for key, slides in posts.items():
        for i, html in enumerate(slides, 1):
            f = f"{HTMLDIR}/{key}_{i}.html"; open(f,"w").write(html)
            pg.goto("file://"+f); pg.wait_for_timeout(150)
            pg.screenshot(path=f"{OUT}/{key}_{i}.jpg", type="jpeg", quality=92)
    pg.set_viewport_size({"width":1080,"height":1920})
    for key, lab in labels.items():
        f = f"{HTMLDIR}/{key}_story.html"; open(f,"w").write(story(lab, f"{OUT}/{key}_1.jpg"))
        pg.goto("file://"+f); pg.wait_for_timeout(200)
        pg.screenshot(path=f"{SOUT}/{key}_story.jpg", type="jpeg", quality=92)
    f = f"{HTMLDIR}/{D4}_quiz_story.html"; open(f,"w").write(quiz)
    pg.goto("file://"+f); pg.wait_for_timeout(200)
    pg.screenshot(path=f"{SOUT}/{D4}_ciquiz_story.jpg", type="jpeg", quality=92)
    b.close()
print("done")
