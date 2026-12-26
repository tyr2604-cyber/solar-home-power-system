import json, os, numpy as np, soundfile as sf
os.chdir(os.environ.get('VIDEO_BUILD', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build')))
SR=24000; FPS=30
T=json.load(open('timing.json'))
voice=[]; srt=[]; off=0.0
for m in T:
    a,_=sf.read(f'audio/c_{m["name"]}.wav')
    n=int(round(m['dur']*FPS)); L=int(round(n/FPS*SR))
    a=np.pad(a,(0,max(0,L-len(a))))[:L]
    voice.append(a)
    for s,e,t in m['caps']: srt.append((off+s,off+e+0.2,t))
    off+=L/SR
v=np.concatenate(voice); N=len(v); t=np.arange(N)/SR
# soft ambient pad: Am - F - C - G, slow fades
chords=[[220,261.63,329.63],[174.61,220,261.63],[130.81,196,261.63],[196,246.94,293.66]]
music=np.zeros(N); seg=8.0
for i in range(int(N/SR/seg)+1):
    f=chords[i%4]; s=int(i*seg*SR); e=min(N,int((i+1)*seg*SR+SR*2))
    if s>=N: break
    tt=np.arange(e-s)/SR
    env=np.minimum(1,tt/2)*np.minimum(1,np.maximum(0,(e-s)/SR-tt)/2)
    for k,fr in enumerate(f):
        music[s:e]+=env*(np.sin(2*np.pi*fr*tt)+.3*np.sin(2*np.pi*fr*2*tt+k))*.33
music/=np.abs(music).max()
# duck under voice
vEnv=np.convolve(np.abs(v),np.ones(int(SR*.4))/int(SR*.4),'same')
duck=np.clip(1-vEnv*12,0.35,1)
mix=v*0.95+music*0.07*duck
fade=np.minimum(1,np.minimum(t/1.0,(t[-1]-t)/1.5)); mix*=np.maximum(fade,0)
mix/=max(1,np.abs(mix).max()/0.97)
sf.write('narration_mix.wav',mix.astype(np.float32),SR)
def ts(x,sep=','):
    h=int(x//3600); m_=int(x%3600//60); s=x%60
    return f'{h:02d}:{m_:02d}:{int(s):02d}{sep}{int(round((s-int(s))*1000)):03d}'.replace(f'{sep}1000',f'{sep}999')
with open('subtitles.en.srt','w') as f:
    for i,(s,e,tx) in enumerate(srt,1): f.write(f'{i}\n{ts(s)} --> {ts(e)}\n{tx}\n\n')
with open('subtitles.en.vtt','w') as f:
    f.write('WEBVTT\n\n')
    for i,(s,e,tx) in enumerate(srt,1): f.write(f'{ts(s,".")} --> {ts(e,".")}\n{tx}\n\n')
print('dur',N/SR,'caps',len(srt))
