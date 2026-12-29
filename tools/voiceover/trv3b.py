import json,subprocess,numpy as np
from faster_whisper import WhisperModel
D='out/ia-2026-v3/'; L=json.load(open(D+'lines.json')); old={t for _,t in json.load(open('out/ia-2026-v2/lines.json'))}
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+'voice_raw.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=6)
for i,(t,x) in enumerate(L):
    if not any(k in x for k in('Xiaomi','Qwen','Hy3','milhão de tokens foi','Com isso, o uso','o gasto, oito','muda de mãos')): continue
    e=L[i+1][0] if i+1<len(L) else len(a)/16000
    s,_=m.transcribe(a[int(t*16000):int(e*16000)],language='pt',beam_size=1); print('T',x,'\nV',''.join(q.text for q in s).strip(),flush=True)
