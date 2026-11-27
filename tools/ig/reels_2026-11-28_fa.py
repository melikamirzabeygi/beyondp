import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import render

OUT = "/home/claude/beyondp/ig/reels"
HTMLD = "/tmp/claude-0/-home-claude-beyondp/032ea075-94c6-57cf-a8a0-d5a855e298df/scratchpad/gen/html"
os.makedirs(OUT, exist_ok=True); os.makedirs(HTMLD, exist_ok=True)

# Scene times follow the Persian voiceover (vo_missingdata_fa.mp3, delayed 0.5 s).
o = 0.5
r1fa = [
 (0, 9.5+o, '<div class="k a" data-t="0.1">از کارهای خودمان · رجیستری آراس</div>'
            '<div class="h a" data-t="0.4">۳ مرکز<br>حدود ۷۰۰ بیمار</div>'
            '<div class="p a" data-t="4.5">قبل از هر مدلی، یک سؤال می‌پرسیم:</div>'),
 (9.5+o, 15.08+o, '<div class="h a" data-t="0.1"><em>چرا</em> داده گم شده؟</div>'
                  '<div class="p a" data-t="1.8">جواب این سؤال، روش تحلیل را تعیین می‌کند.</div>'),
 (15.08+o, 27.8+o, '<div class="k a" data-t="0.1">۱ · <span class="ltr">MCAR</span></div><div class="h2 a" data-t="0.2">گمشدگی کاملاً تصادفی</div>'
                   '<div class="card a" data-t="2.0"><div class="lab">مثال</div>نمونهٔ خون در راه گم شده.<br><b>نتیجه: تحلیل موارد کامل سوگیری ندارد؛ فقط توان آماری کم می‌شود.</b></div>'),
 (27.8+o, 42.84+o, '<div class="k a" data-t="0.1">۲ · <span class="ltr">MAR</span></div><div class="h2 a" data-t="0.2">وابسته به متغیرهای ثبت‌شده</div>'
                   '<div class="card a" data-t="5.0"><div class="lab">مثال</div>بیماران جوان‌تر در پیگیری غیبت دارند و سن ثبت شده است.<br><b>راه‌حل: جایگزینی چندگانه با همین متغیرها.</b></div>'),
 (42.84+o, 57.8+o, '<div class="k a" data-t="0.1">۳ · <span class="ltr">MNAR</span></div><div class="h2 a" data-t="0.2">وابسته به خودِ مقدار گمشده</div>'
                   '<div class="card a" data-t="5.0"><div class="lab">مثال</div>بدحال‌ترین بیماران پرسشنامهٔ علائم را پر نمی‌کنند.<br><b>نکته: هیچ روشی کامل حلش نمی‌کند؛ تحلیل حساسیت لازم است.</b></div>'),
 (57.8+o, 67.5, '<div class="k a" data-t="0.1">قانون</div><div class="h2 a" data-t="0.2">قبل از جایگزینی داده، <em>فرضتان</em> را بنویسید.</div>'
                '<div class="chip a" data-t="5.3">ذخیره کنید 📌</div>'
                '<div class="ref a" data-t="5.6"><span class="ltr">Sterne et al. BMJ 2009;338:b2393</span></div>'),
]

if __name__ == "__main__":
    print(render("2026-11-28_missingdata_reel_fa_silent", r1fa, 67.5, OUT, HTMLD, 5.0, lang="fa", audio=False))
