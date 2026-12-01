#!/usr/bin/env python3
"""يبني حزمة المتجر لكل تطبيق: الأيقونة، الصورة الترويجية، اللقطات، النصوص، وصفحات الخصوصية والشروط وحذف الحساب."""
import json, shutil, glob, sys, html
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from apps_data import APPS

ROOT = Path(__file__).resolve().parent.parent
PS = Path('/home/claude/ps')
LEGAL = 'https://apps.murshiduk.com'
CONTACT = 'imad982@gmail.com'
DEV = 'البروفيسور عماد محمد فرحان الدليمي'

DATA = {
 'name': ('الاسم', 'Name', 'المعلومات الشخصية ← الاسم'),
 'email': ('البريد الإلكتروني', 'Email address', 'المعلومات الشخصية ← عنوان البريد الإلكتروني'),
 'userid': ('معرّف الحساب', 'Account ID', 'المعلومات الشخصية ← معرّفات المستخدم'),
 'phone': ('رقم الهاتف للتواصل بشأن الطلبات', 'Phone number', 'المعلومات الشخصية ← رقم الهاتف'),
 'address': ('عنوان التوصيل', 'Delivery address', 'المعلومات الشخصية ← العنوان'),
 'photos': ('الصور التي ترفعها بنفسك', 'Photos you upload', 'الصور والفيديوهات ← الصور'),
 'ugc': ('المحتوى الذي تنشره (الحكايات والتعليقات)', 'Content you publish', 'نشاط التطبيق ← محتوى آخر من إنشاء المستخدم'),
 'location': ('الموقع التقريبي (المدينة) بعد موافقتك، لإحصاءات جغرافية عامة', 'Approximate location (with permission)', 'الموقع ← الموقع التقريبي'),
 'purchase': ('سجل الطلبات أو الاشتراكات', 'Order or subscription history', 'المعلومات المالية ← سجل الشراء'),
 'files': ('الملفات والمستندات التي ترفعها', 'Files you upload', 'الملفات والمستندات'),
 'deviceid': ('معرّف عشوائي للجهاز يُنشأ لربط رمز الاشتراك بجهاز واحد', 'Random device identifier for subscription codes', 'معرّفات الجهاز أو المعرّفات الأخرى'),
 'ugc_optional_contact': ('نص البلاغات والأسئلة التي ترسلها، والاسم ورقم الهاتف إن اخترت كتابتهما', 'Reports and questions you send, and optional name/phone', 'نشاط التطبيق ← محتوى من إنشاء المستخدم، والمعلومات الشخصية (اختيارية)'),
}
HOSTING = {
 'ajdad': 'خدمة Firebase من Google', 'rafdates': 'خدمة Firebase من Google', 'ustadh': 'منصة Cloudflare',
 'allawh': 'خدمة Supabase', 'tarbawi': 'جداول Google الخاصة بالمدرسة',
}

def square_icon(src, dst, bg):
    im = Image.open(src).convert('RGBA').resize((512, 512), Image.LANCZOS)
    px = im.getpixel((256, 6))
    fill = px[:3] if px[3] > 200 else tuple(int(bg[i:i + 2], 16) for i in (1, 3, 5))
    base = Image.new('RGBA', (512, 512), fill + (255,))
    base.alpha_composite(im)
    base.convert('RGB').save(dst)

def feature(slug, a, icon, dst):
    from playwright.sync_api import sync_playwright
    fonts = 'file:///home/claude/family/www/fonts'
    page = f'''<html dir="rtl"><head><style>
@font-face{{font-family:T;src:url('{fonts}/tajawal-800.woff2')}}@font-face{{font-family:M;src:url('{fonts}/tajawal-500.woff2')}}
body{{margin:0;width:1024px;height:500px;overflow:hidden;font-family:T;color:#fff;position:relative;background:linear-gradient(135deg,{a['themeColor']} 0%,#0b0f1a 140%)}}
.p{{position:absolute;inset:0;background-image:radial-gradient(circle at 20px 20px,rgba(255,255,255,.07) 2px,transparent 2.5px);background-size:40px 40px}}
img{{position:absolute;left:80px;top:100px;width:300px;height:300px;border-radius:64px;box-shadow:0 20px 50px rgba(0,0,0,.4)}}
.t{{position:absolute;right:70px;top:0;bottom:0;width:540px;display:flex;flex-direction:column;justify-content:center}}
h1{{font-size:{86 if len(a['shortName'])<10 else 64}px;margin:0;line-height:1.15}}
p{{font-family:M;font-size:32px;margin:18px 0 0;color:#f3d48a;line-height:1.45}}
.bar{{position:absolute;bottom:0;left:0;right:0;height:12px;background:#c9962b}}</style></head><body><div class="p"></div>
<img src="file://{icon}"><div class="t"><h1>{html.escape(a['title_ar'].split(' - ')[0])}</h1><p>{html.escape(a['slogan_ar'])}</p></div><div class="bar"></div></body></html>'''
    Path('/tmp/fg.html').write_text(page, encoding='utf8')
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1024, 'height': 500})
        pg.goto('file:///tmp/fg.html'); pg.wait_for_timeout(400); pg.screenshot(path=str(dst)); b.close()

def legal_pages(slug, a):
    d = ROOT / 'docs' / slug
    d.mkdir(parents=True, exist_ok=True)
    name = a['title_ar'].split(' - ')[0]
    css = '<link rel="stylesheet" href="../style.css">'
    if a['data']:
        items = ''.join(f'<li>{DATA[k][0]}</li>' for k in a['data'])
        collected = f'<p>يجمع التطبيق ما يلزم لتشغيله فقط:</p><ul>{items}</ul><p>تُحفظ هذه البيانات في {HOSTING.get(slug, "خوادم آمنة")}، وتنتقل مشفّرة، ولا تُستعمل إلا لتشغيل خدمات التطبيق.</p>'
        en_c = ', '.join(DATA[k][1] for k in a['data'])
    else:
        collected = '<p>لا يجمع التطبيق أي بيانات شخصية، ولا يملك خادمًا يرسل إليه بياناتك. كل ما تدخله (التقدّم، والإعدادات، والإجابات) يُحفظ على جهازك فقط، وتستطيع مسحه بحذف بيانات التطبيق أو إلغاء تثبيته.</p>'
        en_c = 'none (all data stays on your device)'
    if a['account']:
        delete = (f'<p>تستطيع حذف حسابك وبياناتك {"من داخل التطبيق، من صفحة الحساب ← «حذف حسابي»، أو " if a["deletion_in_app"] else ""}'
                  f'بمراسلتنا من البريد المرتبط بحسابك على <a href="mailto:{CONTACT}">{CONTACT}</a> بعنوان «حذف حساب {name}»، ويُنفَّذ الطلب خلال ٧ أيام. '
                  'يُحذف الحساب وكل ما يرتبط به نهائيًّا، ولا نحتفظ بنسخة منه.</p>')
    elif a['data']:
        delete = f'<p>لا يحتاج التطبيق إلى حساب. لطلب حذف أي بيانات أرسلتها، راسلنا على <a href="mailto:{CONTACT}">{CONTACT}</a> وسنحذفها خلال ٧ أيام.</p>'
    else:
        delete = '<p>لا يوجد حساب ولا بيانات على خوادمنا. لحذف بياناتك المحفوظة على جهازك: إعدادات الهاتف ← التطبيقات ← التطبيق ← التخزين ← مسح البيانات، أو احذف التطبيق.</p>'
    head = lambda t: f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} — {name}</title>{css}</head><body><main>'
    foot = f'<p class="nav"><a href="privacy.html">سياسة الخصوصية</a> · <a href="terms.html">شروط الاستخدام</a> · <a href="delete-account.html">حذف الحساب والبيانات</a></p></main></body></html>'
    (d / 'privacy.html').write_text(head('سياسة الخصوصية') + f'''
<h1>سياسة الخصوصية لتطبيق «{name}»</h1><p class="muted">آخر تحديث: ١ كانون الأول ٢٠٢٦ · المطوّر: {DEV}</p>
<h2>البيانات التي نجمعها</h2>{collected}
<h2>المشاركة مع الآخرين</h2><p>لا نبيع بياناتك، ولا نشاركها مع أي جهة إعلانية أو تسويقية، ولا يعرض التطبيق إعلانات.</p>
<h2>الأذونات</h2><p>يفتح التطبيق منصته على الإنترنت داخل نافذة آمنة من متصفح كروم. لا يطلب الوصول إلى جهات الاتصال أو الكاميرا أو الملفات إلا حين تختار أنت رفع ملف أو صورة{"، ولا يطلب موقعك إلا بعد موافقتك" if "location" in a["data"] else ""}.</p>
<h2>حذف البيانات</h2>{delete}
<h2>الأطفال</h2><p>لا نجمع عن الأطفال أي بيانات تزيد على ما يلزم لتشغيل الخدمة، ويُستعمل التطبيق بإشراف الأهل لمن هم دون السن القانونية.</p>
<h2>التواصل</h2><p><a href="mailto:{CONTACT}">{CONTACT}</a></p>
<section class="en"><h2>Privacy Policy (English)</h2><p>{html.escape(a["title_en"])} is developed by Prof. Imad Mohammed Farhan Aldulaimi. Data collected: {html.escape(en_c)}. Data is used only to operate the app, is encrypted in transit, is never sold or shared for advertising, and the app shows no ads. Deletion: {"in the app (Account → Delete my account) or " if a["deletion_in_app"] else ""}email {CONTACT}; requests are handled within 7 days. Contact: {CONTACT}.</p></section>
''' + foot, encoding='utf8')
    (d / 'terms.html').write_text(head('شروط الاستخدام') + f'''
<h1>شروط استخدام تطبيق «{name}»</h1><p class="muted">آخر تحديث: ١ كانون الأول ٢٠٢٦</p>
<ol>
<li>باستعمالك التطبيق توافق على هذه الشروط وعلى <a href="privacy.html">سياسة الخصوصية</a>.</li>
<li>يُقدَّم التطبيق كما هو، ونسعى إلى دقة محتواه وتحديثه، والمعلومات فيه للاسترشاد{"، وتحقّق من الجهة الرسمية قبل أي إجراء" if slug in ("muamalaty", "ustadh") else ""}.</li>
<li>تتعهد بعدم نشر أي محتوى مسيء أو مخالف للقانون أو للآداب العامة، أو ينتهك حقوق الآخرين وخصوصيتهم، ولنا حذف أي محتوى مخالف وإيقاف الحساب المخالف.</li>
<li>أنت مسؤول عن المحتوى الذي تنشره وعن صحة البيانات التي تدخلها، وعن الحفاظ على سرية حسابك.</li>
<li>حقوق التطبيق وتصميمه ومحتواه محفوظة للمطوّر {DEV}، ولا يجوز نسخها أو إعادة نشرها دون إذن مكتوب.</li>
<li>الخدمات المدفوعة (إن وُجدت) تُفعَّل بعد تأكيد الدفع، وتوضَّح أسعارها داخل الخدمة نفسها قبل الشراء.</li>
<li>يحق لنا تعديل هذه الشروط، ويُعلن عن التعديل في هذه الصفحة.</li>
<li>للتواصل: <a href="mailto:{CONTACT}">{CONTACT}</a></li>
</ol>
<section class="en"><h2>Terms of Use (English)</h2><p>By using {html.escape(a["title_en"])} you agree to these terms and the privacy policy. The app is provided as is and its information is for guidance. Do not post offensive or unlawful content or violate others' rights; such content may be removed and accounts suspended. You are responsible for your content and account security. All rights reserved to the developer. Paid services, if any, are activated after payment confirmation with prices shown in the service. Terms may be updated on this page. Contact: {CONTACT}.</p></section>
''' + foot, encoding='utf8')
    (d / 'delete-account.html').write_text(head('حذف الحساب والبيانات') + f'''
<h1>حذف حسابك وبياناتك في «{name}»</h1>{delete}
<section class="en"><h2>Account and data deletion (English)</h2><p>{"No account or server-side data exists; clear the app's storage in Android settings or uninstall the app." if not a["data"] else ("Delete your account " + ("in the app (Account → Delete my account) or " if a["deletion_in_app"] else "") + f"by emailing {CONTACT} from your account's address. Your account and all related data are permanently deleted within 7 days; no copies are kept.")}</p></section>
''' + foot, encoding='utf8')

def listing(slug, a, n_shots):
    links = f'{LEGAL}/{slug}'
    ds = '\n'.join(f'  - {DATA[k][2]} (لوظائف التطبيق، ولا يُشارك)' for k in a['data']) or '  - لا شيء: اختر «لا يجمع التطبيق بيانات المستخدم».'
    return f'''# حزمة متجر Google Play: {a["title_ar"]}

## الإعدادات الأساسية
- **اسم الحزمة:** {a["package"]}
- **الرابط الذي يفتحه التطبيق:** https://{a["host"]}{a["startPath"]}
- **الفئة:** {a["category_ar"]} ({a["category"]})
- **مجاني / مدفوع:** مجاني
- **البريد:** {CONTACT}
- **الموقع:** https://{a["host"]}
- **سياسة الخصوصية:** {links}/privacy.html
- **شروط الاستخدام:** {links}/terms.html
- **رابط حذف الحساب:** {links}/delete-account.html

## العربية (اللغة الافتراضية ar)
**الاسم:** {a["title_ar"]}

**الوصف المختصر:** {a["short_ar"]}

**الوصف الكامل:**

{a["full_ar"]}

## English (en-US)
**Name:** {a["title_en"]}

**Short description:** {a["short_en"]}

**Full description:**

{a["full_en"]}

## الصور
- icon-512.png — الأيقونة 512×512
- feature-graphic.png — الصورة الترويجية 1024×500
- screenshots/ — {n_shots} لقطات هاتف 1080×1920

## نموذج «أمان البيانات» (Data safety)
- يجمع التطبيق بيانات؟ {"نعم" if a["data"] else "لا"}
- يشاركها مع أطراف ثالثة؟ لا
- مشفّرة أثناء النقل؟ نعم
- يمكن طلب حذفها؟ {"نعم، عبر رابط حذف الحساب" if a["data"] else "لا ينطبق"}
- البيانات المجموعة:
{ds}

## أسئلة أخرى في Play Console
- **الإعلانات:** لا يحتوي على إعلانات.
- **الوصول إلى التطبيق:** {a["reviewer"]}
- **الجمهور المستهدف:** {"١٣ سنة فأكثر" if slug in ("sinara", "allawh", "inbiq", "tarbawi") else "١٨ سنة فأكثر"}
- **تقييم المحتوى:** أجب «لا» عن العنف والمحتوى الجنسي والمقامرة والمخدرات{"؛ و«نعم» عن تفاعل المستخدمين أو مشاركتهم المحتوى" if "ugc" in a["data"] else ""}.
- **تطبيق حكومي؟** لا. **مالي/صحي؟** لا.
'''

def main(slugs):
    (ROOT / 'docs').mkdir(exist_ok=True)
    for slug in slugs:
        a = APPS[slug]
        app_dir = ROOT / 'apps' / slug
        st = ROOT / 'store' / slug
        (st / 'screenshots').mkdir(parents=True, exist_ok=True)
        app_dir.mkdir(parents=True, exist_ok=True)
        cfg = {k: a[k] for k in ('package', 'host', 'startPath', 'themeColor', 'bgColor', 'shortName')}
        (app_dir / 'app.json').write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding='utf8')
        square_icon(PS / slug / 'icon-raw.png', app_dir / 'icon-512.png', a['bgColor'])
        shutil.copy(app_dir / 'icon-512.png', st / 'icon-512.png')
        feature(slug, a, app_dir / 'icon-512.png', st / 'feature-graphic.png')
        shots = sorted(glob.glob(str(PS / slug / 'shot-*.png'))) or sorted(glob.glob(str(PS / slug / 'raw-*.png')))
        for old in (st / 'screenshots').glob('*.png'):
            old.unlink()
        for i, f in enumerate(shots[:8], 1):
            shutil.copy(f, st / 'screenshots' / f'{i}.png')
        (st / 'listing.md').write_text(listing(slug, a, len(shots[:8])), encoding='utf8')
        legal_pages(slug, a)
        print(slug, 'shots', len(shots[:8]))

if __name__ == '__main__':
    main(sys.argv[1:] or list(APPS))
