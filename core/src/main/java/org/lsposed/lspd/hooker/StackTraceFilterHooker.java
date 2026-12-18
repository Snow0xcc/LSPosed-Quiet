package org.lsposed.lspd.hooker;

import java.util.Map;

import io.github.libxposed.api.XposedInterface;
import io.github.libxposed.api.annotations.AfterInvocation;
import io.github.libxposed.api.annotations.XposedHooker;

@XposedHooker
public class StackTraceFilterHooker implements XposedInterface.Hooker {
    private static boolean shouldHide(String className) {
        if (className == null) return false;
        return className.startsWith("LSPHooker_")
                || className.startsWith("org.lsposed.")
                || className.startsWith("de.robv.android.xposed.")
                || className.startsWith("io.github.libxposed.")
                || className.startsWith("icu.nullptr.hidemyapplist.")
                || className.startsWith("xyz.xfqlittlefan.notdeveloper.")
                || className.startsWith("cc.aoeiuv020.iamnotdisabled")
                || className.startsWith("com.variable.apkhook.");
    }

    private static StackTraceElement[] filter(StackTraceElement[] arr) {
        if (arr == null) return null;
        int count = 0;
        for (var e : arr) if (!shouldHide(e.getClassName())) count++;
        if (count == arr.length) return arr;
        var out = new StackTraceElement[count];
        int i = 0;
        for (var e : arr) if (!shouldHide(e.getClassName())) out[i++] = e;
        return out;
    }

    @AfterInvocation
    public static void afterHookedMethod(XposedInterface.AfterHookCallback callback) {
        Object result = callback.getResult();
        if (result instanceof StackTraceElement[]) {
            var arr = (StackTraceElement[]) result;
            var filtered = filter(arr);
            if (filtered != arr) callback.setResult(filtered);
        } else if (result instanceof Map) {
            Map map = (Map) result;
            for (Object o : map.entrySet()) {
                Map.Entry entry = (Map.Entry) o;
                Object v = entry.getValue();
                if (v instanceof StackTraceElement[]) {
                    var filtered = filter((StackTraceElement[]) v);
                    if (filtered != v) entry.setValue(filtered);
                }
            }
        }
    }
}
