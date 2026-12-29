"""render.py sheet      = one test frame per shot -> sheet.jpg
render.py OUT.mp4    = full render in 2 parallel halves + mix.wav -> OUT.mp4 (about 10 min for a 1-minute video on 2 cores)
Run from the episode folder after build.py (and mix.py for the full render)."""
import json,subprocess as sp,sys,os,glob
L=os.path.dirname(os.path.abspath(__file__));d=json.load(open('tl.json'));cap=[sys.executable,L+'/cap.py']
if sys.argv[1]=='sheet':
    s=d['shots']+[['z',d['dur']]]
    for f in glob.glob('s_*.jpg'):os.remove(f)
    sp.run(cap+['8531','s']+[f'{a[1]+(b[1]-a[1])*.62:.2f}' for a,b in zip(s,s[1:])],check=True)
    sp.run(['ffmpeg','-v','error','-y','-framerate','1','-i','s_%02d.jpg','-vf','scale=216:-1,tile=8x5','-frames:v','1','sheet.jpg'],check=True)
else:
    n=int(d['dur']*30);h=n//2
    p=[sp.Popen(cap+[str(8541+i),f'p{i}.mp4',str(a),str(b)]) for i,(a,b) in enumerate([(0,h),(h,n)])]
    if any([q.wait() for q in p]):sys.exit('render failed')
    open('l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n")
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-i','l.txt','-i','mix.wav','-c:v','libx264','-preset','fast','-crf','18','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',sys.argv[1]],check=True)
