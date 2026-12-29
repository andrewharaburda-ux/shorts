"""cap.py PORT s T1 T2 ... = test frames s_00.jpg...   cap.py PORT out.mp4 FIRST LAST = render frames. Run from the episode folder."""
import sys,base64,subprocess,time,json,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
port=int(sys.argv[1]); mode=sys.argv[2]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q).serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('FRIED_CHROME') or None,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=1080,height=1920)); g.on('console',lambda m:print('JS',m.text) if m.type=='error' else None); g.on('pageerror',lambda e:print('ERR',e))
    g.goto(f'http://127.0.0.1:{port}/index.html'); g.wait_for_function('window.ready',timeout=60000)
    fr=lambda t:base64.b64decode(g.evaluate(f'(renderAt({t}),grab())').split(',')[1])
    if mode=='s':
        s=time.time()
        for i,t in enumerate(sys.argv[3:]): open(f's_{i:02d}.jpg','wb').write(fr(float(t)))
        print('sec/frame',(time.time()-s)/len(sys.argv[3:]))
    else:
        a,e=int(sys.argv[3]),int(sys.argv[4]); q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',mode],stdin=subprocess.PIPE)
        for i in range(a,e): q.stdin.write(fr(i/30))
        q.stdin.close(); q.wait()
    b.close()
