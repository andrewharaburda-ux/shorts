"""get_takes.py STATUS.json name=VOICE_ID [name=VOICE_ID ...]
Saves finished ElevenLabs takes as takes/<name>1.wav, <name>2.wav ... plus takes/words.json (word timings).
STATUS.json is the saved answer of creative_get_flow_run_status. Run from the episode folder. Links expire after about a day."""
import json,subprocess,sys,os
s=open(sys.argv[1]).read()
if s.lstrip().startswith('['):s=json.loads(s)[0]['text']
d=json.JSONDecoder().raw_decode(s[s.index('{'):])[0];V={v:k for k,v in(x.split('=') for x in sys.argv[2:])}
print(d['status_counts']);os.makedirs('takes',exist_ok=True);f='takes/words.json';W=json.load(open(f)) if os.path.exists(f) else {}
for m in d['media']:
    n=V.get(m['voice']['voice_id'])
    if not n:print('skipped, voice not listed:',m['voice']['name']);continue
    i=1
    while f'{n}{i}' in W:i+=1
    n=f'{n}{i}';subprocess.run(['curl','-fsS','-m','60','-o',f'takes/{n}.mp3',m['url']],check=True);subprocess.run(['ffmpeg','-v','error','-y','-i',f'takes/{n}.mp3','-ac','1','-ar','24000',f'takes/{n}.wav'],check=True);W[n]=m['words'];print(n,m['duration_secs'],m['prompt'][:60])
json.dump(W,open(f,'w'))
