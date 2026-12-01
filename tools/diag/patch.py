import re, pathlib, shutil
b = pathlib.Path('build/naseebi/app')
shutil.copytree('tools/diag/java', b / 'src/main/java', dirs_exist_ok=True)
g = (b / 'build.gradle').read_text().replace('applicationId "com.naseebi.app"', 'applicationId "net.drimad.diag"')
(b / 'build.gradle').write_text(g)
m = (b / 'src/main/AndroidManifest.xml').read_text()
m = m.replace('<application', '<application android:name="net.drimad.diag.DiagApp"', 1)
m = m.replace('''<intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>''', '')
m = m.replace('<activity android:name="com.google.androidbrowserhelper.trusted.FocusActivity" />',
  '<activity android:name="com.google.androidbrowserhelper.trusted.FocusActivity" />\n<activity android:name="net.drimad.diag.DiagActivity" android:exported="true" android:theme="@android:style/Theme.Material.Light"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>')
assert 'DiagActivity' in m and 'DiagApp' in m
(b / 'src/main/AndroidManifest.xml').write_text(m)
s = b / 'src/main/res/values/strings.xml'
s.write_text(s.read_text().replace('>نصيبي<', '>تشخيص<'))
