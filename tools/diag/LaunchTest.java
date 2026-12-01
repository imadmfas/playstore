package t;
import android.content.Intent;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.Robolectric;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.Shadows;
import org.robolectric.annotation.Config;
import org.robolectric.shadows.ShadowLooper;
import com.google.androidbrowserhelper.trusted.LauncherActivity;
import com.google.androidbrowserhelper.trusted.WebViewFallbackActivity;
@RunWith(RobolectricTestRunner.class)
@Config(sdk = 35)
public class LaunchTest {
  @Test public void launch() throws Exception {
    LauncherActivity a = Robolectric.buildActivity(LauncherActivity.class).setup().get();
    ShadowLooper.idleMainLooper();
    Intent next = Shadows.shadowOf(a).getNextStartedActivity();
    System.out.println("NEXT=" + next + " extras=" + (next == null ? null : next.getExtras()));
    if (next != null && next.getComponent() != null && next.getComponent().getClassName().endsWith("WebViewFallbackActivity")) {
      Robolectric.buildActivity(WebViewFallbackActivity.class, next).setup();
      System.out.println("FALLBACK OK");
    }
  }
}
