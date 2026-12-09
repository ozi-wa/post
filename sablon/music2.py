import numpy as np, wave
import sys,json
CFG=json.loads(sys.argv[1])
SR=44100; DUR=CFG['dur']; N=int(SR*DUR); BEAT=0.4
out=np.zeros((N,2))
rng=np.random.default_rng(7)
def add(sig,t,gain=1.0,pan=0.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*gain
    out[i:j,0]+=s*(1-max(0,pan)); out[i:j,1]+=s*(1+min(0,pan))
def env(n,a=0.002,d=0.2):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def kick():
    n=int(.45*SR); t=np.arange(n)/SR
    f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.tanh(2.2*np.sin(ph)*np.exp(-t*7))*0.9
def hat(d=0.03):
    n=int(.12*SR); return rng.standard_normal(n)*env(n,0.0005,d)*np.r_[0,np.diff(np.ones(n))+1][:n]
def hp(x):  # crude highpass
    return np.r_[x[0],np.diff(x)]
def snare():
    n=int(.3*SR); t=np.arange(n)/SR
    return (hp(rng.standard_normal(n))*0.6*np.exp(-t*14)+np.sin(2*np.pi*190*t)*np.exp(-t*20)*0.6)
def bass(freq,dur):
    n=int(dur*SR); t=np.arange(n)/SR
    s=np.sign(np.sin(2*np.pi*freq*t))*0.5+np.sin(2*np.pi*freq*t)*0.5
    # simple lowpass via moving average
    k=24; s=np.convolve(s,np.ones(k)/k,'same')
    return s*np.minimum(1,t/0.005)*np.exp(-t*3)
def pad(freqs,dur):
    n=int(dur*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs:
        for dt in (-0.6,0,0.6): s+=np.sin(2*np.pi*(f+dt)*t+rng.random()*6)
    a=np.minimum(1,t/0.3)*np.minimum(1,(dur-t)/0.3)
    return s/len(freqs)/3*a
def boom():
    n=int(1.6*SR); t=np.arange(n)/SR
    f=30+90*np.exp(-t*10); return np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*2.2)
def riser(dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=hp(hp(rng.standard_normal(n)))
    return x*(t/dur)**2*0.5
def whoosh(dur=0.45):
    n=int(dur*SR); t=np.arange(n)/SR; x=hp(rng.standard_normal(n))
    return x*np.sin(np.pi*t/dur)**2*0.35
def tick(f=1800):
    n=int(.08*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*f*t)*np.exp(-t*60)
# Em - C - G - D  roots (A minor-ish news feel)
roots=[82.41,65.41,98.0,73.42]
chords=[[164.8,196.0,246.9],[130.8,164.8,196.0],[196.0,246.9,293.7],[146.8,185.0,220.0]]
nb=int(DUR/BEAT)
for b in range(nb):
    t=b*BEAT; bar=b//4
    intro = t<CFG['intro']
    if not intro or b%2==0: add(kick(),t,0.9 if not intro else 0.6)
    if (b%4==2) and t>=CFG['intro']: add(snare(),t,0.5)
    add(hat(),t+BEAT/2,0.18,0.3);
    if t>=CFG['intro']: add(hat(0.015),t+BEAT/4,0.08,-0.3); add(hat(0.015),t+3*BEAT/4,0.08,-0.3)
    r=roots[(bar)%4]
    add(bass(r,BEAT*0.9),t,0.45); add(bass(r,BEAT*0.4),t+BEAT/2,0.3)
for c in range(int(DUR/(4*BEAT))+1):
    add(pad(chords[c%4],4*BEAT),c*4*BEAT,0.16 if c*4*BEAT>=CFG['intro'] else 0.1,0)
for t in CFG.get('beeps',[]): add(tick(1000),t,0.25)
for t in CFG.get('booms',[]): add(boom(),t,0.85)
for t in CFG.get('risers',[]): add(riser(0.8),t-0.8,0.8)
for t in CFG.get('whoosh',[]): add(whoosh(),t-0.25,1.0)
for i,t in enumerate(CFG.get('ticks',[])): add(tick(1500+(i%4)*200),t,0.28,(-1)**i*0.3)
for t in CFG.get('pops',[]): add(tick(2400),t,0.12)
# master: fade out last 1.2s, normalize, soft clip
t=np.arange(N)/SR; fade=np.clip((DUR-t)/1.2,0,1); out*=fade[:,None]
out=np.tanh(out/np.max(np.abs(out))*1.4)*0.85
w=wave.open(CFG['out'],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok')
