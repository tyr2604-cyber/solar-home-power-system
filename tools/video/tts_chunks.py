import json, os, re, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro(os.environ['KOKORO_MODEL'], os.environ['KOKORO_VOICES'])
S=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'script.json')))
def chunks(text):
    out=[]
    for s in re.split(r'(?<=[.!?])\s+', text.strip()):
        parts=[s]
        while any(len(p)>68 for p in parts):
            np_=[]
            for p in parts:
                if len(p)<=68: np_.append(p); continue
                cands=[m.end() for m in re.finditer(r'[,:]\s', p)]
                if not cands:
                    sp=[m.start() for m in re.finditer(r'\s', p)]
                    c=min(sp,key=lambda i:abs(i-len(p)/2)); np_+= [p[:c].strip(), p[c:].strip()]; continue
                c=min(cands,key=lambda i:abs(i-len(p)/2)); np_+=[p[:c].strip(), p[c:].strip()]
            parts=np_
        out+=parts
    return out
SR=24000
OUT=os.environ.get('VIDEO_BUILD', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build'))
os.makedirs(f'{OUT}/audio', exist_ok=True)
meta=[]
for name,text in S:
    pieces=[]; caps=[]; t=0.35
    pieces.append(np.zeros(int(.35*SR),np.float32))
    for i,c in enumerate(chunks(text)):
        a,sr=k.create(c,voice='am_michael',speed=1.12,lang='en-us')
        # trim leading/trailing silence
        idx=np.where(np.abs(a)>0.01)[0]
        if len(idx): a=a[max(0,idx[0]-240):idx[-1]+480]
        caps.append([round(t,3),round(t+len(a)/SR,3),c])
        pieces.append(a.astype(np.float32)); t+=len(a)/SR
        gap=0.32 if c.endswith(('.', '!', '?',':')) else 0.14
        pieces.append(np.zeros(int(gap*SR),np.float32)); t+=gap
    pieces.append(np.zeros(int(.35*SR),np.float32)); t+=.35
    au=np.concatenate(pieces)
    sf.write(f'{OUT}/audio/c_{name}.wav',au,SR)
    meta.append({'name':name,'dur':len(au)/SR,'caps':caps})
    print(name,round(len(au)/SR,2),flush=True)
json.dump(meta,open(f'{OUT}/timing.json','w'),indent=1)
print('TOTAL',sum(m['dur'] for m in meta))
