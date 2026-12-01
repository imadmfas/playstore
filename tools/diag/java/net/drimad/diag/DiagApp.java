package net.drimad.diag;
import android.app.Application;
import java.io.*;
public class DiagApp extends Application {
  @Override public void onCreate() {
    super.onCreate();
    final Thread.UncaughtExceptionHandler prev = Thread.getDefaultUncaughtExceptionHandler();
    Thread.setDefaultUncaughtExceptionHandler((t, e) -> {
      try (PrintWriter w = new PrintWriter(new FileWriter(new File(getFilesDir(), "crash.txt")))) {
        w.println("Android SDK " + android.os.Build.VERSION.SDK_INT + " " + android.os.Build.MANUFACTURER + " " + android.os.Build.MODEL);
        w.println("Thread: " + t.getName());
        e.printStackTrace(w);
      } catch (Exception ignored) {}
      if (prev != null) prev.uncaughtException(t, e);
    });
  }
}
