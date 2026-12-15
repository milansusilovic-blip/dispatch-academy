package com.panoniagames.mistandmiles;

import android.content.Intent;
import android.net.Uri;
import android.util.Base64;
import androidx.core.content.FileProvider;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.File;
import java.io.FileOutputStream;

/** Opens Instagram's Story editor with the game's Story image (Meta "Sharing to Stories").
 *  Needs a Meta App ID (passed from the game as appId). Rejects with NO_INSTAGRAM when Instagram is missing. */
@CapacitorPlugin(name = "IgStories")
public class IgStoriesPlugin extends Plugin {
    private static final String IG = "com.instagram.android";

    @PluginMethod
    public void share(PluginCall call) {
        String appId = call.getString("appId");
        String b64 = call.getString("image");
        if (appId == null || appId.isEmpty() || b64 == null) { call.reject("MISSING_ARGS"); return; }
        try {
            byte[] bytes = Base64.decode(b64, Base64.DEFAULT);
            File f = new File(getContext().getCacheDir(), "ig_story.png");
            try (FileOutputStream o = new FileOutputStream(f)) { o.write(bytes); }
            Uri uri = FileProvider.getUriForFile(getContext(), getContext().getPackageName() + ".fileprovider", f);
            Intent i = new Intent("com.instagram.share.ADD_TO_STORY");
            i.putExtra("source_application", appId);
            i.setDataAndType(uri, "image/png");
            i.setFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            i.setPackage(IG);
            getActivity().grantUriPermission(IG, uri, Intent.FLAG_GRANT_READ_URI_PERMISSION);
            if (i.resolveActivity(getActivity().getPackageManager()) != null) {
                getActivity().startActivity(i);
                call.resolve();
            } else {
                call.reject("NO_INSTAGRAM");
            }
        } catch (Exception e) {
            call.reject(e.getMessage() == null ? "ERROR" : e.getMessage());
        }
    }
}
