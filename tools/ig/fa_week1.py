"""Persian reels, week of 2026-11-28 (silent, full subtitles for Melika's own InShot voiceover)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel2 import render, FA_DIG

OUT = "/home/claude/beyondp/ig/reels"
HTMLD = "/tmp/claude-0/-home-claude-beyondp/032ea075-94c6-57cf-a8a0-d5a855e298df/scratchpad/gen/html"
os.makedirs(OUT, exist_ok=True); os.makedirs(HTMLD, exist_ok=True)
fa = lambda x: str(x).translate(FA_DIG)

# ---------------------------------------------------------------- shared bits
def grid(cols, rows, holes=(), hole_c=1, hole_d=0.0, cellw=190, cellh=72, values=None, hl_rows=(), hl_c=1, qmarks=(), stagger=0.18):
    """Data table: rows x cols filled cells; `holes` = set of (r,c) that disappear at cue hole_c."""
    W = len(cols) * cellw + 120
    h = f'<svg width="{W}" height="{(rows+1)*cellh+20}" viewBox="0 0 {W} {(rows+1)*cellh+20}" style="align-self:center;direction:ltr">'
    X = lambda j: W - 100 - (j + 1) * cellw  # RTL: first column on the right
    for j, c in enumerate(cols):
        x = X(j)
        h += f'<text x="{x+(cellw-14)/2}" y="40" text-anchor="middle" font-size="30" fill="#f3c48f" font-weight="700" font-family="Vazirmatn">{c}</text>'
    for i in range(rows):
        y = 60 + i * cellh
        hl = i in hl_rows
        h += (f'<g class="a" data-c="{hl_c}" data-anim="fade"><rect x="4" y="{y+4}" width="{W-8}" height="{cellh-6}" rx="12" fill="none" stroke="#f3c48f" stroke-width="4"/></g>' if hl else '')
        h += f'<text x="{W-50}" y="{y+cellh/2+10}" text-anchor="middle" font-size="28" fill="#cfd8d4" font-family="Vazirmatn">{fa(i+1)}</text>'
        for j in range(len(cols)):
            x = X(j)
            h += f'<rect x="{x}" y="{y+8}" width="{cellw-14}" height="{cellh-16}" rx="10" fill="none" stroke="#7fa79b" stroke-width="2" stroke-dasharray="8 6"/>'
            v = values[i][j] if values and values[i][j] is not None else ""
            cell = (f'<rect x="{x}" y="{y+8}" width="{cellw-14}" height="{cellh-16}" rx="10" fill="#2f8f78"/>'
                    f'<text x="{x+(cellw-14)/2}" y="{y+cellh/2+10}" text-anchor="middle" font-size="32" fill="#fff" font-family="Vazirmatn" font-weight="700">{v}</text>')
            if (i, j) in holes:
                h += f'<g class="a" data-c="{hole_c}" data-d="{hole_d + stagger*len([1 for (a,b) in holes if (a,b)<(i,j)])}" data-anim="hole" data-dur="0.5">{cell}</g>'
            else:
                h += f'<g>{cell}</g>'
            if (i, j) in qmarks:
                h += (f'<g class="a" data-c="{hole_c}" data-d="{hole_d+1.0}" data-anim="pop"><text x="{x+(cellw-14)/2}" y="{y+cellh/2+14}" text-anchor="middle" font-size="42" fill="#e2735a" font-weight="900">؟</text></g>')
    h += '</svg>'
    return h

# ---------------------------------------------------------------- Reel 1: missing data (ARAS)
sites = ''.join(
    f'<div class="a" data-c="0" data-d="{0.5+0.35*i}" data-anim="pop" style="width:200px;height:200px;border-radius:50%;border:5px solid #f3c48f;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:34px;font-weight:700">مرکز {fa(i+1)}</div>'
    for i in range(3))
cols = ["سن", "کیفیت زندگی", "شدت علائم", "پیگیری"]
ages = [19, 21, 23, 29, 34, 38, 44]
sev = [None]*7

R1 = [
 {"cues": ["روی داده‌های رجیستری آراس کار کرده‌ایم: سه مرکز و حدود ۷۰۰ بیمار اپیزود اول سایکوز.",
           "در هر دادهٔ واقعی مثل این، بعضی خانه‌های جدول خالی‌اند."],
  "html": '<div class="k a" data-c="0">از کارهای خودمان · رجیستری آراس</div>'
          f'<div class="row" style="justify-content:space-between;margin:20px 0">{sites}</div>'
          '<div class="row a" data-c="0" data-d="1.8" style="justify-content:center;gap:24px;margin-top:30px"><span class="big" data-c="0" data-d="1.8" data-anim="count" data-to="700" data-dur="1.6">۰</span><span style="font-size:44px;font-weight:700">بیمار</span></div>'
          '<div class="a" data-c="1" style="margin-top:30px">' + grid(cols, 4, holes={(0,3),(2,1),(3,3)}, hole_c=1, hole_d=1.2, cellh=64) + '</div>'},
 {"cues": ["قبل از هر مدلی باید پرسید: چرا این داده‌ها گم شده‌اند؟",
           "چون جواب این سؤال، روش درست تحلیل را تعیین می‌کند."],
  "html": '<div class="a" data-c="0" data-anim="pop" style="align-self:center;width:330px;height:330px;border-radius:50%;background:#f3c48f;color:#0f3d34;display:flex;align-items:center;justify-content:center;font-size:250px;font-weight:900;line-height:1">؟</div>'
          '<div class="h a" data-c="0" data-d="0.4" style="text-align:center;margin-top:40px"><em>چرا</em> گم شده؟</div>'
          '<div class="row a" data-c="1" style="justify-content:center;gap:26px;margin-top:40px"><span class="tag">MCAR</span><span class="tag">MAR</span><span class="tag">MNAR</span></div>'},
 {"cues": ["حالت اول: گمشدگی کاملاً تصادفی، یا ام‌سی‌اِی‌آر.",
           "مثلاً یک نمونهٔ خون در راه آزمایشگاه گم می‌شود؛ ربطی به ویژگی بیمار ندارد.",
           "اینجا تحلیل روی موارد کامل سوگیری ندارد؛ فقط حجم نمونه و توان آماری کم می‌شود."],
  "html": '<div class="k a" data-c="0">۱ · <span class="ltr">MCAR</span></div><div class="h2 a" data-c="0" data-d="0.2">گمشدگی <em>کاملاً تصادفی</em></div>'
          '<div class="a" data-c="1" style="margin-top:24px">' + grid(cols, 7, holes={(0,2),(2,0),(3,3),(5,1),(6,2)}, hole_c=1, hole_d=0.6, values=[[fa(a),None,None,None] for a in ages]) + '</div>'
          '<div class="row a" data-c="1" data-d="2.2" style="justify-content:center;font-size:32px;color:#cfd8d4">خانه‌های خالی، پراکنده و بی‌الگو</div>'
          '<div class="row" style="gap:24px;margin-top:26px;justify-content:center">'
          '<div class="box a" data-c="2" data-anim="pop"><span class="tick">✓</span> سوگیری ندارد</div>'
          '<div class="box a" data-c="2" data-d="0.7" data-anim="pop"><span class="gold" style="font-weight:900">↓</span> توان آماری کمتر</div></div>'},
 {"cues": ["حالت دوم: گمشدگی تصادفی به شرط متغیرهای ثبت‌شده، یا ام‌اِی‌آر.",
           "مثلاً بیماران جوان‌تر بیشتر در پیگیری غیبت دارند، و سنشان را ثبت کرده‌ایم.",
           "اینجا حذف موارد ناقص می‌تواند نتیجه را منحرف کند.",
           "راه‌حل معمول، جایگزینی چندگانه است: چند نسخهٔ کامل از داده می‌سازیم و نتیجه‌ها را با هم ترکیب می‌کنیم."],
  "html": '<div class="k a" data-c="0">۲ · <span class="ltr">MAR</span></div><div class="h2 a" data-c="0" data-d="0.2">وابسته به <em>متغیرهای ثبت‌شده</em></div>'
          '<div class="a" data-c="1" style="margin-top:18px">' + grid(cols, 7, holes={(0,3),(1,3),(2,3)}, hole_c=1, hole_d=1.4, values=[[fa(a),None,None,None] for a in ages], hl_rows=(0,1,2), hl_c=1) + '</div>'
          '<div class="row a" data-c="2" style="justify-content:center"><div class="box" style="border-color:#e2735a">حذف این ردیف‌ها = از دست دادن جوان‌ترها ← <b style="color:#e2735a">سوگیری</b></div></div>'
          '<div class="row" style="justify-content:center;gap:14px;margin-top:22px;direction:ltr">'
          '<div class="box a" data-c="3" data-anim="pop" style="font-size:30px">داده ناقص</div><span class="arrow a" data-c="3" data-d="0.4">→</span>'
          + ''.join(f'<div class="a" data-c="3" data-d="{0.7+0.2*i}" data-anim="pop" style="width:46px;height:70px;border-radius:8px;background:#2f8f78;border:2px solid #f3c48f"></div>' for i in range(5)) +
          '<span class="arrow a" data-c="3" data-d="1.9">→</span><div class="box a" data-c="3" data-d="2.2" data-anim="pop" style="font-size:30px">نتیجهٔ ترکیبی</div></div>'},
 {"cues": ["حالت سوم: گمشدگی غیرتصادفی، یا ام‌اِن‌اِی‌آر.",
           "مثلاً بیمارانی که علائم شدیدتری دارند، پرسشنامهٔ علائم را پر نمی‌کنند.",
           "یعنی علت گم شدن داده، خودِ همان مقدار گمشده است.",
           "هیچ روشی این را کامل حل نمی‌کند؛ باید تحلیل حساسیت انجام دهید و محدودیت را صادقانه گزارش کنید."],
  "html": '<div class="k a" data-c="0">۳ · <span class="ltr">MNAR</span></div><div class="h2 a" data-c="0" data-d="0.2">وابسته به <em>خودِ مقدار گمشده</em></div>'
          '<div class="a" data-c="1" style="margin-top:18px">' + grid(["شدت علائم", "پرسشنامه"], 6, holes={(0,1),(1,1),(0,0),(1,0)}, hole_c=2, hole_d=0.2, cellw=260,
              values=[["بسیار شدید","✓"],["شدید","✓"],["متوسط","✓"],["متوسط","✓"],["خفیف","✓"],["خفیف","✓"]], qmarks={(0,0),(1,0)}) + '</div>'
          '<div class="row" style="justify-content:center;gap:24px;margin-top:20px">'
          '<div class="box a" data-c="3" data-anim="pop">تحلیل حساسیت</div>'
          '<div class="box a" data-c="3" data-d="0.6" data-anim="pop">گزارش محدودیت</div></div>'},
 {"cues": ["خلاصه: مقدار و الگوی داده‌های گمشده را گزارش کنید.",
           "فرضتان را صریح بنویسید، و روش را بر اساس همان فرض انتخاب کنید.",
           "این ویدیو را ذخیره کنید تا موقع نوشتن برنامهٔ تحلیل دمِ دستتان باشد."],
  "html": '<div class="k a" data-c="0">چک‌لیست قبل از تحلیل</div>'
          '<div class="li a" data-c="0" data-anim="right"><span class="tick">✓</span>مقدار و الگوی گمشدگی را گزارش کنید</div>'
          '<div class="li a" data-c="1" data-anim="right"><span class="tick">✓</span>فرض را صریح بنویسید: <span class="ltr">MCAR / MAR / MNAR</span></div>'
          '<div class="li a" data-c="1" data-d="1.2" data-anim="right"><span class="tick">✓</span>روش را بر اساس همان فرض انتخاب کنید</div>'
          '<div class="chip a" data-c="2" data-anim="pop">ذخیره کنید 📌</div>'
          '<div class="ref a" data-c="2" data-d="0.5"><span class="ltr">Sterne et al. BMJ 2009;338:b2393</span></div>'},
]

# ---------------------------------------------------------------- Reel 2: reviewer response (our ML manuscript in revision)
steps = ["ارسال", "داوری", "اصلاح", "تصمیم"]
tl = '<div class="row a" data-c="0" data-d="0.8" style="justify-content:space-between;margin-top:50px">'
for i, st in enumerate(steps):
    cur = i == 2
    tl += (f'<div class="a" data-c="{1 if cur else 0}" data-d="{0 if cur else 0.9+0.3*i}" data-anim="{"pulse" if cur else "pop"}" '
           f'style="width:180px;height:180px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900;'
           f'{"background:#f3c48f;color:#0f3d34" if cur else "border:4px solid #7fa79b;color:#cfd8d4"}">{st}</div>')
    if i < 3: tl += '<span class="arrow a" data-c="0" data-d="%.1f">←</span>' % (1.0+0.3*i)
tl += '</div>'
letter = ('<div class="a" data-c="0" data-anim="pop" style="align-self:center;width:640px;background:#f7f6f2;border-radius:20px;padding:40px;margin-top:30px">'
          '<div class="a" data-c="0" data-d="0.6" data-anim="fade" style="background:rgba(243,196,143,.55);border:3px solid #9a5212;border-radius:12px;padding:18px">'
          + ''.join(f'<div style="height:18px;background:#9a5212;opacity:.55;border-radius:9px;margin:10px 0;width:{w}%"></div>' for w in (90, 100, 70)) +
          '</div>' + ''.join(f'<div style="height:18px;background:#b9c2bf;border-radius:9px;margin:22px 0;width:{w}%"></div>' for w in (100, 95, 100, 80, 100, 60)) + '</div>'
          '<div class="tag a" data-c="0" data-d="1.2" style="align-self:center;margin-top:26px">تشکر + خلاصهٔ تغییرات اصلی</div>')
def qcard(n, lab, txt, c):
    return (f'<div class="card a" data-c="{c}" data-anim="right" style="margin-top:22px;display:flex;gap:24px;align-items:center">'
            f'<span class="tick" style="background:#17695a;color:#fff">{fa(n)}</span><div><div class="lab">{lab}</div><div class="ltr" style="font-size:32px;line-height:1.4;text-align:left">{txt}</div></div></div>')
scale = ('<svg width="760" height="420" viewBox="0 0 760 420" style="align-self:center;margin-top:20px">'
         '<polygon points="380,120 340,400 420,400" fill="#7fa79b"/>'
         '<g class="a" data-c="0" data-d="1.0" data-anim="tilt" data-deg="-12" data-dur="1.2" style="transform-origin:380px 120px;transform-box:view-box">'
         '<rect x="70" y="112" width="620" height="14" rx="7" fill="#f3c48f"/>'
         '<line x1="110" y1="120" x2="110" y2="220" stroke="#f3c48f" stroke-width="4"/><line x1="650" y1="120" x2="650" y2="220" stroke="#f3c48f" stroke-width="4"/>'
         '<rect x="20" y="220" width="180" height="90" rx="16" fill="#f7f6f2"/><text x="110" y="276" text-anchor="middle" font-size="36" font-weight="900" fill="#0f3d34" font-family="Vazirmatn">شواهد</text>'
         '<rect x="560" y="220" width="180" height="90" rx="16" fill="rgba(255,255,255,.15)"/><text x="650" y="276" text-anchor="middle" font-size="36" font-weight="900" fill="#cfd8d4" font-family="Vazirmatn">احساس</text>'
         '</g></svg>')
R2 = [
 {"cues": ["مقالهٔ خودمان دربارهٔ پیش‌بینی پیامد عملکردی با یادگیری ماشین، الان در مرحلهٔ اصلاح است.",
           "یعنی این روزها ما هم با نامهٔ داورها سر و کار داریم.",
           "این ساختاری است که برای نوشتن نامهٔ پاسخ به داوران استفاده می‌کنیم."],
  "html": '<div class="k a" data-c="0">از کارهای خودمان</div>'
          '<div class="h2 a" data-c="0" data-d="0.2">مقالهٔ یادگیری ماشینِ ما <em>در حال اصلاح</em> است</div>' + tl +
          '<div class="p a" data-c="2" style="text-align:center">ساختار نامهٔ پاسخ ما در ۳ قدم 👇</div>'},
 {"cues": ["قدم اول: از داورها تشکر کنید و در یک پاراگراف کوتاه، تغییرات اصلی را خلاصه کنید.",
           "داور با خواندن همین پاراگراف می‌فهمد که حرفش شنیده شده است."],
  "html": '<div class="k a" data-c="0">قدم ۱</div><div class="h2 a" data-c="0" data-d="0.2">تشکر، بعد <em>خلاصه</em></div>' + letter},
 {"cues": ["قدم دوم: برای هر کامنت، سه بخش بنویسید.",
           "اول، عین کامنت داور را نقل کنید.",
           "دوم، پاسخ روشن و مؤدبانه بدهید.",
           "سوم، دقیقاً بگویید کجای متن عوض شده: شمارهٔ جدول، صفحه و خط."],
  "html": '<div class="k a" data-c="0">قدم ۲ · برای هر کامنت</div><div class="h2 a" data-c="0" data-d="0.2">نقل‌قول ← پاسخ ← <em>محل تغییر</em></div>'
          + qcard(1, "نقل‌قول کامنت", "Reviewer 2.3: “Please report effect sizes.”", 1)
          + qcard(2, "پاسخ", "We agree. We now report Cohen’s d with 95% CIs.", 2)
          + qcard(3, "محل تغییر", "Table 2; Results, page 9, lines 210–215.", 3)
          + '<div class="ref a" data-c="1" data-d="0.8" style="text-align:center">مثال فرضی است</div>'},
 {"cues": ["قدم سوم: اگر با داور موافق نیستید، با شواهد جواب بدهید، نه با احساس.",
           "یک منبع معتبر بیاورید یا یک تحلیل تکمیلی نشان دهید، و لحن را همیشه محترمانه نگه دارید."],
  "html": '<div class="k a" data-c="0">قدم ۳</div><div class="h2 a" data-c="0" data-d="0.2">مخالفت با <em>شواهد</em>، نه احساس</div>' + scale +
          '<div class="row" style="justify-content:center;gap:22px;margin-top:10px"><div class="box a" data-c="1" data-anim="pop">📚 منبع معتبر</div><div class="box a" data-c="1" data-d="0.5" data-anim="pop">📊 تحلیل تکمیلی</div><div class="box a" data-c="1" data-d="1.0" data-anim="pop">🤝 لحن محترمانه</div></div>'},
 {"cues": ["اگر نتیجهٔ داوری مقاله‌تان «اصلاحات عمده» بوده، در بی‌اندپی کمکتان می‌کنیم.",
           "نامهٔ پاسخ نکته‌به‌نکته، تحلیل‌های درخواستی داورها، و اصلاح متن با ترک‌چنجز.",
           "قیمت از ۲۰۰ دلار شروع می‌شود و بررسی اولیه رایگان است. لینک در بیو."],
  "html": '<div class="k a" data-c="0">خدمت پاسخ به داوران</div><div class="h2 a" data-c="0" data-d="0.2">«اصلاحات عمده» گرفتید؟</div>'
          '<div class="li a" data-c="1" data-anim="right"><span class="tick">✓</span>نامهٔ پاسخ نکته‌به‌نکته</div>'
          '<div class="li a" data-c="1" data-d="1.2" data-anim="right"><span class="tick">✓</span>تحلیل‌های درخواستی داورها</div>'
          '<div class="li a" data-c="1" data-d="2.4" data-anim="right"><span class="tick">✓</span>اصلاح متن با <span class="ltr">Track Changes</span></div>'
          '<div class="row a" data-c="2" style="gap:20px;margin-top:26px"><span style="font-size:40px;font-weight:700">از</span><span class="big" data-c="2" data-anim="count" data-to="200" data-dur="1.2">۰</span><span style="font-size:60px;font-weight:900" class="gold">$</span></div>'
          '<div class="chip a" data-c="2" data-d="1.4" data-anim="pop">بررسی اولیه رایگان · لینک در بیو</div>'},
]

# ---------------------------------------------------------------- Reel 3: p > .05 (methodological review)
VX = lambda v: 60 + (v + 6) * 52
def axis(c=0, d=0.0, h=300, ticks=(-5, 0, 5)):
    s = f'<line class="a" data-c="{c}" data-d="{d}" data-anim="draw" data-dur="1.0" x1="{VX(-6)}" y1="{h-60}" x2="{VX(9)}" y2="{h-60}" stroke="#7fa79b" stroke-width="3"/>'
    for v in ticks:
        s += f'<text class="a" data-c="{c}" data-d="{d+0.5}" data-anim="fade" x="{VX(v)}" y="{h-20}" text-anchor="middle" font-size="30" fill="#cfd8d4" font-family="Vazirmatn">{fa(v) if v>=0 else fa(-v)+"−"}</text>'
    return s
def vline(v, col, lab, c, d=0.0, h=300, dash="10 10", anchor="middle"):
    return (f'<line class="a" data-c="{c}" data-d="{d}" data-anim="draw" x1="{VX(v)}" y1="34" x2="{VX(v)}" y2="{h-60}" stroke="{col}" stroke-width="4" stroke-dasharray="{dash}"/>'
            f'<text class="a" data-c="{c}" data-d="{d+0.3}" data-anim="fade" x="{VX(v)}" y="22" text-anchor="{anchor}" font-size="28" fill="{col}" font-weight="700" font-family="Vazirmatn">{lab}</text>')
def ci(lo, hi, y, c, d=0.0, col="#f3c48f", lab=None, labc=None):
    m = (lo + hi) / 2
    s = (f'<rect class="a" data-c="{c}" data-d="{d}" data-anim="barx" data-dur="1.0" x="{VX(lo)}" y="{y-9}" width="{VX(hi)-VX(lo)}" height="18" rx="9" fill="{col}"/>'
         f'<circle class="a" data-c="{c}" data-d="{d+0.6}" data-anim="pop" cx="{VX(m)}" cy="{y}" r="20" fill="#fff"/>')
    return s
chart1 = ('<svg width="920" height="330" viewBox="0 0 900 320" style="align-self:center;margin-top:30px">'
          + axis(0, 0.2) + vline(0, "#ffffff", "بی‌اثر = ۰", 0, 0.6, anchor="end") + vline(5, "#f3c48f", "حداقل تفاوت مهم = ۵", 3, anchor="start")
          + ci(-0.5, 6.5, 150, 2) + '</svg>')
rows3 = [(-1.5, 2.0, "تفاوت مهمی نیست", "#9fd3b8", 1), (-0.5, 6.5, "نامشخص", "#f3c48f", 2), (5.5, 8.5, "اثر مهم بالینی", "#e9a07c", 3)]
chart2 = ('<svg width="900" height="520" viewBox="0 0 900 520" style="align-self:center;margin-top:20px">'
          f'<rect class="a" data-c="1" data-anim="fade" x="{VX(-5)}" y="30" width="{VX(5)-VX(-5)}" height="410" fill="rgba(159,211,184,.13)"/>'
          + axis(0, 0.0, 500) + vline(0, "#ffffff", "۰", 0, 0.3, 500) + vline(5, "#f3c48f", "+۵", 0, 0.5, 500) + vline(-5, "#f3c48f", "۵−", 0, 0.5, 500)
          + ''.join(ci(lo, hi, 110 + 120 * i, c, 0.2, col) for i, (lo, hi, lab, col, c) in enumerate(rows3))
          + '</svg>'
          + '<div class="row" style="justify-content:space-around;margin-top:10px">'
          + ''.join(f'<div class="tag a" data-c="{c}" data-d="1.2" style="border-color:{col};color:{col}">{lab}</div>' for (lo, hi, lab, col, c) in rows3) + '</div>')
venn = ('<svg width="760" height="420" viewBox="0 0 760 420" style="align-self:center;margin-top:20px">'
        '<circle class="a" data-c="0" data-d="0.3" data-anim="pop" cx="270" cy="210" r="190" fill="rgba(47,143,120,.55)" stroke="#9fd3b8" stroke-width="4"/>'
        '<circle class="a" data-c="0" data-d="0.8" data-anim="pop" cx="490" cy="210" r="190" fill="rgba(243,196,143,.35)" stroke="#f3c48f" stroke-width="4"/>'
        '<text class="a" data-c="0" data-d="0.6" data-anim="fade" x="200" y="200" text-anchor="middle" font-size="34" font-weight="900" fill="#fff" font-family="Vazirmatn">معناداری</text>'
        '<text class="a" data-c="0" data-d="0.6" data-anim="fade" x="200" y="245" text-anchor="middle" font-size="34" font-weight="900" fill="#fff" font-family="Vazirmatn">آماری</text>'
        '<text class="a" data-c="0" data-d="1.1" data-anim="fade" x="560" y="200" text-anchor="middle" font-size="34" font-weight="900" fill="#fff" font-family="Vazirmatn">معناداری</text>'
        '<text class="a" data-c="0" data-d="1.1" data-anim="fade" x="560" y="245" text-anchor="middle" font-size="34" font-weight="900" fill="#fff" font-family="Vazirmatn">بالینی</text>'
        '</svg>')
R3 = [
 {"cues": ["خیلی‌ها فکر می‌کنند اگر پی‌ولیو بزرگ‌تر از ۰٫۰۵ شد، یعنی مداخله هیچ اثری نداشته.",
           "این برداشت درست نیست، و می‌تواند نتیجهٔ یک مقاله را کاملاً اشتباه جلوه دهد."],
  "html": '<div class="k a" data-c="0">افسانه یا واقعیت؟</div>'
          '<div class="big a" data-c="0" data-d="0.3" data-anim="pop" style="text-align:center"><span class="ltr">p &gt; 0.05</span></div>'
          '<div class="h a" data-c="0" data-d="1.0" style="text-align:center">= «بی‌اثر»؟</div>'
          '<div style="position:relative;height:200px"><div class="stamp a" data-c="1" data-anim="pop" style="left:260px;top:30px">نادرست</div></div>'},
 {"cues": ["فرق معناداری آماری و معناداری بالینی، موضوع مرور روش‌شناختی ماست.",
           "این مرور، کارآزمایی‌های مداخلات دیجیتال برای افسردگی نوجوانان را بررسی می‌کند و الان در حال داوری است."],
  "html": '<div class="k a" data-c="0">از کارهای خودمان</div><div class="h2 a" data-c="0" data-d="0.2">دو سؤال <em>متفاوت</em></div>' + venn +
          '<div class="card a" data-c="1" data-anim="up" style="margin-top:20px"><div class="lab">مرور روش‌شناختی ما · در حال داوری</div>مداخلات دیجیتال برای افسردگی نوجوانان</div>'},
 {"cues": ["بیایید با یک مثال فرضی ببینیم.",
           "فرض کنید تفاوت میانگین دو گروه ۳ نمره است، و پی‌ولیو حدود ۰٫۰۹.",
           "فاصلهٔ اطمینان ۹۵ درصد از منفی ۰٫۵ تا ۶٫۵ است.",
           "این بازه هم صفر را در بر می‌گیرد، یعنی «بی‌اثر»، و هم عدد ۵ را، یعنی حداقل تفاوت مهم بالینی.",
           "پس نتیجه «نامشخص» است، نه «بی‌اثر»."],
  "html": '<div class="k a" data-c="0">مثال فرضی</div><div class="h2 a" data-c="1">تفاوت میانگین = <em>۳</em> · <span class="ltr">p ≈ 0.09</span></div>' + chart1 +
          '<div class="row a" data-c="2" data-d="0.8" style="justify-content:center;font-size:38px"><span class="ltr">95% CI: −0.5 to 6.5</span></div>'
          '<div class="chip a" data-c="4" data-anim="pop" style="align-self:center;font-size:46px">نتیجه: نامشخص</div>'},
 {"cues": ["حالا سه حالت را کنار هم ببینید.",
           "اگر کل بازه بین منفی ۵ و مثبت ۵ بماند، می‌توان گفت تفاوت مهم بالینی وجود ندارد؛ این همان منطق آزمون هم‌ارزی است.",
           "اگر بازه پهن باشد و از خط‌ها رد شود، نتیجه نامشخص است.",
           "و اگر کل بازه بالای ۵ باشد، اثر از نظر بالینی هم مهم است."],
  "html": '<div class="k a" data-c="0">سه حالت · اعداد فرضی</div><div class="h2 a" data-c="0" data-d="0.2">به <em>بازه</em> نگاه کنید، نه فقط به <span class="ltr">p</span></div>' + chart2},
 {"cues": ["پس در مقاله ننویسید «اثری نداشت».",
           "بنویسید: «شواهد روشنی از تفاوت پیدا نشد» و فاصلهٔ اطمینان را کنارش گزارش کنید.",
           "اگر می‌خواهید نشان دهید تفاوت مهمی وجود ندارد، از ابتدا آزمون هم‌ارزی طراحی کنید.",
           "منبع: آلتمن و بلند، بی‌ام‌جی، ۱۹۹۵. این ویدیو را ذخیره کنید و برای همکارتان بفرستید."],
  "html": '<div class="k a" data-c="0">در مقاله این‌طور بنویسید</div>'
          '<div class="box a" data-c="0" data-anim="right" style="border-color:#e2735a;font-size:40px"><span style="color:#e2735a;font-weight:900">✗</span> «مداخله اثری نداشت.»</div>'
          '<div class="box a" data-c="1" data-anim="right" style="margin-top:22px;font-size:40px"><span class="gold" style="font-weight:900">✓</span> «شواهد روشنی از تفاوت پیدا نشد» + <span class="ltr">95% CI</span></div>'
          '<div class="box a" data-c="2" data-anim="right" style="margin-top:22px;font-size:40px"><span class="gold" style="font-weight:900">✓</span> برای «تفاوتی نیست» ← آزمون هم‌ارزی از ابتدا</div>'
          '<div class="chip a" data-c="3" data-anim="pop">ذخیره کنید 📌 · برای همکارتان بفرستید</div>'
          '<div class="ref a" data-c="3" data-d="0.4"><span class="ltr">Altman &amp; Bland. BMJ 1995;311:485</span></div>'},
]

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "r1"
    prev = "--preview" in sys.argv
    jobs = {"r1": ("2026-11-28_missingdata_reel_fa", R1, 4.5), "r2": ("2026-11-30_reviewerresponse_reel_fa", R2, 7.0), "r3": ("2026-12-02_nonsignificant_reel_fa", R3, 4.0)}
    for key in which.split(","):
        name, sc, cov = jobs[key]
        if prev:
            from reel2 import build
            _, total, subs = build(sc, "fa")
            ts = [round(s[0] + 2.2, 1) for s in subs]
            outs, total, subs = render(name, sc, OUT, HTMLD, lang="fa", frames_only=ts)
            print(total); print("\n".join(outs))
        else:
            mp4, total, subs = render(name, sc, OUT, HTMLD, lang="fa", cover_t=cov)
            print(mp4, total)
