import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import render

OUT = "/home/claude/beyondp/ig/reels"
HTMLD = os.path.dirname(os.path.abspath(__file__)) + "/html"
os.makedirs(OUT, exist_ok=True); os.makedirs(HTMLD, exist_ok=True)
only = sys.argv[1:]

# ---------- Reel 1: Missing data, framed by the ARAS registry
r1 = [
 (0, 5, '<div class="k a" data-t="0.1">From our work · ARAS registry</div>'
        '<div class="h a" data-t="0.3">3 sites.<br>~700 patients.</div>'
        '<div class="p a" data-t="1.4">In a multicentre registry like this, one question comes <b>before any model</b>:</div>'),
 (5, 9, '<div class="h a" data-t="0.1"><em>Why</em> is the data missing?</div>'
        '<div class="p a" data-t="1.0">The answer decides the method. There are 3 possibilities.</div>'),
 (9, 15, '<div class="k a" data-t="0.1">1 · MCAR</div><div class="h2 a" data-t="0.2">Missing completely at random</div>'
         '<div class="card a" data-t="1.2"><div class="lab">e.g.</div>A blood sample is lost in transit.<br><b>→ Complete-case analysis stays unbiased, but you lose power.</b></div>'),
 (15, 21, '<div class="k a" data-t="0.1">2 · MAR</div><div class="h2 a" data-t="0.2">Missing at random, given what you measured</div>'
          '<div class="card a" data-t="1.2"><div class="lab">e.g.</div>Younger patients miss follow-up, and age is recorded.<br><b>→ Multiple imputation using those variables.</b></div>'),
 (21, 27, '<div class="k a" data-t="0.1">3 · MNAR</div><div class="h2 a" data-t="0.2">Missing <em>not</em> at random</div>'
          '<div class="card a" data-t="1.2"><div class="lab">e.g.</div>The most severely ill skip the symptom questionnaire.<br><b>→ No method fully fixes it. Run sensitivity analyses.</b></div>'),
 (27, 32, '<div class="k a" data-t="0.1">The rule</div><div class="h2 a" data-t="0.2">Name your assumption <em>before</em> you impute.</div>'
          '<div class="chip a" data-t="1.4">Save for your analysis plan 📌</div>'
          '<div class="ref a" data-t="1.8">Sterne et al. BMJ 2009;338:b2393</div>'),
]

# ---------- Reel 2: Reviewer response, framed by her own manuscript in revision
r2 = [
 (0, 5, '<div class="k a" data-t="0.1">From our desk</div>'
        '<div class="h2 a" data-t="0.3">Our own ML manuscript is <em>in revision</em> too.</div>'
        '<div class="p a" data-t="1.5">Here is the response-letter structure we use.</div>'),
 (5, 10, '<div class="k a" data-t="0.1">Step 1</div><div class="h2 a" data-t="0.2">Thank, then <em>summarise</em></div>'
         '<div class="p a" data-t="1.1">Open with thanks and one short paragraph listing the main changes.</div>'),
 (10, 18, '<div class="k a" data-t="0.1">Step 2 · for every comment</div><div class="h2 a" data-t="0.2">Quote → Reply → <em>Change</em></div>'
          '<div class="card a" data-t="1.0" style="font-size:36px">'
          '<div class="lab">Illustrative</div>'
          '<div><b>Reviewer 2.3:</b> “Please report effect sizes.”</div>'
          '<div style="margin-top:16px"><b>Response:</b> We agree. We now report Cohen’s d with 95% CIs.</div>'
          '<div style="margin-top:16px"><b>Change:</b> Table 2; Results, page 9.</div></div>'),
 (18, 23, '<div class="k a" data-t="0.1">Step 3</div><div class="h2 a" data-t="0.2">Disagree with <em>evidence</em>, not emotion</div>'
          '<div class="p a" data-t="1.1">Cite a source or show an extra analysis. Keep the tone polite and specific.</div>'),
 (23, 29, '<div class="k a" data-t="0.1">BeyondP · Reviewer response</div><div class="h2 a" data-t="0.2">Got “major revisions”?</div>'
          '<div class="p a" data-t="1.0">Point-by-point letter, requested re-analyses, tracked changes.</div>'
          '<div class="chip a" data-t="1.6">from $200 · free assessment</div>'
          '<div class="ref a" data-t="2.0">melikamirzabeygi.github.io/beyondp</div>'),
]

ci = ('<svg width="900" height="330" viewBox="0 0 900 330" style="margin-top:30px">'
      '<line x1="20" y1="170" x2="880" y2="170" stroke="#7fa79b" stroke-width="3"/>'
      '<line x1="210" y1="70" x2="210" y2="260" stroke="#fff" stroke-width="3" stroke-dasharray="10 10"/>'
      '<text x="210" y="305" text-anchor="middle" font-size="32" fill="#fff">0 = no effect</text>'
      '<line x1="660" y1="70" x2="660" y2="260" stroke="#f3c48f" stroke-width="4" stroke-dasharray="10 10"/>'
      '<text x="660" y="305" text-anchor="middle" font-size="32" fill="#f3c48f" font-weight="700">MCID = 5</text>'
      '<line data-grow="0.6" x1="165" y1="170" x2="795" y2="170" stroke="#f3c48f" stroke-width="16" stroke-linecap="round" stroke-dasharray="0 1000"/>'
      '<circle cx="480" cy="170" r="24" fill="#fff"/>'
      '<text x="480" y="118" text-anchor="middle" font-size="34" fill="#fff" font-weight="700">3.0 (95% CI −0.5 to 6.5)</text>'
      '</svg>')

# ---------- Reel 3: p > .05, framed by the methodological review
r3 = [
 (0, 4, '<div class="k a" data-t="0.1">Myth</div><div class="h a" data-t="0.3"><em>p &gt; .05</em> means “no effect”.</div>'),
 (4, 10, '<div class="big a" data-t="0.1">Not quite.</div>'
         '<div class="p a" data-t="1.0">Statistical vs clinical significance is the question behind our methodological review of digital-intervention trials for adolescent depression <b>(under peer review)</b>.</div>'),
 (10, 18, '<div class="k a" data-t="0.1">Illustrative example</div><div class="h2 a" data-t="0.2">Mean difference 3.0,<br><em>p ≈ .09</em></div>'
          '<div class="a" data-t="0.4">' + ci + '</div>'
          '<div class="p a" data-t="3.0" style="font-size:40px">The interval includes <b>no effect</b> and a <b>clinically important</b> one.</div>'),
 (18, 23, '<div class="k a" data-t="0.1">Verdict</div><div class="h a" data-t="0.2"><em>Inconclusive</em>,<br>not “no effect”.</div>'
          '<div class="p a" data-t="1.2">Absence of evidence is not evidence of absence.</div>'),
 (23, 30, '<div class="k a" data-t="0.1">Write this instead</div>'
          '<div class="p a" data-t="0.3" style="margin-top:0;font-size:44px">“No clear evidence of a difference (MD 3.0, 95% CI −0.5 to 6.5); the interval includes both no effect and a clinically important benefit.”</div>'
          '<div class="p a" data-t="2.0" style="font-size:38px">To claim “no meaningful difference”, plan an <b>equivalence test</b>.</div>'
          '<div class="chip a" data-t="2.8">Save 📌</div>'
          '<div class="ref a" data-t="3.0">Altman &amp; Bland. BMJ 1995;311:485 · numbers illustrative</div>'),
]

jobs = [("2026-11-28_missingdata_reel", r1, 32, 4.5),
        ("2026-11-30_reviewerresponse_reel", r2, 29, 4.5),
        ("2026-12-02_nonsignificant_reel", r3, 30, 3.6)]
for name, sc, tot, cov in jobs:
    if only and not any(o in name for o in only): continue
    print(render(name, sc, tot, OUT, HTMLD, cov), flush=True)
