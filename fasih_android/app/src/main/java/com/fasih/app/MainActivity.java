package com.fasih.app;

import android.Manifest;
import android.app.Activity;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.os.Bundle;
import android.webkit.PermissionRequest;
import android.webkit.WebChromeClient;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
    private static final String PAGE = "file:///android_asset/index.html";
    private static final int CAMERA_REQUEST = 7;
    private WebView w;

    @Override
    public void onCreate(Bundle b) {
        super.onCreate(b);
        w = new WebView(this);
        w.setBackgroundColor(Color.rgb(245, 248, 252));
        w.getSettings().setJavaScriptEnabled(true);
        w.getSettings().setAllowFileAccess(true);
        w.getSettings().setAllowContentAccess(true);
        w.getSettings().setDomStorageEnabled(true);
        w.getSettings().setAllowFileAccessFromFileURLs(true);
        w.getSettings().setAllowUniversalAccessFromFileURLs(true);
        w.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(final PermissionRequest r) {
                runOnUiThread(new Runnable() {
                    public void run() {
                        if (hasCameraPermission()) r.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
                        else r.deny();
                    }
                });
            }
        });
        w.setWebViewClient(new WebViewClient());
        setContentView(w);
        if (hasCameraPermission()) w.loadUrl(PAGE);
        else requestPermissions(new String[]{Manifest.permission.CAMERA}, CAMERA_REQUEST);
    }

    private boolean hasCameraPermission() {
        return checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED;
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == CAMERA_REQUEST) w.loadUrl(PAGE);
    }

    @Override
    public void onBackPressed() {
        if (w.canGoBack()) w.goBack();
        else super.onBackPressed();
    }
}
