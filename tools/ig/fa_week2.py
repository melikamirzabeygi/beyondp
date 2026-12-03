"""Persian reels, week of 2026-12-05 (silent masters with full subtitles; music mixed separately).
r1 = LOOCV & data leakage (wearable HRV pipeline) · r2 = mediation (ARAS registry, service) · r3 = multiple comparisons myth (CHR dataset)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel2 import render, FA_DIG

OUT = "/home/claude/beyondp/ig/reels"
HTMLD = os.environ.get("HTMLD", "/tmp/beyondp_html")
os.makedirs(OUT, exist_ok=True); os.makedirs(HTMLD, exist_ok=True)
fa = lambda x: str(x).translate(FA_DIG)
G, GOLD, CREAM, RUST, RED, MINT = "#2f8f78", "#f3c48f", "#f7f6f2", "#9a5212", "#e2735a", "#9fd3b8"
T = lambda x, y, s, size=30, fill="#fff", w=700, anchor="middle", extra="": (
    f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" font-weight="{w}" font-family="Vazirmatn" {extra}>{s}</text>')

# ================================================================ Reel 1: LOOCV + data leakage (HRV wearable pipeline)
ecg = "M0 70 " + " ".join(f"L{40+i*110} 70 L{55+i*110} 60 L{65+i*110} 70 L{75+i*110} 10 L{85+i*110} 120 L{95+i*110} 70 L{150+i*110} 70" for i in range(8))
acc = "M0 70 " + " ".join(f"Q{30+i*60} {20 if i%2 else 120} {60+i*60} 70" for i in range(15))
waves = ('<svg width="920" height="380" viewBox="0 0 920 380" style="align-self:center;direction:ltr">'
         f'<path class="a" data-c="0" data-d="0.4" data-anim="draw" data-dur="1.8" d="{ecg}" transform="translate(0,20)" fill="none" stroke="{GOLD}" stroke-width="5"/>'
         + T(900, 22, "ضربان قلب (ECG)", 30, GOLD, anchor="end", extra='class="a" data-c="0" data-d="0.3" data-anim="fade"')
         + f'<path class="a" data-c="0" data-d="1.0" data-anim="draw" data-dur="1.8" d="{acc}" transform="translate(0,220)" fill="none" stroke="{MINT}" stroke-width="5"/>'
         + T(900, 222, "حرکت (شتاب‌سنج)", 30, MINT, anchor="end", extra='class="a" data-c="0" data-d="0.9" data-anim="fade"')
         + '</svg>')

def folds(n=8, rows=5):
    h = '<div style="align-self:center;margin-top:20px;direction:rtl">'
    for r in range(rows):
        h += f'<div class="row a" data-c="0" data-d="{0.8+0.45*r}" data-anim="left" style="gap:12px;margin:10px 0;align-items:center">'
        h += f'<span style="width:110px;font-size:28px;color:#cfd8d4">دور {fa(r+1)}</span>'
        for i in range(n):
            test = i == r
            h += (f'<div style="width:72px;height:72px;border-radius:14px;{"background:"+GOLD+";color:#0f3d34" if test else "background:"+G+";color:#fff"};'
                  f'display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900">{"آزمون" if test else ""}</div>')
        h += '</div>'
    h += f'<div class="row a" data-c="0" data-d="3.1" style="gap:10px;margin:6px 0 0 0;font-size:40px;color:#cfd8d4;padding-right:300px">⋮</div></div>'
    return h

legend = ('<div class="row a" data-c="0" data-d="0.5" style="justify-content:center;gap:40px;font-size:30px;margin-top:10px">'
          f'<span><span style="display:inline-block;width:30px;height:30px;border-radius:8px;background:{G};vertical-align:middle"></span> آموزش</span>'
          f'<span><span style="display:inline-block;width:30px;height:30px;border-radius:8px;background:{GOLD};vertical-align:middle"></span> آزمون (کنار گذاشته)</span></div>')

def leak_svg():
    s = '<svg width="920" height="640" viewBox="0 0 920 640" style="align-self:center;margin-top:16px">'
    s += f'<g class="a" data-c="0" data-d="0.2" data-anim="pop"><rect x="260" y="10" width="400" height="100" rx="20" fill="{CREAM}"/>' + T(460, 72, "کل داده", 40, "#0f3d34", 900) + '</g>'
    s += f'<line class="a" data-c="2" data-anim="draw" x1="460" y1="112" x2="460" y2="190" stroke="{GOLD}" stroke-width="6"/>'
    s += (f'<g class="a" data-c="2" data-d="0.3" data-anim="pop"><rect x="140" y="195" width="640" height="130" rx="20" fill="rgba(255,255,255,.08)" stroke="{RED}" stroke-width="5"/>'
          + T(460, 250, "استانداردسازی + انتخاب ویژگی", 38, "#fff", 900) + T(460, 298, "روی «کل» داده", 30, RED, 700) + '</g>')
    s += f'<line class="a" data-c="2" data-d="1.0" data-anim="draw" x1="460" y1="327" x2="460" y2="400" stroke="{GOLD}" stroke-width="6"/>'
    s += (f'<g class="a" data-c="2" data-d="1.3" data-anim="pop"><rect x="380" y="405" width="400" height="110" rx="20" fill="{G}"/>' + T(580, 472, "آموزش", 40, "#fff", 900) + '</g>'
          f'<g class="a" data-c="2" data-d="1.5" data-anim="pop"><rect x="140" y="405" width="220" height="110" rx="20" fill="{GOLD}"/>' + T(250, 472, "آزمون", 40, "#0f3d34", 900) + '</g>')
    s += (f'<path class="a" data-c="2" data-d="2.4" data-anim="draw" data-dur="1.0" d="M150 460 C 40 460, 40 260, 138 260" fill="none" stroke="{RED}" stroke-width="7" stroke-dasharray="14 10"/>'
          f'<polygon class="a" data-c="2" data-d="3.2" data-anim="pop" points="138,246 160,260 138,274" fill="{RED}"/>')
    s += f'<g class="a" data-c="2" data-d="3.4" data-anim="pop"><rect x="300" y="550" width="320" height="80" rx="16" fill="none" stroke="{RED}" stroke-width="6"/>' + T(460, 604, "نشت داده!", 44, RED, 900) + '</g>'
    s += '</svg>'
    return s

def bars(vals, labels, cols, c=0, d=0.3, H=520, unit="٪"):
    W = 920; n = len(vals); bw = 200; gap = (W - n * bw) / (n + 1)
    s = f'<svg width="{W}" height="{H+90}" viewBox="0 0 {W} {H+90}" style="align-self:center;margin-top:20px">'
    s += f'<line x1="20" y1="{H}" x2="{W-20}" y2="{H}" stroke="#7fa79b" stroke-width="3"/>'
    for i, (v, lab, col) in enumerate(zip(vals, labels, cols)):
        x = W - gap - (i + 1) * bw - i * gap  # RTL order
        bh = (H - 80) * v / 100
        s += f'<rect class="a oy-b" data-c="{c}" data-d="{d+0.5*i}" data-anim="bary" data-dur="1.2" x="{x}" y="{H-bh}" width="{bw}" height="{bh}" rx="14" fill="{col}"/>'
        s += (f'<text class="a" data-c="{c}" data-d="{d+0.5*i}" data-anim="count" data-to="{v}" data-dur="1.2" x="{x+bw/2-18}" y="{H-bh-22}" text-anchor="middle" '
              f'font-size="52" fill="#fff" font-weight="900" font-family="Vazirmatn">۰</text>'
              + T(x + bw / 2 + 38, H - bh - 22, unit, 44, "#fff", 900, extra=f'class="a" data-c="{c}" data-d="{d+0.5*i}" data-anim="fade"'))
        s += T(x + bw / 2, H + 56, lab, 32, "#cfd8d4", 700, extra=f'class="a" data-c="{c}" data-d="{d+0.5*i}" data-anim="fade"')
    s += '</svg>'
    return s

def right_svg():
    s = '<svg width="920" height="470" viewBox="0 0 920 470" style="align-self:center;margin-top:10px">'
    s += f'<rect class="a" data-c="0" data-d="0.2" data-anim="fade" x="10" y="20" width="900" height="290" rx="26" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="16 10"/>'
    s += T(870, 60, "داخل هر دور", 32, GOLD, 900, "end", 'class="a" data-c="0" data-d="0.3" data-anim="fade"')
    steps = [("آموزشِ همان دور", G, "#fff"), ("پیش‌پردازش", CREAM, "#0f3d34"), ("مدل", G, "#fff")]
    for i, (lab, bg, fg) in enumerate(steps):
        x = 640 - i * 300
        s += f'<g class="a" data-c="0" data-d="{0.6+0.5*i}" data-anim="pop"><rect x="{x}" y="100" width="240" height="120" rx="18" fill="{bg}"/>' + T(x + 120, 172, lab, 32, fg, 900) + '</g>'
        if i < 2:
            s += T(x - 30, 176, "←", 52, GOLD, 900, extra=f'class="a" data-c="0" data-d="{0.8+0.5*i}" data-anim="fade"')
    s += T(460, 280, "میانگین، انحراف معیار و ویژگی‌ها فقط از دادهٔ آموزش", 30, "#cfd8d4", 700, extra='class="a" data-c="1" data-anim="fade"')
    s += f'<g class="a" data-c="0" data-d="2.2" data-anim="up"><rect x="40" y="350" width="300" height="100" rx="18" fill="{GOLD}"/>' + T(190, 412, "آزمون ✓", 38, "#0f3d34", 900) + '</g>'
    s += T(620, 412, "فقط در پایان، یک بار ارزیابی", 32, "#fff", 700, extra='class="a" data-c="0" data-d="2.4" data-anim="fade"')
    s += '</svg>'
    return s

def people():
    h = '<div class="row a" data-c="2" style="justify-content:center;gap:30px;margin-top:14px">'
    for p in range(3):
        test = p == 0
        col = GOLD if test else G
        h += (f'<div class="a" data-c="2" data-d="{0.3+0.3*p}" data-anim="pop" style="border:4px solid {col};border-radius:22px;padding:14px 18px;text-align:center">'
              f'<div style="font-size:52px">👤</div><div class="row" style="gap:6px;justify-content:center">'
              + ''.join(f'<div style="width:30px;height:42px;border-radius:6px;background:{col}"></div>' for _ in range(4)) +
              f'</div><div style="font-size:26px;margin-top:8px;color:{col}">{"همه با هم کنار" if test else "فرد " + fa(p+1)}</div></div>')
    h += '</div>'
    return h

R1 = [
 {"cues": ["در پایپ‌لاین پوشیدنی‌های خودمان، تغییرپذیری ضربان قلب و حرکت را از یک دیتاست عمومی نوار قلب و شتاب‌سنج کنار هم گذاشتیم.",
           "مدل، رگرسیون لجستیک بود و با اعتبارسنجی «یکی را کنار بگذار» ارزیابی شد."],
  "html": '<div class="k a" data-c="0">از کارهای خودمان · پایپ‌لاین پوشیدنی‌ها</div>'
          '<div class="h2 a" data-c="0" data-d="0.2">قلب <em>×</em> حرکت</div>' + waves +
          '<div class="row" style="justify-content:center;gap:24px;margin-top:20px"><span class="tag a" data-c="1" data-anim="pop">رگرسیون لجستیک</span>'
          '<span class="tag a" data-c="1" data-d="0.5" data-anim="pop"><span class="ltr">LOOCV</span></span></div>'},
 {"cues": ["در این روش، هر بار یک مورد کنار گذاشته می‌شود، مدل روی بقیه آموزش می‌بیند و همان یک مورد را پیش‌بینی می‌کند.",
           "این کار برای همهٔ موارد تکرار می‌شود، و دقت نهایی از همهٔ پیش‌بینی‌ها به دست می‌آید."],
  "html": '<div class="k a" data-c="0">اعتبارسنجی «یکی را کنار بگذار»</div><div class="h2 a" data-c="0" data-d="0.2">هر بار، <em>یکی</em> بیرون</div>'
          + legend + folds() +
          '<div class="row" style="justify-content:center;gap:20px;margin-top:16px"><div class="box a" data-c="1" data-anim="pop">همهٔ دورها</div>'
          '<span class="arrow a" data-c="1" data-d="0.4">←</span><div class="box a" data-c="1" data-d="0.7" data-anim="pop" style="border-color:#f3c48f"><b class="gold">دقت نهایی</b></div></div>'},
 {"cues": ["اما یک خطای رایج همه‌چیز را خراب می‌کند: نشت داده.",
           "یعنی اطلاعاتی از دادهٔ آزمون، پیش از ارزیابی، وارد آموزش شود.",
           "مثلاً استانداردسازی یا انتخاب ویژگی را یک بار روی کل داده انجام دهیم، و بعد اعتبارسنجی کنیم."],
  "html": '<div class="k a" data-c="0">خطای رایج</div><div class="h2 a" data-c="0" data-d="0.2"><em>نشت داده</em> چیست؟</div>'
          '<div class="p a" data-c="1" style="text-align:center;margin-top:10px">دادهٔ آزمون، پنهانی در آموزش «دیده» می‌شود</div>' + leak_svg()},
 {"cues": ["نتیجه؟ مدل روی کاغذ بهتر از واقعیت به نظر می‌رسد.",
           "در این مثال فرضی، دقت با نشت داده ۸۵ درصد است و با روش درست ۶۸ درصد."],
  "html": '<div class="k a" data-c="0">مثال فرضی</div><div class="h2 a" data-c="0" data-d="0.2">روی کاغذ، <em>بهتر</em> از واقعیت</div>'
          + bars([85, 68], ["با نشت داده", "اعتبارسنجی درست"], [RED, G], c=1, d=0.4) +
          '<div class="ref a" data-c="1" data-d="1.8" style="text-align:center">اعداد فرضی و فقط برای توضیح‌اند</div>'},
 {"cues": ["راه‌حل: هر مرحلهٔ پیش‌پردازش را داخل هر دور اعتبارسنجی انجام دهید.",
           "یعنی میانگین، انحراف معیار و ویژگی‌ها فقط از دادهٔ آموزشِ همان دور بیاید.",
           "و اگر از هر نفر چند اندازه‌گیری دارید، همهٔ داده‌های یک نفر را با هم کنار بگذارید."],
  "html": '<div class="k a" data-c="0">روش درست</div><div class="h2 a" data-c="0" data-d="0.2">پیش‌پردازش <em>داخل</em> حلقه</div>' + right_svg() + people()},
 {"cues": ["خلاصه: پیش‌پردازش داخل حلقه، تفکیک بر اساس فرد، و گزارش دقیق روش اعتبارسنجی.",
           "منبع: پولدرک و همکاران، ۲۰۲۰. این ویدیو را برای همکارتان بفرستید."],
  "html": '<div class="k a" data-c="0">چک‌لیست اعتبارسنجی</div>'
          '<div class="li a" data-c="0" data-anim="right"><span class="tick">✓</span>پیش‌پردازش و انتخاب ویژگی داخل هر دور</div>'
          '<div class="li a" data-c="0" data-d="1.0" data-anim="right"><span class="tick">✓</span>داده‌های هر نفر، با هم در آموزش یا آزمون</div>'
          '<div class="li a" data-c="0" data-d="2.0" data-anim="right"><span class="tick">✓</span>روش اعتبارسنجی را دقیق گزارش کنید</div>'
          '<div class="chip a" data-c="1" data-anim="pop">بفرستید برای همکارتان 📩</div>'
          '<div class="ref a" data-c="1" data-d="0.4"><span class="ltr">Poldrack et al. JAMA Psychiatry 2020;77:534</span></div>'},
]

# ================================================================ Reel 2: mediation (ARAS registry) + service offer
sites = ''.join(
    f'<div class="a" data-c="0" data-d="{0.5+0.3*i}" data-anim="pop" style="width:170px;height:170px;border-radius:50%;border:5px solid {GOLD};display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:700">مرکز {fa(i+1)}</div>'
    for i in range(3))

def med_svg(c_nodes=0, c_a=1, c_b=1, c_c=2, d_b=1.2, show_vals=False, cv=0):
    cdir = c_c is not None
    s = '<svg width="920" height="560" viewBox="0 0 920 560" style="align-self:center;margin-top:10px">'
    nodes = [(760, 430, "متغیر مستقل", "X", 0.2), (460, 110, "میانجی", "M", 0.6), (160, 430, "پیامد", "Y", 1.0)]
    for x, y, lab, l, d in nodes:
        s += (f'<g class="a" data-c="{c_nodes}" data-d="{d}" data-anim="pop"><circle cx="{x}" cy="{y}" r="100" fill="{CREAM}"/>'
              + T(x, y - 4, l, 64, "#0f3d34", 900) + T(x, y + 50, lab, 28, RUST, 700) + '</g>')
    s += f'<line class="a" data-c="{c_a}" data-d="0.2" data-anim="draw" x1="690" y1="355" x2="545" y2="190" stroke="{GOLD}" stroke-width="8"/>'
    s += f'<polygon class="a" data-c="{c_a}" data-d="0.9" data-anim="pop" points="535,178 565,192 548,210" fill="{GOLD}"/>'
    s += T(665, 250, "a" + (" = ۰٫۴" if show_vals else ""), 44, GOLD, 900, extra=f'class="a" data-c="{c_a}" data-d="0.6" data-anim="pop"')
    s += f'<line class="a" data-c="{c_b}" data-d="{d_b}" data-anim="draw" x1="375" y1="190" x2="230" y2="355" stroke="{GOLD}" stroke-width="8"/>'
    s += f'<polygon class="a" data-c="{c_b}" data-d="{d_b+0.7}" data-anim="pop" points="222,367 228,335 252,350" fill="{GOLD}"/>'
    s += T(255, 250, ("b = ۰٫۵" if show_vals else "b"), 44, GOLD, 900, extra=f'class="a" data-c="{c_b}" data-d="{d_b+0.4}" data-anim="pop"')
    if cdir: s += f'<line class="a" data-c="{c_c}" data-d="0.2" data-anim="draw" x1="660" y1="430" x2="275" y2="430" stroke="{MINT}" stroke-width="7" stroke-dasharray="16 10"/>'
    if cdir: s += f'<polygon class="a" data-c="{c_c}" data-d="0.9" data-anim="pop" points="262,430 288,416 288,444" fill="{MINT}"/>'
    if cdir: s += T(460, 500, "c′ · اثر مستقیم", 38, MINT, 900, extra=f'class="a" data-c="{c_c}" data-d="0.6" data-anim="pop"')
    s += '</svg>'
    return s

def boot_svg():
    hs = [2, 5, 10, 18, 26, 30, 27, 21, 15, 10, 6, 4, 2, 1]
    W, H, bw = 900, 420, 52
    s = f'<svg width="{W}" height="{H+70}" viewBox="0 0 {W} {H+70}" style="align-self:center;margin-top:10px;direction:ltr">'
    x0 = 80
    s += f'<line x1="20" y1="{H}" x2="{W-20}" y2="{H}" stroke="#7fa79b" stroke-width="3"/>'
    s += f'<line class="a" data-c="1" data-d="0.2" data-anim="draw" x1="50" y1="60" x2="50" y2="{H}" stroke="#fff" stroke-width="4" stroke-dasharray="10 10"/>'
    s += T(50, 40, "۰", 34, "#fff", 900, extra='class="a" data-c="1" data-d="0.2" data-anim="fade"')
    for i, h in enumerate(hs):
        bh = h * 10
        inside = 2 <= i <= 11
        s += (f'<rect class="a oy-b" data-c="1" data-d="{0.6+0.1*i}" data-anim="bary" x="{x0+i*bw+4}" y="{H-bh}" width="{bw-8}" height="{bh}" rx="6" '
              f'fill="{GOLD if inside else "#7fa79b"}"/>')
    lo, hi = x0 + 2 * bw + 4, x0 + 12 * bw - 4
    s += f'<rect class="a" data-c="2" data-anim="barx" data-dur="1.0" x="{lo}" y="{H+18}" width="{hi-lo}" height="14" rx="7" fill="{GOLD}"/>'
    s += T((lo + hi) / 2, H + 64, "فاصلهٔ اطمینان ۹۵٪ (بوت‌استرپ)", 30, GOLD, 900, extra='class="a" data-c="2" data-d="0.5" data-anim="fade"')
    s += '</svg>'
    return s

timeline = ('<div class="row" style="justify-content:center;gap:16px;margin-top:30px">'
            + ''.join(f'<div class="a" data-c="0" data-d="{0.5+0.4*i}" data-anim="pop" style="text-align:center"><div style="width:150px;height:150px;border-radius:50%;background:{CREAM};color:#0f3d34;display:flex;align-items:center;justify-content:center;font-size:60px;font-weight:900">{l}</div>'
                      f'<div style="font-size:30px;margin-top:10px;color:#cfd8d4">{t}</div></div>' + ('<span class="arrow a" data-c="0" data-d="%.1f">←</span>' % (0.7 + 0.4 * i) if i < 2 else '')
                      for i, (l, t) in enumerate([("X", "زمان ۱"), ("M", "زمان ۲"), ("Y", "زمان ۳")]))
            + '</div>')

R2 = [
 {"cues": ["در رجیستری آراس، با سه مرکز و حدود ۷۰۰ بیمار اپیزود اول سایکوز، رگرسیون و میانجی‌گری انجام دادیم.",
           "میانجی‌گری می‌پرسد: یک متغیر از چه مسیری روی پیامد اثر می‌گذارد؟"],
  "html": '<div class="k a" data-c="0">از کارهای خودمان · رجیستری آراس</div>'
          f'<div class="row" style="justify-content:space-between;margin:20px 0">{sites}</div>'
          '<div class="row a" data-c="0" data-d="1.6" style="justify-content:center;gap:24px;margin-top:20px"><span class="big" data-c="0" data-d="1.6" data-anim="count" data-to="700" data-dur="1.6">۰</span><span style="font-size:44px;font-weight:700">بیمار</span></div>'
          '<div class="h2 a" data-c="1" style="text-align:center;margin-top:40px">از <em>چه مسیری</em> اثر می‌گذارد؟</div>'},
 {"cues": ["مدل میانجی‌گری سه جزء دارد: متغیر مستقل، میانجی، و پیامد.",
           "مسیر a از متغیر مستقل به میانجی می‌رود، و مسیر b از میانجی به پیامد.",
           "مسیر c پریم، اثر مستقیم است؛ بخشی که از میانجی عبور نمی‌کند."],
  "html": '<div class="k a" data-c="0">مدل میانجی‌گری</div><div class="h2 a" data-c="0" data-d="0.2">سه متغیر، <em>دو مسیر</em></div>' + med_svg()},
 {"cues": ["اثر غیرمستقیم، یعنی اثری که از راه میانجی می‌گذرد، برابر است با a ضربدر b.",
           "در این مثال فرضی، a برابر ۰٫۴ و b برابر ۰٫۵ است؛ پس اثر غیرمستقیم ۰٫۲ است."],
  "html": '<div class="k a" data-c="0">اثر غیرمستقیم · مثال فرضی</div>' + med_svg(0, 0, 0, None, d_b=0.6, show_vals=True)
          + '<div class="row" style="justify-content:center;gap:20px;margin-top:10px;direction:ltr;font-size:72px;font-weight:900">'
          '<span class="a" data-c="0" data-d="0.4" data-anim="pop">a</span><span class="a gold" data-c="0" data-d="0.7" data-anim="pop">×</span><span class="a" data-c="0" data-d="1.0" data-anim="pop">b</span>'
          '<span class="a gold" data-c="1" data-d="1.6" data-anim="pop">=</span><span class="a gold" data-c="1" data-d="2.0" data-anim="pop">۰٫۲</span></div>'},
 {"cues": ["برای آزمون آن، روش گام‌به‌گام یا آزمون سوبل کافی نیست، چون توزیع a ضربدر b معمولاً نرمال نیست.",
           "روش توصیه‌شده بوت‌استرپ است: هزاران بار نمونه‌گیری مجدد، و ساختن فاصلهٔ اطمینان برای اثر غیرمستقیم.",
           "اگر این فاصله صفر را در بر نگیرد، شواهدی از اثر غیرمستقیم داریم."],
  "html": '<div class="k a" data-c="0">آزمون اثر غیرمستقیم</div><div class="h2 a" data-c="0" data-d="0.2">سوبل ✗ · <em>بوت‌استرپ</em> ✓</div>'
          '<div class="row a" data-c="1" style="justify-content:center;gap:18px;margin-top:10px"><span class="big" style="font-size:96px" data-c="1" data-anim="count" data-to="5000" data-dur="2.0">۰</span><span style="font-size:40px;font-weight:700">بار نمونه‌گیری مجدد</span></div>'
          + boot_svg() +
          '<div class="chip a" data-c="2" data-d="1.0" data-anim="pop" style="align-self:center">صفر بیرون از بازه ← شواهد اثر غیرمستقیم</div>'},
 {"cues": ["یک هشدار مهم: اگر همهٔ متغیرها هم‌زمان اندازه‌گیری شده باشند، میانجی‌گری علیت را ثابت نمی‌کند.",
           "ترتیب زمانی و مبنای نظری مدل را در مقاله صریح بنویسید."],
  "html": '<div class="k a" data-c="0">هشدار</div><div class="h2 a" data-c="0" data-d="0.2">میانجی‌گری ≠ <em>اثبات علیت</em></div>' + timeline +
          '<div class="card a" data-c="1" data-anim="up" style="margin-top:40px"><div class="lab">در مقاله بنویسید</div>ترتیب زمانی اندازه‌گیری‌ها + مبنای نظری مدل</div>'
          '<div class="ref a" data-c="1" data-d="0.4"><span class="ltr">Preacher &amp; Hayes 2008 · Maxwell &amp; Cole 2007</span></div>'},
 {"cues": ["اگر دادهٔ بالینی یا رجیستری دارید و می‌خواهید این تحلیل‌ها را درست اجرا و گزارش کنید، در بی‌اندپی کنارتان هستیم.",
           "تحلیل آماری از ۲۵۰ دلار و مدل‌سازی پیشرفته از ۵۰۰ دلار؛ همراه با کد، خلاصهٔ ساده و یک بار اصلاح.",
           "بررسی اولیه رایگان است. لینک در بیو."],
  "html": '<div class="k a" data-c="0">خدمت تحلیل آماری</div><div class="h2 a" data-c="0" data-d="0.2">رگرسیون و میانجی‌گری، <em>درست و قابل دفاع</em></div>'
          '<div class="row" style="gap:30px;margin-top:30px;justify-content:center">'
          '<div class="box a" data-c="1" data-anim="pop" style="text-align:center;min-width:380px"><div style="font-size:30px">تحلیل آماری</div><div class="row" style="justify-content:center;gap:10px"><span style="font-size:36px">از</span><span class="big" style="font-size:110px" data-c="1" data-anim="count" data-to="250" data-dur="1.2">۰</span><span class="gold" style="font-size:56px;font-weight:900">$</span></div></div>'
          '<div class="box a" data-c="1" data-d="0.6" data-anim="pop" style="text-align:center;min-width:380px"><div style="font-size:30px">مدل‌سازی پیشرفته</div><div class="row" style="justify-content:center;gap:10px"><span style="font-size:36px">از</span><span class="big" style="font-size:110px" data-c="1" data-d="0.6" data-anim="count" data-to="500" data-dur="1.2">۰</span><span class="gold" style="font-size:56px;font-weight:900">$</span></div></div></div>'
          '<div class="li a" data-c="1" data-d="1.6" data-anim="right"><span class="tick">✓</span>کد + خلاصهٔ ساده + یک بار اصلاح</div>'
          '<div class="chip a" data-c="2" data-anim="pop">بررسی اولیه رایگان · لینک در بیو</div>'},
]

# ================================================================ Reel 3: multiple comparisons myth (CHR dataset)
faces = ''.join(f'<div class="a" data-c="1" data-d="{0.3+0.25*i}" data-anim="pop" style="text-align:center"><div style="font-size:84px">{e}</div><div style="font-size:28px;color:#cfd8d4">{n}</div></div>'
                for i, (e, n) in enumerate([("😊", "شادی"), ("😢", "غم"), ("😠", "خشم"), ("😨", "ترس"), ("😲", "تعجب"), ("🤢", "انزجار")]))
ptab_rows = [("شادی", "0.03"), ("غم", "0.21"), ("خشم", "0.004"), ("ترس", "0.47"), ("تعجب", "0.08"), ("انزجار", "0.62")]

def ptable():
    h = '<div style="align-self:center;width:760px;margin-top:16px">'
    h += f'<div class="row" style="justify-content:space-between;font-size:30px;color:{GOLD};font-weight:700;padding:0 30px"><span>هیجان</span><span class="ltr">p</span><span>پس از بونفرونی</span></div>'
    for i, (n, p) in enumerate(ptab_rows):
        ok = float(p) < 0.05 / 6
        naive = float(p) < 0.05
        h += (f'<div class="row a" data-c="0" data-d="{0.3+0.2*i}" data-anim="right" style="justify-content:space-between;background:rgba(255,255,255,.07);border-radius:14px;padding:10px 30px;margin:8px 0;font-size:34px">'
              f'<span style="width:180px">{n}</span><span class="ltr" style="width:140px;text-align:center;{"color:"+GOLD+";font-weight:900" if naive else ""}">{p}</span>'
              f'<span class="a" data-c="2" data-d="{0.2*i}" data-anim="pop" style="width:200px;text-align:center;font-weight:900;color:{MINT if ok else RED}">{"✓ معنادار" if ok else ("✗" if naive else "—")}</span></div>')
    h += '</div>'
    return h

R3 = [
 {"cues": ["افسانه: اگر از میان چند آزمون، یکی معنادار شد، یعنی یک یافتهٔ واقعی پیدا کرده‌ام.",
           "نه لزوماً؛ هر آزمون اضافه، یک شانس تازه برای «مثبت کاذب» است."],
  "html": '<div class="k a" data-c="0">افسانه یا واقعیت؟</div>'
          '<div class="row a" data-c="0" data-d="0.3" style="justify-content:center;gap:18px;flex-wrap:wrap;direction:ltr;width:760px;align-self:center">'
          + ''.join(f'<span class="tag a" data-c="0" data-d="{0.4+0.12*i}" data-anim="pop" style="font-size:30px;{"background:"+GOLD+";color:#0f3d34" if i==3 else ""}">p = {v}</span>' for i, v in enumerate(["0.41", "0.67", "0.22", "0.04", "0.58", "0.31"])) +
          '</div><div class="h a" data-c="0" data-d="1.4" style="text-align:center;margin-top:40px">= یافتهٔ <em>واقعی</em>؟</div>'
          '<div style="position:relative;height:200px"><div class="stamp a" data-c="1" data-anim="pop" style="left:230px;top:30px">نه لزوماً</div></div>'},
 {"cues": ["در دادهٔ افراد در معرض خطر بالینیِ ما، حرکت خودبه‌خودی سر و بازشناسی هیجان چهره بررسی می‌شود؛ مقاله در حال آماده‌سازی است.",
           "در چنین داده‌هایی وسوسه این است که برای هر هیجان، یک آزمون جدا انجام دهیم."],
  "html": '<div class="k a" data-c="0">از کارهای خودمان · در حال آماده‌سازی</div><div class="h2 a" data-c="0" data-d="0.2">حرکت سر و <em>بازشناسی هیجان چهره</em></div>'
          f'<div class="row" style="justify-content:space-between;margin-top:50px">{faces}</div>'
          '<div class="row" style="justify-content:space-between;margin-top:30px">' + ''.join(f'<div class="tag a" data-c="1" data-d="{1.8+0.2*i}" data-anim="pop" style="font-size:26px">آزمون {fa(i+1)}</div>' for i in range(6)) + '</div>'},
 {"cues": ["هر آزمون با آلفای ۰٫۰۵، پنج درصد احتمال مثبت کاذب دارد.",
           "اما با شش آزمون مستقل، احتمال این‌که دست‌کم یکی به‌طور کاذب معنادار شود، حدود ۲۶ درصد است.",
           "و با بیست آزمون، این عدد به حدود ۶۴ درصد می‌رسد."],
  "html": '<div class="k a" data-c="0">احتمال دست‌کم یک مثبت کاذب</div><div class="h2 a" data-c="0" data-d="0.2"><span class="ltr">1 − 0.95<sup>k</sup></span></div>'
          + bars([5, 26, 64], ["۱ آزمون", "۶ آزمون", "۲۰ آزمون"], [MINT, GOLD, RED], c=0, d=0.6, H=600).replace('data-c="0" data-d="1.1"', 'data-c="1" data-d="0.1"').replace('data-c="0" data-d="1.6"', 'data-c="2" data-d="0.1"') +
          '<div class="ref a" data-c="1" data-d="1.4" style="text-align:center">با فرض آزمون‌های مستقل و α = ۰٫۰۵</div>'},
 {"cues": ["چه کنیم؟ اول، پیش از تحلیل، یک پیامد اصلی تعیین و ثبت کنید.",
           "دوم، برای آزمون‌های متعدد اصلاح کنید؛ مثلاً با بونفرونی یا هولم، یا با روش بنجامینی-هوخبرگ برای کنترل نرخ کشف کاذب.",
           "در این جدول فرضی، با بونفرونی آستانه ۰٫۰۵ تقسیم بر ۶ است، و فقط یک نتیجه معنادار می‌ماند.",
           "سوم، تحلیل‌های اکتشافی را صادقانه «اکتشافی» بنامید."],
  "html": '<div class="k a" data-c="0">راه‌حل · جدول فرضی</div>'
          '<div class="row" style="gap:16px;justify-content:center;flex-wrap:wrap">'
          '<span class="tag a" data-c="0" data-d="0.2" data-anim="pop">۱ · پیامد اصلی از قبل</span>'
          '<span class="tag a" data-c="1" data-anim="pop">۲ · بونفرونی / هولم / <span class="ltr">FDR</span></span>'
          '<span class="tag a" data-c="3" data-anim="pop">۳ · «اکتشافی» بنامید</span></div>'
          + ptable() +
          '<div class="row a" data-c="2" data-d="0.4" style="justify-content:center;font-size:36px;margin-top:10px;direction:ltr">threshold = 0.05 / 6 ≈ <b class="gold">&nbsp;0.008</b></div>'},
 {"cues": ["خلاصه: تعداد آزمون‌ها را گزارش کنید، و یک نتیجهٔ معنادار از میان ده‌ها آزمون را با احتیاط تفسیر کنید.",
           "منبع: بندر و لانگه، مجلهٔ اپیدمیولوژی بالینی، ۲۰۰۱. ذخیره کنید و برای همکارتان بفرستید."],
  "html": '<div class="k a" data-c="0">قبل از ارسال مقاله</div>'
          '<div class="li a" data-c="0" data-anim="right"><span class="tick">✓</span>تعداد کل آزمون‌ها را گزارش کنید</div>'
          '<div class="li a" data-c="0" data-d="1.0" data-anim="right"><span class="tick">✓</span>پیامد اصلی را از قبل مشخص کنید</div>'
          '<div class="li a" data-c="0" data-d="2.0" data-anim="right"><span class="tick">✓</span>روش اصلاح را نام ببرید</div>'
          '<div class="chip a" data-c="1" data-anim="pop">ذخیره کنید 📌 · برای همکارتان بفرستید</div>'
          '<div class="ref a" data-c="1" data-d="0.4"><span class="ltr">Bender &amp; Lange. J Clin Epidemiol 2001;54:343</span></div>'},
]

JOBS = {"r1": ("2026-12-05_leakage_reel_fa", R1, 5.0), "r2": ("2026-12-07_mediation_reel_fa", R2, 4.0), "r3": ("2026-12-09_multipletests_reel_fa", R3, 3.0)}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "r1"
    prev = "--preview" in sys.argv
    for key in which.split(","):
        name, sc, cov = JOBS[key]
        if prev:
            from reel2 import build
            _, total, subs = build(sc, "fa")
            ts = [round(s[0] + 2.2, 1) for s in subs]
            outs, total, subs = render(name, sc, OUT, HTMLD, lang="fa", frames_only=ts)
            print(total); print("\n".join(outs))
        else:
            mp4, total, subs = render(name, sc, OUT, HTMLD, lang="fa", cover_t=cov)
            print(mp4, total)
