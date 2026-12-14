package com.fepmods.mobile.beta2;

import android.app.*;
import android.content.*;
import android.content.res.Configuration;
import android.graphics.PixelFormat;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.*;
import android.provider.Settings;
import android.util.DisplayMetrics;
import android.view.*;
import android.widget.*;
import java.util.concurrent.TimeUnit;

/** Only the supplied scene is displayed. The game is never inspected or controlled. */
public final class ScenePanel extends Service {
    private static final String CHANNEL="floating-scenes";
    private static final int PAPER=0xfff7f5fb, HOT=0xffff915a, INK=0xff201c26, SOFT=0xff36313f;
    private static final int STOP_ID=42;
    private final Handler timer=new Handler(Looper.getMainLooper());
    private WindowManager wm;
    private WindowManager.LayoutParams layout;
    private LinearLayout root;
    private String[] lines;
    private String title;
    private int index,delay;
    private boolean compact,running;
    private long due;
    private TextView handle,line,clock,copy,back,next,play,mini;
    private ScrollView scroll;
    private boolean registered;
    private final Runnable expire=this::stopSelf;
    private final BroadcastReceiver off=new BroadcastReceiver() {
        public void onReceive(Context c,Intent intent) {
            if(Intent.ACTION_SCREEN_OFF.equals(intent.getAction())) stopSelf();
        }
    };
    private final Runnable tick=new Runnable() {
        @Override public void run() {
            if(!running) return;
            long left=due-SystemClock.elapsedRealtime();
            if(left<=0) {
                if(index<lines.length-1) index++;
                if(index==lines.length-1) running=false;
                due=SystemClock.elapsedRealtime()+delay*1000L;
                drawLine();
            }
            showTime();
            if(running) timer.postDelayed(this,250);
        }
    };

    @Override public IBinder onBind(Intent intent) { return null; }
    @Override public int onStartCommand(Intent intent,int flags,int startId) {
        if(intent==null || "stop".equals(intent.getAction())) { stopSelf();return START_NOT_STICKY; }
        try {
            NotificationManager notifications=getSystemService(NotificationManager.class);
            notifications.createNotificationChannel(new NotificationChannel(CHANNEL,"Панель RP",NotificationManager.IMPORTANCE_LOW));
            PendingIntent stop=PendingIntent.getService(this,STOP_ID,new Intent(this,ScenePanel.class).setAction("stop"),
                    PendingIntent.FLAG_IMMUTABLE|PendingIntent.FLAG_UPDATE_CURRENT);
            PendingIntent home=PendingIntent.getActivity(this,0,new Intent(this,MainActivity.class)
                    .addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP|Intent.FLAG_ACTIVITY_SINGLE_TOP),PendingIntent.FLAG_IMMUTABLE);
            Notification n=new Notification.Builder(this,CHANNEL).setSmallIcon(android.R.drawable.ic_dialog_info)
                .setContentTitle("FEP mods · Панель RP").setContentText("Нажми, чтобы вернуться в FEP Mobile")
                .setContentIntent(home).setOngoing(true).setOnlyAlertOnce(true)
                .addAction(new Notification.Action.Builder((android.graphics.drawable.Icon)null,"Закрыть панель",stop).build())
                .build();
            startForeground(66,n);
            if(!Settings.canDrawOverlays(this)) throw new IllegalStateException();
            wm=getSystemService(WindowManager.class);
            if(!registered) {
                IntentFilter filter=new IntentFilter(Intent.ACTION_SCREEN_OFF);
                if(Build.VERSION.SDK_INT>=33) registerReceiver(off,filter,Context.RECEIVER_NOT_EXPORTED);
                else registerReceiver(off,filter);
                registered=true;
            }
            lines=intent.getStringArrayExtra("lines");title=intent.getStringExtra("title");
            delay=intent.getIntExtra("delay",4);
            if(lines==null || lines.length<1 || lines.length>12 || delay<4 || delay>15) throw new IllegalArgumentException();
            index=0;running=false;compact=false;
            timer.removeCallbacksAndMessages(null);
            if(root==null) {
                layout=new WindowManager.LayoutParams(dp(318),WindowManager.LayoutParams.WRAP_CONTENT,
                    WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
                    WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE | WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL,
                    PixelFormat.TRANSLUCENT);
                layout.gravity=Gravity.TOP|Gravity.START;layout.x=dp(12);layout.y=dp(45);
                layout.setTitle("FEP Scene Panel");
                root=new LinearLayout(this);
                root.setOrientation(LinearLayout.VERTICAL);
                root.setLayoutDirection(View.LAYOUT_DIRECTION_LTR);
                wm.addView(root,layout);
            }
            resetExpiry();
            render();
        } catch(RuntimeException e) {
            Toast.makeText(this,"Панель закрыта. Проверь разрешение поверх окон.",Toast.LENGTH_LONG).show();
            stopSelf();
        }
        return START_NOT_STICKY;
    }
    private int dp(int value) {return Math.round(value*getResources().getDisplayMetrics().density);}
    private void resetExpiry() {timer.removeCallbacks(expire);timer.postDelayed(expire,TimeUnit.MINUTES.toMillis(30));}
    private GradientDrawable chip(int color,int radius) {
        GradientDrawable g=new GradientDrawable();g.setColor(color);g.setCornerRadius(dp(radius));return g;
    }
    private TextView text(String s,int size,int color,boolean bold) {
        TextView t=new TextView(this); t.setText(s);t.setTextColor(color);t.setTextSize(size);t.setGravity(Gravity.CENTER);
        if(bold)t.setTypeface(Typeface.DEFAULT_BOLD);
        t.setPadding(dp(3),0,dp(3),0);
        return t;
    }
    private LinearLayout row() {
        LinearLayout l=new LinearLayout(this);l.setGravity(Gravity.CENTER_VERTICAL);
        root.addView(l,new LinearLayout.LayoutParams(-1,-2));return l;
    }
    private TextView button(LinearLayout r,String s,int width,int bg,Runnable action) {
        TextView t=text(s,14,bg==HOT?INK:PAPER,true);
        t.setBackground(chip(bg,12));
        t.setOnClickListener(v->{resetExpiry();action.run();});
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(width>0?dp(width):0,dp(43),width>0?0:1);
        lp.setMargins(dp(2),dp(2),dp(2),dp(2));r.addView(t,lp);return t;
    }
    private void drag(TextView view) {
        view.setOnTouchListener(new View.OnTouchListener() {
            int dx,dy;float sx,sy;boolean moved;
            @Override public boolean onTouch(View v,MotionEvent e) {
                switch(e.getActionMasked()) {
                    case MotionEvent.ACTION_DOWN:
                        sx=e.getRawX();sy=e.getRawY();dx=layout.x;dy=layout.y;moved=false;resetExpiry();return true;
                    case MotionEvent.ACTION_MOVE:
                        int x=Math.round(e.getRawX()-sx),y=Math.round(e.getRawY()-sy);
                        if(moved || Math.abs(x)+Math.abs(y)>dp(6)) {
                            moved=true;layout.x=dx+x;layout.y=dy+y;position();
                        }
                        return true;
                    case MotionEvent.ACTION_UP:
                        if(!moved)v.performClick();return true;
                    default:return true;
                }
            }
        });
    }
    private void position() {
        if(root==null || layout==null || !root.isAttachedToWindow())return;
        DisplayMetrics m=getResources().getDisplayMetrics();
        layout.width=Math.min(dp(compact?80:318),m.widthPixels-dp(10));
        layout.x=Math.max(0,Math.min(layout.x,m.widthPixels-layout.width));
        layout.y=Math.max(0,Math.min(layout.y,m.heightPixels-root.getMeasuredHeight()-dp(18)));
        try {wm.updateViewLayout(root,layout);}catch(RuntimeException e){stopSelf();}
    }
    @Override public void onConfigurationChanged(Configuration c) {
        super.onConfigurationChanged(c);
        if(root!=null) render();
    }
    private void render() {
        root.removeAllViews();
        root.setBackground(chip(0xfc191820,19));
        int pad=dp(compact?4:8);
        root.setPadding(pad,pad,pad,pad);root.setElevation(dp(8));
        if(compact) {
            mini=button(row(),"FEP",0,HOT,()->{compact=false;render();});
            mini.setContentDescription("Развернуть FEP");
            drag(mini);
        } else {
            LinearLayout header=row();
            handle=text("FEP",14,HOT,true);handle.setSingleLine(true);handle.setEllipsize(android.text.TextUtils.TruncateAt.END);
            handle.setGravity(Gravity.START|Gravity.CENTER_VERTICAL);
            header.addView(handle,new LinearLayout.LayoutParams(0,dp(43),1));
            drag(handle);
            clock=text("",13,0xff85e5bf,true);header.addView(clock,dp(47),dp(40));
            button(header,"—",42,SOFT,()->{compact=true;render();}).setContentDescription("Свернуть панель");
            button(header,"✕",42,SOFT,this::stopSelf).setContentDescription("Закрыть панель");
            scroll=new ScrollView(this);
            line=text("",16,PAPER,false);
            line.setGravity(Gravity.START);line.setPadding(dp(8),dp(3),dp(8),dp(6));
            scroll.addView(line,new ScrollView.LayoutParams(-1,-2));
            root.addView(scroll,new LinearLayout.LayoutParams(-1,dp(getResources().getConfiguration().screenHeightDp<350?64:94)));
            LinearLayout actions=row();
            back=button(actions,"‹",42,SOFT,()->step(-1));back.setContentDescription("Предыдущая реплика");
            copy=button(actions,"Копировать",0,HOT,()->{
                try {
                    getSystemService(ClipboardManager.class).setPrimaryClip(ClipData.newPlainText("FEP · RP",lines[index]));
                    copy.setText("Скопировано");
                } catch(RuntimeException e) {copy.setText("Не вышло");}
            });
            next=button(actions,"›",42,SOFT,()->step(1));next.setContentDescription("Следующая реплика");
            play=button(actions,"Старт",68,SOFT,()->{
                if(running){pause();return;}
                if(index==lines.length-1) index=0;
                running=true;due=SystemClock.elapsedRealtime()+delay*1000L;drawLine();tick.run();
            });
            drawLine();
        }
        showTime();position();root.post(this::position);
    }
    private void pause() {running=false;timer.removeCallbacks(tick);showTime();}
    private void step(int n) {pause();index=Math.max(0,Math.min(lines.length-1,index+n));drawLine();showTime();}
    private void drawLine() {
        if(compact)return;
        handle.setText("FEP  ·  "+(index+1)+"/"+lines.length+"  "+title);
        line.setText(lines[index]);scroll.scrollTo(0,0);copy.setText("Копировать");
        back.setEnabled(index>0);back.setAlpha(index>0?1f:.45f);
        next.setEnabled(index+1<lines.length);next.setAlpha(next.isEnabled()?1f:.45f);
        play.setVisibility(lines.length==1?View.GONE:View.VISIBLE);
    }
    private void showTime() {
        String time=running?Math.max(1,(due-SystemClock.elapsedRealtime()+999)/1000)+" с":delay+" с";
        if(compact) {mini.setText(running?"FEP "+time:"FEP "+(index+1));return;}
        clock.setText(time);
        play.setText(running?"Пауза":index+1==lines.length?"Снова":"Старт");
    }
    @Override public void onDestroy() {
        timer.removeCallbacksAndMessages(null);
        if(registered) unregisterReceiver(off);
        if(root!=null && wm!=null) try{wm.removeViewImmediate(root);}catch(RuntimeException ignored){}
        root=null;stopForeground(STOP_FOREGROUND_REMOVE);super.onDestroy();
    }
}
