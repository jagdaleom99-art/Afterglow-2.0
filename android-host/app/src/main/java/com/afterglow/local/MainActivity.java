package com.afterglow.local;

import android.app.Activity;
import android.os.Bundle;
import android.graphics.Color;
import android.view.View;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebResourceRequest;
import android.net.Uri;
import androidx.webkit.WebViewAssetLoader;
import androidx.webkit.WebViewClientCompat;
import android.widget.*;
import android.text.InputType;
import org.java_websocket.server.WebSocketServer;
import org.java_websocket.WebSocket;
import org.java_websocket.handshake.ClientHandshake;
import org.json.JSONObject;
import org.json.JSONArray;
import java.net.*;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

public class MainActivity extends Activity {
  private LocalWorld server;
  private WebView web;
  private EditText hostField;
  private TextView info;
  private WebViewAssetLoader assetLoader;
  @Override public void onCreate(Bundle b){super.onCreate(b); showMenu();}
  private void showMenu(){
    LinearLayout root=new LinearLayout(this);root.setOrientation(1);root.setPadding(28,36,28,24);root.setBackgroundColor(Color.rgb(12,18,32));
    TextView title=new TextView(this);title.setText("AFTERGLOW · LOCAL CO-OP");title.setTextColor(Color.WHITE);title.setTextSize(23);root.addView(title);
    TextView sub=new TextView(this);sub.setText("Both phones must be on the same Wi-Fi or hotspot.");sub.setTextColor(Color.LTGRAY);sub.setPadding(0,16,0,18);root.addView(sub);
    Button start=new Button(this);start.setText("START LOCAL WORLD");root.addView(start);
    info=new TextView(this);info.setTextColor(Color.WHITE);info.setPadding(0,14,0,14);root.addView(info);
    hostField=new EditText(this);hostField.setSingleLine(true);hostField.setHint("Host phone IP address");hostField.setInputType(InputType.TYPE_CLASS_PHONE);root.addView(hostField);
    Button join=new Button(this);join.setText("JOIN PARTNER'S WORLD");root.addView(join);
    TextView note=new TextView(this);note.setTextColor(Color.GRAY);note.setTextSize(12);note.setPadding(0,22,0,0);note.setText("Game and 3D engine are stored inside this APK. Local co-op works over the same Wi-Fi or hotspot without internet.");root.addView(note);
    setContentView(root);
    start.setOnClickListener(v->{try{if(server==null){server=new LocalWorld();info.setText("Starting local world…");server.start();}else{String ip=lanIp();info.setText("LOCAL WORLD READY\nHost address: "+ip+"\nTell your partner to enter this IP.");openGame("127.0.0.1");}}catch(Exception e){info.setText("Could not start host: "+e.getMessage());}});
    join.setOnClickListener(v->{String ip=hostField.getText().toString().trim();if(ip.isEmpty()){hostField.setError("Enter the host phone IP");return;}openGame(ip);});
  }
  private void openGame(String host){
    web=new WebView(this);
    WebSettings s=web.getSettings();s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);
    s.setAllowFileAccess(false);s.setAllowContentAccess(false);
    s.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);
    assetLoader=new WebViewAssetLoader.Builder().addPathHandler("/assets/",new WebViewAssetLoader.AssetsPathHandler(this)).build();
    web.setWebViewClient(new WebViewClientCompat(){
      @Override public android.webkit.WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest request){return assetLoader.shouldInterceptRequest(request.getUrl());}
      @Override public android.webkit.WebResourceResponse shouldInterceptRequest(WebView view,String url){return assetLoader.shouldInterceptRequest(Uri.parse(url));}
    });
    setContentView(web);
    web.loadUrl("https://appassets.androidplatform.net/assets/index.html?coop=local&host="+Uri.encode(host)+"&lan="+Uri.encode(host.equals("127.0.0.1")?lanIp():host));
  }
  private String lanIp(){try{Enumeration<NetworkInterface> it=NetworkInterface.getNetworkInterfaces();while(it.hasMoreElements()){NetworkInterface n=it.nextElement();Enumeration<InetAddress> a=n.getInetAddresses();while(a.hasMoreElements()){InetAddress x=a.nextElement();if(!x.isLoopbackAddress()&&x instanceof Inet4Address)return x.getHostAddress();}}}catch(Exception ignored){}return "Find this phone's Wi-Fi IP in Android network settings";}
  @Override public void onBackPressed(){if(web!=null){web.destroy();web=null;}showMenu();}
  private static class Player {String id,name,role;double x,z,rot;WebSocket ws;JSONObject json(){JSONObject o=new JSONObject();try{o.put("id",id);o.put("name",name);o.put("role",role);o.put("x",x);o.put("z",z);o.put("rot",rot);}catch(Exception ignored){}return o;}}
  private class LocalWorld extends WebSocketServer {
    final Map<String,Player> players=new ConcurrentHashMap<>();int bond=12;
    LocalWorld(){super(new InetSocketAddress("0.0.0.0",8765));}
    void send(WebSocket w,JSONObject o){if(w!=null&&w.isOpen())w.send(o.toString());}
    JSONObject state(){JSONObject o=new JSONObject();JSONArray a=new JSONArray();for(Player p:players.values())a.put(p.json());try{o.put("type","state");o.put("bond",bond);o.put("players",a);}catch(Exception ignored){}return o;}
    void broadcast(JSONObject o){for(Player p:players.values())send(p.ws,o);}
    void sync(){JSONObject s=state();for(Player p:players.values()){try{JSONObject copy=new JSONObject(s.toString());copy.put("you",p.id);send(p.ws,copy);}catch(Exception ignored){}}}
    @Override public void onOpen(WebSocket c,ClientHandshake h){}
    @Override public void onMessage(WebSocket c,String raw){try{JSONObject m=new JSONObject(raw);String type=m.optString("type");
      if(type.equals("public_join")){Player p=new Player();p.id=UUID.randomUUID().toString();p.name=m.optString("name","Player");p.role=m.optString("role",p.name);p.ws=c;players.put(p.id,p);JSONObject joined=new JSONObject();joined.put("type","joined");joined.put("id",p.id);joined.put("public",true);send(c,joined);sync();return;}
      Player p=null;for(Player x:players.values())if(x.ws==c){p=x;break;}if(p==null)return;
      if(type.equals("move")){p.x=Math.max(-190,Math.min(190,m.optDouble("x")));p.z=Math.max(-190,Math.min(190,m.optDouble("z")));p.rot=m.optDouble("rot");sync();}
      else if(type.equals("memory")){bond=Math.min(100,bond+2);JSONObject e=new JSONObject();e.put("type","event");e.put("text",p.name+" saved a shared memory. Bond +2 ♡");e.put("bond",bond);broadcast(e);sync();}
      else if(type.equals("event")){JSONObject e=new JSONObject();e.put("type","event");e.put("text",m.optString("text","A little moment together"));broadcast(e);}
    }catch(Exception ignored){}}
    @Override public void onClose(WebSocket c,int code,String reason,boolean remote){players.values().removeIf(p->p.ws==c);sync();}
    @Override public void onError(WebSocket c,Exception e){}
    @Override public void onStart(){runOnUiThread(()->{if(info!=null){String ip=lanIp();info.setText("LOCAL WORLD READY\\nHost address: "+ip+"\\nTell your partner to enter this IP.");openGame("127.0.0.1");}});}
  }
}
