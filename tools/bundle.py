"""Build one zip with everything needed to publish all apps on Google Play."""
import shutil, sys, zipfile, markdown
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from apps_data import APPS

ROOT = Path(__file__).resolve().parent.parent
DL = Path('/home/claude/dl')
FAM = Path('/home/claude/family')
OUT = Path('/home/claude/out/حزمة-متجر-غوغل-بلاي')
CSS = '''body{font-family:"Segoe UI",Tahoma,Arial,sans-serif;direction:rtl;max-width:860px;margin:auto;padding:24px;line-height:1.9;color:#222;background:#fbf8f2}
h1{color:#14306b}h2{color:#7a1f1f;border-bottom:2px solid #c9a14a;padding-bottom:4px;margin-top:2em}h3{color:#14306b}
code{background:#eee;padding:1px 6px;border-radius:4px;direction:ltr;display:inline-block}a{color:#14306b}
.box{background:#fff;border:1px solid #e2d6b8;border-radius:12px;padding:12px 20px;margin:12px 0}
.warn{background:#fff4f0;border-color:#e6a28c}li{margin:4px 0}'''

def page(title, body_html):
    return f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body_html}</body></html>'

def md_page(md_text, title):
    return page(title, markdown.markdown(md_text, extensions=['extra']))

APPS_ORDER = [('basket', 'السلة العراقية', 'com.drimad.iraqibasket')] + [(k, a['shortName'], a['package']) for k, a in APPS.items()]

if OUT.parent.exists():
    shutil.rmtree(OUT.parent)
OUT.mkdir(parents=True)

entries = []
for i, (slug, name, pkg) in enumerate(APPS_ORDER, 1):
    d = OUT / f'{i:02d} {name}'
    (d / 'لقطات الشاشة').mkdir(parents=True)
    (d / 'للتجربة على الهاتف').mkdir()
    if slug == 'basket':
        st = FAM / 'store'
        aab, apk = DL / 'IraqiBasket-1.0.8.aab', DL / 'IraqiBasket-1.0.8.apk'
        shots = sorted(p for p in st.glob('*.png') if p.name[0].isdigit())
    else:
        st = ROOT / 'store' / slug
        aab, apk = DL / f'{slug}-1.0.4.aab', DL / f'{slug}-1.0.4.apk'
        shots = sorted((st / 'screenshots').glob('*.png'))
    shutil.copy(aab, d / f'{slug}.aab')
    shutil.copy(apk, d / 'للتجربة على الهاتف' / f'{slug}.apk')
    shutil.copy(st / 'icon-512.png', d / 'الأيقونة 512.png')
    shutil.copy(st / 'feature-graphic.png', d / 'الصورة الترويجية 1024x500.png')
    for j, s in enumerate(shots, 1):
        shutil.copy(s, d / 'لقطات الشاشة' / f'{j}.png')
    md = (st / 'listing.md').read_text(encoding='utf8')
    (d / 'بيانات الصفحة.md').write_text(md, encoding='utf8')
    (d / 'بيانات الصفحة.html').write_text(md_page(md, name), encoding='utf8')
    entries.append((d.name, name, pkg, slug, len(shots)))

keys = OUT / 'مفاتيح التوقيع (نسخة احتياطية)'
keys.mkdir()
shutil.copy(FAM / 'android/app/iraqibasket.jks.enc', keys / 'iraqibasket.jks.enc')
shutil.copy(ROOT / 'template/upload.jks.enc', keys / 'upload-9-apps.jks.enc')
(keys / 'اقرأني.txt').write_text('''هذان ملفا مفتاحَي الرفع، وهما مقفلان بكلمة المرور التي وضعتها أنت في أسرار GitHub (KEYSTORE_PASSWORD).
- iraqibasket.jks.enc : مفتاح «السلة العراقية».
- upload-9-apps.jks.enc : مفتاح التطبيقات التسعة الأخرى.
احفظهما مع كلمة المرور في مكان آمن خارج الحاسوب (قرص خارجي أو Google Drive خاص).
لا ترفعهما إلى Google Play ولا تشاركهما مع أحد؛ ملفات AAB في هذه الحزمة موقَّعة بهما مسبقًا.
إن ضاع المفتاح يمكن طلب استبداله من Google Play Console (App integrity ← Request upload key reset).
''', encoding='utf8')

app_items = ''.join(
    f'<li><b>{n}</b> — <code>{p}</code> — <a href="{folder}/بيانات الصفحة.html">بيانات الصفحة</a> ({c} لقطات)</li>'
    for folder, n, p, s, c in entries)

guide = f'''
<h1>حزمة رفع تطبيقاتك العشرة إلى Google Play</h1>
<p>كل ما يلزم لنشر التطبيقات موجود في هذه الحزمة. لكل تطبيق مجلد مرقّم، وفي كل مجلد:</p>
<ul>
<li><b>ملف ‎.aab</b>: الملف الذي يُرفع إلى المتجر، موقَّع وجاهز.</li>
<li><b>الأيقونة 512.png</b> و<b>الصورة الترويجية 1024x500.png</b>.</li>
<li><b>لقطات الشاشة</b>: صور هاتف بمقاس 1080×1920.</li>
<li><b>بيانات الصفحة.html</b>: الاسم والوصف المختصر والكامل بالعربية والإنجليزية، وروابط الخصوصية والشروط وحذف الحساب، وإجابات نموذج «أمان البيانات» وبقية أسئلة المتجر. انسخ منها والصق.</li>
<li><b>للتجربة على الهاتف</b>: ملف ‎.apk تثبّته على هاتفك لتجربة التطبيق قبل النشر (لا يُرفع إلى المتجر).</li>
</ul>

<h2>التطبيقات</h2>
<ol>{app_items}</ol>

<h2>أولًا: بعد موافقة غوغل على حسابك (مرة واحدة)</h2>
<ol>
<li>ادخل <a href="https://play.google.com/console">play.google.com/console</a> وأكمل التحقق من الهوية ورقم الهاتف إن طُلب منك.</li>
<li>في «إعدادات الحساب» تأكّد من البريد الظاهر للمستخدمين: imad982@gmail.com.</li>
</ol>

<h2>ثانيًا: خطوات كل تطبيق</h2>
<div class="box"><ol>
<li><b>Create app</b>: اكتب اسم التطبيق من «بيانات الصفحة»، واختر اللغة الافتراضية العربية، ونوعه App، ومجانيًّا، ووافق على الإقرارات.</li>
<li><b>Store listing</b> (صفحة المتجر الرئيسية): الصق الاسم والوصف المختصر والكامل بالعربية، ثم أضف ترجمة <b>English (United States)</b> والصق النص الإنجليزي. ارفع الأيقونة والصورة الترويجية ولقطات الشاشة. اختر الفئة واكتب البريد والموقع.</li>
<li><b>App content</b> (محتوى التطبيق): أكمل كل بند من «بيانات الصفحة»: سياسة الخصوصية، والإعلانات (لا)، والوصول إلى التطبيق، وتقييم المحتوى، والجمهور المستهدف، وأمان البيانات، ورابط حذف الحساب، والتطبيقات الحكومية والمالية والصحية (لا).</li>
<li><b>Testing ← Closed testing</b>: أنشئ مسارًا مغلقًا، وأضف المختبِرين (انظر «ثالثًا»)، ثم <b>Create new release</b> وارفع ملف ‎.aab من مجلد التطبيق. عند السؤال عن توقيع التطبيق اختر الإعداد الافتراضي <b>Use Google-generated key</b>.</li>
<li><b>مهم بعد أول رفع:</b> افتح <b>Test and release ← App integrity ← App signing</b> وانسخ قيمة <b>SHA-256 certificate fingerprint</b> من خانة «App signing key certificate»، وأرسلها لي. أضيفها إلى موقع التطبيق حتى يفتح دون شريط العنوان، وإلى Firebase للسلة العراقية حتى يعمل الدخول بجوجل في نسخة المتجر.</li>
<li>أرسل الإصدار للمراجعة (Send for review).</li>
</ol></div>

<h2>ثالثًا: شرط الـ12 مختبِرًا (للحسابات الشخصية الجديدة)</h2>
<ul>
<li>تشترط غوغل أن يشترك 12 مختبِرًا على الأقل في الاختبار المغلق، وأن يبقوا مشتركين 14 يومًا متصلة، قبل أن تطلب النشر العام.</li>
<li>أسهل طريقة: أنشئ مجموعة في <a href="https://groups.google.com">Google Groups</a> (مثلًا: murshiduk-testers)، وأضف إليها جيميلات الأقارب والطلبة والزملاء، ثم أضِف بريد المجموعة في خانة المختبِرين لكل تطبيق. مجموعة واحدة تكفي للتطبيقات العشرة.</li>
<li>بعد الرفع يعطيك Play Console رابط اشتراك (opt-in link) لكل تطبيق؛ أرسله إليهم عبر واتساب، فيضغط كل واحد «Become a tester» ثم يثبّت التطبيق من المتجر.</li>
<li>بعد 14 يومًا يظهر زر <b>Apply for production</b>؛ أجب عن أسئلته القصيرة عن الاختبار، ثم انشر.</li>
</ul>

<h2>رابعًا: مفاتيح التوقيع</h2>
<div class="box warn">مجلد «مفاتيح التوقيع» نسخة احتياطية مقفلة بكلمة المرور التي وضعتها أنت. احفظه في مكان آمن ولا ترفعه إلى المتجر ولا تشاركه. التفاصيل في الملف «اقرأني.txt» داخله.</div>

<h2>روابط الصفحات القانونية</h2>
<ul>
<li>التطبيقات التسعة: <code>https://apps.murshiduk.com/&lt;اسم-التطبيق&gt;/privacy.html</code> و<code>terms.html</code> و<code>delete-account.html</code> (الروابط الكاملة في «بيانات الصفحة» لكل تطبيق).</li>
<li>السلة العراقية: <code>https://salla.murshiduk.com/privacy.html</code> و<code>terms.html</code> و<code>delete-account.html</code>.</li>
</ul>
'''
(OUT / 'ابدأ من هنا.html').write_text(page('دليل الرفع إلى Google Play', guide), encoding='utf8')

zp = OUT.parent / 'GooglePlay-Kit-10-apps.zip'
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(OUT.rglob('*')):
        if f.is_file():
            z.write(f, f.relative_to(OUT.parent))
print(zp, zp.stat().st_size // 1024, 'KB')
