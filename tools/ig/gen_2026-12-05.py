"""LinkedIn carousels (EN, 1080x1350) + Persian reel stories + mid-week quiz story, week of 2026-12-05.
Reuses the slide CSS/helpers from gen.py (prefix only, so gen.py's own week is not re-rendered)."""
import os, re
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(f"{HERE}/gen.py").read().split("D1, D2, D3, D4")[0]
exec(src)  # CSS, page(), slide(), foot(), STORY_CSS, OUT, SOUT, HTMLDIR

D1, D2, D3, DQ = "2026-12-05", "2026-12-07", "2026-12-09", "2026-12-08"
R = OUT + "/reels"

def bars_svg(vals, labels, cols, H=330):
    W = 896; n = len(vals); bw = 170; gap = (W - n * bw) / (n + 1)
    s = f'<svg width="{W}" height="{H+60}" viewBox="0 0 {W} {H+60}" style="margin-top:34px">'
    s += f'<line x1="0" y1="{H}" x2="{W}" y2="{H}" stroke="#b9c2bf" stroke-width="3"/>'
    for i, (v, l, c) in enumerate(zip(vals, labels, cols)):
        x = gap + i * (bw + gap); h = (H - 60) * v / 100
        s += f'<rect x="{x}" y="{H-h}" width="{bw}" height="{h}" rx="10" fill="{c}"/>'
        s += f'<text x="{x+bw/2}" y="{H-h-14}" text-anchor="middle" font-size="40" font-weight="700" fill="#14201d">{v}%</text>'
        s += f'<text x="{x+bw/2}" y="{H+44}" text-anchor="middle" font-size="28" fill="#4d5a56">{l}</text>'
    return s + '</svg>'

med = '''<svg width="896" height="400" viewBox="0 0 896 400" style="margin-top:30px">
<defs><marker id="ar" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#9a5212"/></marker>
<marker id="ag" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#17695a"/></marker></defs>
<circle cx="130" cy="310" r="80" fill="#17695a"/><text x="130" y="325" text-anchor="middle" font-size="56" font-weight="700" fill="#fff">X</text>
<circle cx="448" cy="90" r="80" fill="#f3c48f"/><text x="448" y="105" text-anchor="middle" font-size="56" font-weight="700" fill="#0f3d34">M</text>
<circle cx="766" cy="310" r="80" fill="#17695a"/><text x="766" y="325" text-anchor="middle" font-size="56" font-weight="700" fill="#fff">Y</text>
<line x1="195" y1="262" x2="370" y2="140" stroke="#9a5212" stroke-width="7" marker-end="url(#ar)"/><text x="255" y="180" font-size="44" font-weight="700" fill="#9a5212">a</text>
<line x1="526" y1="140" x2="700" y2="262" stroke="#9a5212" stroke-width="7" marker-end="url(#ar)"/><text x="630" y="180" font-size="44" font-weight="700" fill="#9a5212">b</text>
<line x1="215" y1="310" x2="672" y2="310" stroke="#17695a" stroke-width="6" stroke-dasharray="14 10" marker-end="url(#ag)"/><text x="448" y="370" text-anchor="middle" font-size="34" font-weight="700" fill="#17695a">c′ (direct effect)</text>
</svg>'''

ptab = '<table style="margin-top:30px;width:100%;border-collapse:collapse;font-size:32px">' \
       '<tr style="color:#9a5212;font-weight:700"><td>Emotion</td><td>p</td><td>Bonferroni (α/6 ≈ .008)</td></tr>' + ''.join(
    f'<tr style="border-top:1px solid rgba(20,32,29,.12)"><td style="padding:10px 0">{e}</td><td>{p}</td><td style="font-weight:700;color:{"#17695a" if float(p)<0.05/6 else "#9a5212" if float(p)<0.05 else "#6b7773"}">{"✓ significant" if float(p)<0.05/6 else "✗ not after correction" if float(p)<0.05 else "—"}</td></tr>'
    for e, p in [("Happiness", "0.03"), ("Sadness", "0.21"), ("Anger", "0.004"), ("Fear", "0.47"), ("Surprise", "0.08"), ("Disgust", "0.62")]) + '</table>'

posts = {}
n = 5
posts[f"{D1}_leakage"] = [
 slide("dark", '<div class="kick">Stats in 60 seconds</div><h1>Your model is only as honest as its <em>validation</em></h1><div class="sub">Data leakage, and the one rule that prevents it.</div>', 1, n, curve=True),
 slide("light", '<div class="kick">From our work</div><h2>Wearable HRV × movement, <em>validated with LOOCV</em></h2><div class="sub">In our wearable pipeline (public ECG + accelerometer dataset) we evaluated a logistic regression with leave-one-out cross-validation.</div><div class="box">LOOCV: hold out one case, train on the rest, predict the held-out case. Repeat for every case, then pool the predictions.</div>', 2, n),
 slide("light", '<div class="kick">The common mistake</div><h2>Data <em>leakage</em></h2><div class="sub">Scaling or selecting features on the <b>full</b> dataset before cross-validation lets the test data shape the training.</div>' + bars_svg([85, 68], ["With leakage", "Done correctly"], ["#9a5212", "#17695a"], H=300) + '<div class="ex" style="font-size:26px">Illustrative numbers.</div>', 3, n),
 slide("light", '<div class="kick">The fix</div><h2>Preprocess <em>inside</em> the loop</h2><ul><li>Fit scaling, imputation and feature selection on the training fold only</li><li>Apply them, unchanged, to the held-out case</li><li>Repeated measures? Hold out all of a person’s data together</li><li>Report exactly how validation was done</li></ul>', 4, n),
 slide("dark", '<div class="kick">Takeaway</div><h2>If the test data touched training, the accuracy is <em>optimistic</em>.</h2><div class="sub">Validation is part of the method, not an afterthought.</div><div class="ref" style="bottom:160px">Poldrack, Huckins &amp; Varoquaux. JAMA Psychiatry 2020;77:534–540 · Save 📌</div>', 5, n),
]
posts[f"{D2}_mediation"] = [
 slide("dark", '<div class="kick">Methods + service</div><h1>Mediation: <em>how</em> does X affect Y?</h1><div class="sub">Two paths, one product, and a bootstrap.</div>', 1, n, curve=True),
 slide("light", '<div class="kick">From our work · ARAS registry</div><h2 style="font-size:80px">Regression <em>and</em> mediation</h2><div class="sub" style="font-size:34px">Multicentre first-episode psychosis registry: 3 sites, ~700 patients; quality of life, theory of mind and religiosity.</div>' + med, 2, n),
 slide("light", '<div class="kick">The indirect effect</div><h2>a × b, tested with a <em>bootstrap</em></h2><ul><li>Indirect effect = a × b (illustrative: 0.4 × 0.5 = 0.20)</li><li>The product is usually not normal, so Sobel and causal-steps tests are underpowered</li><li>Resample thousands of times → 95% CI for a × b</li><li>CI excludes 0 → evidence of an indirect effect</li></ul>', 3, n),
 slide("light", '<div class="kick">Caveat</div><h2>Mediation is not proof of <em>causation</em></h2><div class="sub">If X, M and Y were measured at the same time, the data cannot establish the X → M → Y order.</div><div class="box">State the timing of each measurement and the theory behind the model. Reviewers will ask.</div><div class="ref" style="bottom:170px">Maxwell &amp; Cole. Psychol Methods 2007;12:23–44</div>', 4, n),
 slide("dark", '<div class="kick">Service · Statistical analysis</div><h2>Regression and mediation, done <em>defensibly</em></h2><div class="price" style="font-size:56px">Analysis from $250<br>Advanced modelling from $500</div><div class="sub" style="font-size:32px">Annotated code, a plain-language summary and one revision round. Free assessment.</div><div class="ref" style="bottom:160px">Preacher &amp; Hayes. Behav Res Methods 2008;40:879–891</div>', 5, n),
]
n = 4
posts[f"{D3}_multipletests"] = [
 slide("dark", '<div class="kick">Myth vs reality</div><h1>One significant result out of many tests = a <em>finding</em></h1><div class="tag" style="margin-top:44px">Myth</div>', 1, n, curve=True),
 slide("light", '<div class="kick">Reality</div><h2>Every extra test is another chance for a <em>false positive</em></h2>' + bars_svg([5, 26, 64], ["1 test", "6 tests", "20 tests"], ["#17695a", "#f3c48f", "#9a5212"], H=320) + '<div class="ex" style="font-size:28px">P(≥1 false positive) = 1 − 0.95<sup>k</sup>, independent tests, α = .05</div>', 2, n),
 slide("light", '<div class="kick">From our work</div><h2 style="font-size:76px">Many outcomes, <em>one</em> dataset</h2><div class="sub" style="font-size:32px;margin-top:24px">Our clinical-high-risk dataset looks at spontaneous head movement and facial emotion recognition (manuscript in preparation). Testing each emotion separately is tempting.</div>' + ptab + '<div class="ex" style="font-size:26px">Illustrative p-values.</div>', 3, n),
 slide("dark", '<div class="kick">What to do</div><h2>Plan for <em>multiplicity</em></h2><ul><li>Pre-specify one primary outcome</li><li>Correct: Bonferroni or Holm (family-wise), Benjamini–Hochberg (false discovery rate)</li><li>Label exploratory analyses as exploratory</li><li>Report the total number of tests</li></ul><div class="ref" style="bottom:160px">Bender &amp; Lange. J Clin Epidemiol 2001;54:343–349 · Save 📌</div>', 4, n),
]

FA_STORY = STORY_CSS + """
body{font-family:'Vazirmatn',sans-serif}
.lab,.cta{font-family:'Vazirmatn',sans-serif;direction:rtl}
"""
def fa_story(label, img):
    return page(f'<div class="st"><div class="lab">{label}</div><div class="frame"><img src="file://{img}" style="object-fit:cover"></div>'
                f'<div class="cta">▶ ویدیوی کامل در پیج ↑</div><div class="hand">@beyondp.studio</div></div>', extra=FA_STORY)

QUIZ = STORY_CSS + """
body{font-family:'Vazirmatn',sans-serif}
.q{position:absolute;top:420px;left:100px;right:100px;text-align:right;direction:rtl}
.q .k{font-weight:700;font-size:38px;color:#f3c48f;margin-bottom:40px}
.q h2{font-family:'Vazirmatn';font-weight:900;font-size:76px;line-height:1.5;color:#fff}
.q .opts{margin-top:60px;display:flex;flex-direction:column;gap:30px}
.q .opts div{text-align:center;border:3px solid rgba(255,255,255,.55);border-radius:60px;padding:24px 0;font-size:52px;font-weight:700}
.ans{position:absolute;top:1450px;left:100px;right:100px;text-align:right;direction:rtl;font-size:40px;line-height:1.7;color:#e6ebe8;border-top:2px solid rgba(243,196,143,.5);padding-top:34px}
.ans b{color:#f3c48f}
"""
quiz = page('''<div class="st"><div class="lab" style="font-family:Vazirmatn;direction:rtl">کوییز · آزمون‌های متعدد</div>
<div class="q"><div class="k">آمار در ۱۰ ثانیه</div><h2>۶ آزمون مستقل، هر کدام با <span style="color:#f3c48f;direction:ltr;unicode-bidi:isolate;display:inline-block">α = 0.05</span>؛ احتمال دست‌کم یک «مثبت کاذب»؟</h2>
<div class="opts"><div>۵٪</div><div>۱۵٪</div><div>۲۶٪</div></div></div>
<div class="ans"><b>جواب و توضیحش:</b> ریل فردا شب در پیج ↑<br>حدستان را در جواب همین استوری بفرستید.</div>
<div class="hand" style="top:1740px">@beyondp.studio</div></div>''', extra=QUIZ)

stories = {f"{D1}_leakage": "ریل جدید · نشت داده", f"{D2}_mediation": "ریل جدید · میانجی‌گری", f"{D3}_multipletests": "ریل جدید · آزمون‌های متعدد"}
reelname = {f"{D1}_leakage": "2026-12-05_leakage_reel_fa", f"{D2}_mediation": "2026-12-07_mediation_reel_fa", f"{D3}_multipletests": "2026-12-09_multipletests_reel_fa"}

if __name__ == "__main__":
    import sys
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        if only in ("all", "slides"):
            for key, sl in posts.items():
                for i, h in enumerate(sl, 1):
                    f = f"{HTMLDIR}/{key}_{i}.html"; open(f, "w").write(h)
                    pg.goto("file://" + f); pg.wait_for_timeout(200)
                    pg.screenshot(path=f"{OUT}/{key}_{i}.jpg", type="jpeg", quality=92)
        pg.set_viewport_size({"width": 1080, "height": 1920})
        if only in ("all", "stories"):
            for key, lab in stories.items():
                cov = f"{R}/{reelname[key]}_cover.jpg"
                crop = f"{HTMLDIR}/{key}_crop.jpg"
                Image.open(cov).crop((40, 200, 1040, 1450)).save(crop, quality=92)
                f = f"{HTMLDIR}/{key}_story_fa.html"; open(f, "w").write(fa_story(lab, crop))
                pg.goto("file://" + f); pg.wait_for_timeout(250)
                pg.screenshot(path=f"{SOUT}/{key}_story_fa.jpg", type="jpeg", quality=92)
        if only in ("all", "quiz", "slides"):
            f = f"{HTMLDIR}/{DQ}_quiz_fa.html"; open(f, "w").write(quiz)
            pg.goto("file://" + f); pg.wait_for_timeout(250)
            pg.screenshot(path=f"{SOUT}/{DQ}_multitestquiz_story_fa.jpg", type="jpeg", quality=92)
        b.close()
    print("done")
