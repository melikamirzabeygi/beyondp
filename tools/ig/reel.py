"""Brand motion-graphic Reel renderer: HTML scenes -> frames (Playwright) -> mp4 (ffmpeg)."""
import os, sys, subprocess, json
from playwright.sync_api import sync_playwright

FPS = 30
W, H = 1080, 1920

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0a2a24}
body{font-variant-ligatures:none;font-family:'Atkinson Hyperlegible','Liberation Sans',Arial,sans-serif;color:#fff}
#bg{position:absolute;inset:0;background:linear-gradient(180deg,#17695a 0%,#0f3d34 55%,#0a2a24 100%)}
#glow{position:absolute;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,rgba(243,196,143,.16) 0%,rgba(243,196,143,0) 60%)}
#bar{position:absolute;top:0;left:0;height:10px;background:#f3c48f}
.sc{position:absolute;left:90px;right:90px;top:300px;height:1250px;display:flex;flex-direction:column;justify-content:center}
.a{opacity:0}
.k{font-weight:700;letter-spacing:.18em;text-transform:uppercase;font-size:32px;color:#f3c48f;margin-bottom:36px;line-height:1.4}
.h{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:112px;line-height:1.02}
.h2{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:88px;line-height:1.05}
.h em,.h2 em{color:#f3c48f}
.p{font-size:46px;line-height:1.5;color:#e6ebe8;margin-top:36px}
.p b{color:#f3c48f}
.card{margin-top:40px;background:#f7f6f2;color:#14201d;border-radius:22px;padding:40px 44px;font-size:42px;line-height:1.45}
.card .lab{font-weight:700;letter-spacing:.14em;font-size:28px;color:#9a5212;text-transform:uppercase;margin-bottom:12px}
.card b{color:#17695a}
.chip{display:inline-block;align-self:flex-start;background:#f3c48f;color:#0f3d34;font-weight:700;font-size:34px;padding:14px 30px;border-radius:60px;margin-top:40px}
.ref{font-size:28px;color:#a9b8b3;margin-top:44px}
.big{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:170px;line-height:1;color:#f3c48f}
#foot{position:absolute;left:90px;right:90px;top:1600px;display:flex;justify-content:space-between;align-items:center}
#foot .b{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:46px;color:#cfd8d4}
#foot .b span{color:#f3c48f}
#foot .u{font-size:32px;color:#cfd8d4;font-weight:700}
.row{display:flex;gap:24px;align-items:flex-start;margin-top:26px;font-size:40px;line-height:1.4}
.row .n{flex:0 0 auto;font-weight:700;color:#0f3d34;background:#f3c48f;border-radius:12px;padding:4px 16px;font-size:30px;margin-top:6px}
"""

JS = """
function ease(x){x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}
window.setT=function(t){
  const T=window.TOTAL;
  document.getElementById('bar').style.width=(100*t/T)+'%';
  const g=document.getElementById('glow');
  g.style.left=(-300+260*Math.sin(t/5))+'px'; g.style.top=(-500+200*Math.cos(t/6))+'px';
  document.querySelectorAll('.sc').forEach(s=>{
    const a=+s.dataset.s,b=+s.dataset.e;
    let o=0; if(t>=a&&t<b){o=Math.min(1,(t-a)/0.35,(b-t)/0.35)}
    if(+s.dataset.last&&t>=a) o=Math.min(1,(t-a)/0.35);
    s.style.opacity=o; s.style.visibility=o>0?'visible':'hidden';
    s.querySelectorAll('.a').forEach(el=>{
      const at=a+(+el.dataset.t||0); const p=ease((t-at)/0.6);
      el.style.opacity=p; el.style.transform='translateY('+(40*(1-p))+'px)';
    });
    s.querySelectorAll('[data-grow]').forEach(el=>{
      const at=a+(+el.dataset.grow); const p=ease((t-at)/1.2);
      el.setAttribute('stroke-dasharray', (p*1000)+' 1000');
    });
  });
}
"""

FA_CSS = """
body{font-family:'Vazirmatn',sans-serif}
.sc{direction:rtl}
.h,.h2,.big,#foot .b{font-family:'Vazirmatn',sans-serif;font-weight:900;line-height:1.35}
.h{font-size:100px}.h2{font-size:78px}.big{font-size:140px}
.k{letter-spacing:0;font-size:36px}
.p{font-size:46px;line-height:1.8}
.card{font-size:42px;line-height:1.8}.card .lab{letter-spacing:0}
.row{font-size:40px}
#foot{direction:ltr}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
"""

def build(scenes, total, lang="en"):
    body = '<div id="bg"></div><div id="glow"></div><div id="bar"></div>'
    for i, (s, e, html) in enumerate(scenes):
        last = 1 if i == len(scenes) - 1 else 0
        body += f'<div class="sc" data-s="{s}" data-e="{e}" data-last="{last}" style="opacity:0">{html}</div>'
    body += '<div id="foot"><div class="b">Beyond<span>P</span></div><div class="u">@beyondp.studio</div></div>'
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{FA_CSS if lang=="fa" else ""}</style></head><body>{body}<script>window.TOTAL={total};{JS}</script></body></html>"

def render(name, scenes, total, outdir, htmldir, cover_t, lang="en", audio=True):
    html = build(scenes, total, lang)
    hp = f"{htmldir}/{name}.html"; open(hp, "w").write(html)
    mp4 = f"{outdir}/{name}.mp4"
    nframes = int(total * FPS)
    if not audio:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-vcodec", "mjpeg", "-i", "-",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-crf", "20", "-r", str(FPS), "-an", "-movflags", "+faststart", mp4]
    ff = subprocess.Popen(cmd if not audio else [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "image2pipe", "-framerate", str(FPS), "-vcodec", "mjpeg", "-i", "-",
        "-f", "lavfi", "-i",
        f"aevalsrc='0.05*(sin(2*PI*220*t)+0.7*sin(2*PI*277.18*t)+0.6*sin(2*PI*329.63*t))*(0.6+0.4*sin(2*PI*0.25*t))*min(1,t/2)*min(1,({total}-t)/2)':s=44100:d={total}",
        "-af", "lowpass=f=900",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-crf", "20", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + hp)
        for f in range(nframes):
            pg.evaluate(f"setT({f / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        pg.evaluate(f"setT({cover_t})")
        pg.screenshot(path=f"{outdir}/{name}_cover.jpg", type="jpeg", quality=92)
        b.close()
    ff.stdin.close(); ff.wait()
    return mp4
