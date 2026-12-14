package com.fepmods.mobile.preview;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.webkit.JsPromptResult;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebChromeClient;

public class MainActivity extends Activity {
    private WebView browser;

    @Override protected void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        WebView web = new WebView(this);
        browser = web;
        web.setBackgroundColor(0xff101015);
        WebSettings settings = web.getSettings();
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setBlockNetworkLoads(true);
        settings.setDomStorageEnabled(true);
        settings.setJavaScriptEnabled(true);
        web.setWebChromeClient(new ShareChrome());
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }
    @Override public void onBackPressed() {
        if (browser != null && browser.canGoBack()) browser.goBack();
        else super.onBackPressed();
    }
}

class ShareChrome extends WebChromeClient {
    @Override public boolean onJsPrompt(WebView view, String url, String message,
                                         String value, JsPromptResult result) {
        if ("file:///android_asset/index.html".equals(url)
                && "FEP_SHARE".equals(message) && value != null) {
            Intent send = new Intent("android.intent.action.SEND");
            send.setType("text/plain");
            send.putExtra("android.intent.extra.TEXT", value);
            Intent chooser = Intent.createChooser(send, "FEP Mobile");
            chooser.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            view.getContext().startActivity(chooser);
            result.confirm("ok");
        } else {
            result.cancel();
        }
        return true;
    }
}
