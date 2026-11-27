"""BeyondP reel engine v2: cue-timed scenes, full on-screen subtitles, motion-graphic animations.

Author a reel as a list of scenes:
    {"cues": ["sentence 1", "sentence 2", ...],   # spoken/subtitle lines, in order
     "html": "<div class='a' data-c='0'>...</div>"} # elements appear at the start of cue c (+data-d seconds)
Element animation via data-anim: up (default), pop, fade, left, right, hole, draw, barx, bary, count (data-to), pulse.
Timing: cues are timed for comfortable reading (or pass times=[...] absolute cue start seconds from a voiceover).
render(name, scenes, outdir, htmldir, lang='fa'|'en', times=None, tail=2.0, audio=None) -> (mp4, total, cues)
audio: None = silent video; or a path to an audio file to mux in.
"""
import os, re, subprocess, html as htmlmod
from playwright.sync_api import sync_playwright

FPS = 30
W, H = 1080, 1920
FA_DIG = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0a2a24}
body{font-variant-ligatures:none;font-family:'Atkinson Hyperlegible','Liberation Sans',Arial,sans-serif;color:#fff}
svg *{transform-box:fill-box;transform-origin:center}
.ox-l{transform-origin:left center!important}.ox-r{transform-origin:right center!important}.oy-b{transform-origin:center bottom!important}
#bg{position:absolute;inset:0;background:linear-gradient(180deg,#17695a 0%,#0f3d34 55%,#0a2a24 100%)}
#glow{position:absolute;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,rgba(243,196,143,.16) 0%,rgba(243,196,143,0) 60%)}
#grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:60px 60px}
#bar{position:absolute;top:0;left:0;height:10px;background:#f3c48f}
.sc{position:absolute;left:80px;right:80px;top:200px;height:1100px;display:flex;flex-direction:column;justify-content:center;align-items:stretch}
.a{opacity:0}
.k{font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:32px;color:#f3c48f;margin-bottom:28px;line-height:1.4}
.h{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:104px;line-height:1.04}
.h2{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:80px;line-height:1.08}
.h em,.h2 em{color:#f3c48f;font-style:normal}
.p{font-size:42px;line-height:1.5;color:#e6ebe8;margin-top:28px}
.p b,.gold{color:#f3c48f}
.card{background:#f7f6f2;color:#14201d;border-radius:22px;padding:30px 36px;font-size:38px;line-height:1.45}
.card .lab{font-weight:700;letter-spacing:.12em;font-size:26px;color:#9a5212;text-transform:uppercase;margin-bottom:8px}
.card b{color:#17695a}
.chip{display:inline-block;align-self:flex-start;background:#f3c48f;color:#0f3d34;font-weight:700;font-size:34px;padding:14px 30px;border-radius:60px;margin-top:30px}
.tag{display:inline-block;border:3px solid #f3c48f;color:#f3c48f;font-weight:700;font-size:30px;padding:8px 22px;border-radius:40px}
.ref{font-size:26px;color:#a9b8b3;margin-top:28px}
.big{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:150px;line-height:1;color:#f3c48f}
.stamp{position:absolute;border:8px solid #e2735a;color:#e2735a;font-weight:900;font-size:90px;padding:6px 34px;border-radius:18px;transform:rotate(-12deg)}
.row{display:flex;gap:22px;align-items:center}
.box{background:rgba(255,255,255,.08);border:2px solid rgba(243,196,143,.55);border-radius:20px;padding:24px 28px;font-size:36px;line-height:1.4}
.arrow{color:#f3c48f;font-size:56px;font-weight:700}
.tick{display:inline-flex;width:52px;height:52px;border-radius:50%;background:#f3c48f;color:#0f3d34;align-items:center;justify-content:center;font-weight:900;font-size:34px;flex:0 0 auto}
.li{display:flex;gap:22px;align-items:center;font-size:40px;line-height:1.4;margin:16px 0}
svg text{font-family:inherit}
#sub{position:absolute;left:60px;right:60px;top:1318px;height:262px;display:flex;align-items:center;justify-content:center;text-align:center}
#sub div{background:rgba(5,25,21,.72);border-radius:22px;padding:18px 30px;font-size:42px;line-height:1.55;color:#fff;font-weight:700;max-width:100%}
#foot{position:absolute;left:80px;right:80px;top:1606px;display:flex;justify-content:space-between;align-items:center;direction:ltr}
#foot .b{font-family:'Crimson Pro','Crimson Text',Georgia,serif;font-weight:700;font-size:44px;color:#cfd8d4}
#foot .b span{color:#f3c48f}
#foot .u{font-size:30px;color:#cfd8d4;font-weight:700}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
"""

FA_CSS = """
body{font-family:'Vazirmatn',sans-serif}
.sc{direction:rtl}
.h,.h2,.big{font-family:'Vazirmatn',sans-serif;font-weight:900;line-height:1.4}
.h{font-size:92px}.h2{font-size:70px}.big{font-size:130px}
.k{letter-spacing:0;font-size:34px}
.p{font-size:42px;line-height:1.8}
.card{font-size:38px;line-height:1.75}.card .lab{letter-spacing:0}
.box{font-size:36px;line-height:1.7}
.li{font-size:40px;line-height:1.7}
#sub{direction:rtl}
#sub div{font-family:'Vazirmatn',sans-serif;font-size:44px;line-height:1.75;font-weight:700}
"""

JS = r"""
function cl(x){return Math.max(0,Math.min(1,x))}
function ease(x){x=cl(x);return 1-Math.pow(1-x,3)}
function back(x){x=cl(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}
const FA=window.LANG==='fa';
function dig(n){let s=String(n);return FA?s.replace(/[0-9]/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]):s}
window.setT=function(t){
  const T=window.TOTAL;
  document.getElementById('bar').style.width=(100*t/T)+'%';
  const g=document.getElementById('glow');
  g.style.left=(-300+260*Math.sin(t/5))+'px'; g.style.top=(-500+200*Math.cos(t/6))+'px';
  // subtitles
  const sub=document.getElementById('sub'); let cur=null;
  for(const c of window.SUBS){ if(t>=c[0]&&t<c[1]) {cur=c;break;} }
  if(cur){ if(sub.dataset.k!=cur[0]){sub.innerHTML='<div>'+cur[2]+'</div>';sub.dataset.k=cur[0];}
           sub.style.opacity=Math.min(1,(t-cur[0])/0.2); }
  else { sub.style.opacity=0; }
  document.querySelectorAll('.sc').forEach(s=>{
    const a=+s.dataset.s,b=+s.dataset.e;
    let o=0; if(t>=a&&t<b){o=Math.min(1,(t-a)/0.35,(b-t)/0.35)}
    if(+s.dataset.last&&t>=a) o=Math.min(1,(t-a)/0.35);
    s.style.opacity=o; s.style.visibility=o>0?'visible':'hidden';
    if(o<=0) return;
    s.querySelectorAll('[data-t]').forEach(el=>{
      const at=+el.dataset.t, an=el.dataset.anim||'up', du=+(el.dataset.dur||0.6);
      const r=(t-at)/du, p=ease(r);
      if(an==='up'){el.style.opacity=p;el.style.transform='translateY('+(40*(1-p))+'px)';}
      else if(an==='fade'){el.style.opacity=p;}
      else if(an==='left'){el.style.opacity=p;el.style.transform='translateX('+(-80*(1-p))+'px)';}
      else if(an==='right'){el.style.opacity=p;el.style.transform='translateX('+(80*(1-p))+'px)';}
      else if(an==='pop'){const q=r<=0?0:back(r);el.style.opacity=cl(r*2);el.style.transform='scale('+(0.4+0.6*q)+')';}
      else if(an==='pulse'){el.style.opacity=p;el.style.transform='scale('+(r>1?1+0.05*Math.sin((t-at)*5):0.6+0.4*p)+')';}
      else if(an==='hole'){el.style.opacity=1-0.94*p;el.style.transform='scale('+(1-0.25*p)+')';}
      else if(an==='barx'){el.style.opacity=r>0?1:0;el.style.transform='scaleX('+p+')';}
      else if(an==='bary'){el.style.opacity=r>0?1:0;el.style.transform='scaleY('+p+')';}
      else if(an==='draw'){const L=el.getTotalLength?el.getTotalLength():1000;el.style.opacity=r>0?1:0;el.style.strokeDasharray=L;el.style.strokeDashoffset=L*(1-p);}
      else if(an==='tilt'){el.style.opacity=1;el.style.transform='rotate('+((+el.dataset.deg||10)*p)+'deg)';}
      else if(an==='count'){el.style.opacity=r>0?1:0;const to=+el.dataset.to;el.textContent=dig(Math.round(to*p));}
    });
  });
}
"""


def _dur(text, lang):
    plain = re.sub(r"<[^>]+>", "", text)
    rate = 13.5 if lang == "fa" else 15.0
    return max(2.6, len(plain) / rate) + 0.35


def build(scenes, lang="en", times=None, tail=2.0):
    """Compute cue timings and scene windows; return (html, total, subs)."""
    subs, scene_win = [], []
    t = 0.6
    flat = [c for s in scenes for c in s["cues"]]
    if times:
        assert len(times) == len(flat) + 1, "times = cue starts + final end"
    k = 0
    out_scenes = []
    for s in scenes:
        s_start = (times[k] if times else t) - (0.3 if k else 0.6)
        starts = []
        for c in s["cues"]:
            st = times[k] if times else t
            en = times[k + 1] if times else t + _dur(c, lang)
            subs.append([round(st, 3), round(en - 0.05, 3), c])
            starts.append(st)
            t = en; k += 1
        s_end = (times[k] if times else t) - 0.05
        h = s["html"]
        def repl(m):
            ci = int(m.group(1)); d = float(m.group(3) or 0)
            return f'data-t="{round(starts[ci] + d, 3)}"'
        h = re.sub(r'data-c="(\d+)"(\s+data-d="([-\d.]+)")?', repl, h)
        out_scenes.append((max(0, s_start), s_end, h))
    total = round((times[-1] if times else t) + tail, 2)
    body = '<div id="bg"></div><div id="grid"></div><div id="glow"></div><div id="bar"></div>'
    for i, (a, b, h) in enumerate(out_scenes):
        last = 1 if i == len(out_scenes) - 1 else 0
        body += f'<div class="sc" data-s="{a}" data-e="{b}" data-last="{last}" style="opacity:0">{h}</div>'
    body += '<div id="sub"></div><div id="foot"><div class="b">Beyond<span>P</span></div><div class="u">@beyondp.studio</div></div>'
    import json
    page = (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{FA_CSS if lang=='fa' else ''}</style></head>"
            f"<body>{body}<script>window.TOTAL={total};window.LANG='{lang}';window.SUBS={json.dumps(subs, ensure_ascii=False)};{JS}</script></body></html>")
    return page, total, subs


def render(name, scenes, outdir, htmldir, lang="en", times=None, tail=2.0, audio=None, cover_t=None, frames_only=None):
    page, total, subs = build(scenes, lang, times, tail)
    hp = f"{htmldir}/{name}.html"; open(hp, "w").write(page)
    mp4 = f"{outdir}/{name}.mp4"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + hp); pg.wait_for_timeout(300)
        if frames_only:  # quick preview: list of times -> jpgs
            outs = []
            for tt in frames_only:
                pg.evaluate(f"setT({tt})"); f = f"{htmldir}/{name}_{tt:05.1f}.jpg"
                pg.screenshot(path=f, type="jpeg", quality=80); outs.append(f)
            b.close(); return outs, total, subs
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-vcodec", "mjpeg", "-i", "-"]
        if audio:
            cmd += ["-i", audio, "-c:a", "aac", "-b:a", "160k", "-shortest"]
        else:
            cmd += ["-an"]
        cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-crf", "20", "-r", str(FPS), "-movflags", "+faststart", mp4]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            pg.evaluate(f"setT({f / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=88))
        ff.stdin.close(); ff.wait()
        pg.evaluate(f"setT({cover_t if cover_t is not None else 3.0})")
        pg.evaluate("document.getElementById('sub').style.opacity=0")
        pg.screenshot(path=f"{outdir}/{name}_cover.jpg", type="jpeg", quality=92)
        b.close()
    return mp4, total, subs
