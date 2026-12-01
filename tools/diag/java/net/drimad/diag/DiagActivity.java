package net.drimad.diag;
import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.widget.*;
import java.io.*;
import java.nio.file.Files;
public class DiagActivity extends Activity {
  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    File f = new File(getFilesDir(), "crash.txt");
    if (!f.exists()) {
      Intent i = new Intent(this, com.google.androidbrowserhelper.trusted.LauncherActivity.class);
      i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
      startActivity(i);
      finish();
      return;
    }
    String txt;
    try { txt = new String(Files.readAllBytes(f.toPath())); } catch (IOException e) { txt = e.toString(); }
    final String report = txt;
    LinearLayout l = new LinearLayout(this); l.setOrientation(LinearLayout.VERTICAL); l.setPadding(32, 96, 32, 32);
    Button share = new Button(this); share.setText("مشاركة التقرير");
    share.setOnClickListener(v -> { Intent s = new Intent(Intent.ACTION_SEND); s.setType("text/plain"); s.putExtra(Intent.EXTRA_TEXT, report); startActivity(Intent.createChooser(s, "مشاركة")); });
    Button again = new Button(this); again.setText("مسح التقرير");
    again.setOnClickListener(v -> { f.delete(); finish(); });
    TextView tv = new TextView(this); tv.setText(report); tv.setTextIsSelectable(true); tv.setTextSize(11);
    ScrollView sv = new ScrollView(this); sv.addView(tv);
    l.addView(share); l.addView(again); l.addView(sv);
    setContentView(l);
  }
}
