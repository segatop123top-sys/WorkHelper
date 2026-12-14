package com.fepmods.mobile.beta2;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.provider.Settings;
import android.webkit.*;
import android.widget.Toast;
import org.json.JSONArray;
import org.json.JSONObject;

// Offline companion. The app does not load third-party content inside its WebView.
public final class MainActivity extends Activity {
    private static final String HOME = "file:///android_asset/index.html";
    private WebView web;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setBackgroundColor(0xff101015);
        WebSettings settings = web.getSettings();
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setBlockNetworkLoads(true);
        settings.setDomStorageEnabled(true);
        settings.setJavaScriptEnabled(true);
        settings.setJavaScriptCanOpenWindowsAutomatically(false);
        settings.setSupportMultipleWindows(false);
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView w, WebResourceRequest request) {
                Uri uri=request.getUrl();
                if (request.isForMainFrame() && request.hasGesture() && HOME.equals(w.getUrl())
                    && "https".equals(uri.getScheme()) && uri.getHost()!=null && uri.getUserInfo()==null) {
                    stopPanel();
                    open(new Intent(Intent.ACTION_VIEW,uri),"Скопируй ссылку и открой её в браузере.");
                }
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onJsPrompt(WebView w, String url, String msg, String data, JsPromptResult result) {
                if (!HOME.equals(url) || !HOME.equals(w.getUrl()) || !hasWindowFocus() || data==null) {
                    result.cancel(); return true;
                }
                String reply="error";
                try {
                    switch (msg) {
                        case "FEP_SHARE":
                            if (data.length()>258000) break;
                            Intent send=new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT,data);
                            stopPanel();
                            if (open(Intent.createChooser(send,"FEP Mobile"),"Доступно копирование вручную.")) reply="ok";
                            break;
                        case "FEP_PANEL":
                            if (data.length()>4500) break;
                            JSONObject obj=new JSONObject(data);
                            JSONArray items=obj.getJSONArray("lines");
                            int count=items.length(),delay=obj.getInt("delay");
                            if (count<1 || count>12 || delay<4 || delay>15) break;
                            String[] lines=new String[count];
                            for(int i=0;i<count;i++) {
                                lines[i]=items.getString(i).trim();
                                if (lines[i].length()>128 || lines[i].isEmpty() || lines[i].matches("(?s).*\\p{Cntrl}.*"))
                                    throw new IllegalArgumentException();
                            }
                            String title=obj.optString("title","RP").replaceAll("\\p{Cntrl}"," ").trim();
                            if(title.length()>60) title=title.substring(0,60);
                            boolean launch=obj.optBoolean("game",false);
                            confirmPanel(title,lines,delay,launch);
                            reply="ok";
                            break;
                        case "FEP_STOP":
                            stopPanel(); reply="ok"; break;
                    }
                } catch (Exception ignored) { reply="error"; }
                result.confirm(reply);
                return true;
            }
        });
        setContentView(web);
        web.loadUrl(HOME);
    }
    private void note(String message) { Toast.makeText(this,message,Toast.LENGTH_LONG).show(); }
    private boolean open(Intent intent,String fail) {
        try { startActivity(intent); return true; }
        catch(RuntimeException e) { note(fail); return false; }
    }
    private void stopPanel() { stopService(new Intent(this,ScenePanel.class)); }
    private Intent gameIntent() {
        for(String pkg:new String[]{"com.arizona21.game","com.arizona21.game.ru","com.arizona.game"}) {
            Intent intent=getPackageManager().getLaunchIntentForPackage(pkg);
            if(intent!=null) return intent;
        }
        return null;
    }
    private void confirmPanel(String title,String[] lines,int delay,boolean launch) {
        if (!Settings.canDrawOverlays(this)) {
            new AlertDialog.Builder(this).setTitle("Показ поверх других приложений")
                .setMessage("Для плавающей панели разреши показ поверх окон для FEP Mobile β2. Затем вернись и снова нажми кнопку запуска. Остальные функции работают без разрешения.")
                .setNegativeButton("Отмена",null)
                .setPositiveButton("Открыть настройки",(dialog,id)->{
                    if(!open(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION,Uri.parse("package:"+getPackageName())),
                             "Найди FEP Mobile β2 в списке разрешений."))
                        open(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION),"Настройки недоступны.");
                }).show();
            return;
        }
        Intent game=launch?gameIntent():null;
        String launchText=!launch?"Откроется панель с репликами.":
            game==null?"Лаунчер не найден. Можно открыть игру вручную после запуска панели.":
            "Откроются панель и лаунчер Arizona.";
        new AlertDialog.Builder(this).setTitle("WorkHelper · FEP mods")
            .setMessage(launchText+"\n\n"+title+" · "+lines.length+" репл. · "+delay+" с\n\nПанель видна и поверх других приложений, пока ты её не закроешь. Текст в чат отправляешь сам.")
            .setNegativeButton("Отмена",null)
            .setPositiveButton(game==null?"Показать панель":"Запустить",(dialog,id)->{
                try {
                    if(!Settings.canDrawOverlays(this)) { note("Нет разрешения на показ панели.");return; }
                    Intent svc=new Intent(this,ScenePanel.class).putExtra("title",title).putExtra("lines",lines).putExtra("delay",delay);
                    startForegroundService(svc);
                    if(game!=null) open(game,"Открой Arizona вручную. Панель уже запущена.");
                } catch (RuntimeException e) { note("Не удалось запустить панель. Проверь разрешение поверх окон."); }
            }).show();
    }
    @Override public void onBackPressed() {
        if(web!=null && web.canGoBack()) web.goBack(); else super.onBackPressed();
    }
    @Override protected void onDestroy() {
        if(web!=null) web.destroy();
        super.onDestroy();
    }
}
