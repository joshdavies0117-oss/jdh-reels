import sys, subprocess, numpy as np, wave, json
SR=44100
def load(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
def tighten(x,thr_db=-50,minsil=0.2,keep=0.12):
    h=int(SR*0.01); n=len(x)//h
    e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
    sil=e<thr_db; out=[]; i=0
    # trim leading/trailing silence
    nz=np.where(~sil)[0]; a,b=nz[0],nz[-1]+1
    i=a
    while i<b:
        if sil[i]:
            j=i
            while j<b and sil[j]: j+=1
            L=j-i
            if L*0.01>minsil: k=int(keep/0.01); out.append(x[i*h:(i+k//2)*h]); out.append(x[(j-k//2)*h:j*h])
            else: out.append(x[i*h:j*h])
            i=j
        else:
            out.append(x[i*h:(i+1)*h]); i+=1
    return np.concatenate(out)
def save(f,y):
    y=np.clip(y,-1,1); w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
spec=json.loads(sys.argv[1])
for out,cfg in spec.items():
    L=int(cfg['len']*SR); buf=np.zeros(L,np.float32)
    for it in cfg['items']:
        x=load(it['f'])
        if it.get('raw'): pass
        elif it.get('tight'): x=tighten(x,**it.get('targs',{}))
        else:
            # trim leading silence
            h=int(SR*0.01); n=len(x)//h; e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
            nz=np.where(e>-50)[0]; x=x[nz[0]*h:(nz[-1]+1)*h]
        s=int(it['at']*SR); seg=x[:max(0,L-s)]; buf[s:s+len(seg)]+=seg*it.get('gain',1.0)
        print(out, it['f'], 'speech %.2f-%.2f'%(it['at'], it['at']+len(x)/SR))
    save(out,buf)
