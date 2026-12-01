package t;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.Robolectric;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.annotation.Config;
import com.google.androidbrowserhelper.trusted.LauncherActivity;
@RunWith(RobolectricTestRunner.class)
@Config(sdk = 35)
public class LaunchTest {
  @Test public void launch() {
    Robolectric.buildActivity(LauncherActivity.class).setup();
  }
}
