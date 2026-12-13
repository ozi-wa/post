# Teleks Reels müzik üreticisi v3 — her videoda FARKLI müzik.
# Tamamen sentezlenir (telif yok). Kullanım:
#   python3 music3.py '{"dur":24,"intro":5,"out":"m.wav","style":"lofi","key":0,"seed":3,
#                       "beeps":[],"risers":[],"booms":[],"whoosh":[],"ticks":[],"pops":[]}'
# style: haber | lofi | synthwave | marimba | trap | piyano | house | gerilim | turku | gizem
# gizem: karanlık dron + saat tik-takı + kalp atışı, sahne vurguları; "lift" saniyesinde sıcak/umutlu akora açılır.
#   ek alanlar: "lift": sn, "clock": [bas,son] tik-tak aralığı, "pings": [sn], "booms": [sn], "risers": [sn bitiş]
# turku: bağlama (Karplus-Strong, çift tel + tezene tremolosu), darbuka, aksak 9/8 (2+2+2+3), hicaz/uşşak dizisi, dem (drone).
#   ek alanlar: "makam": "hicaz"|"ussak" (varsayılan seed'e göre), "tempo": sekizlik süresi sn (vars. 0.17)
# key: yarım ses kaydırma (-6..+6), seed: melodi/ritim varyasyonu. Stil+key+seed üçlüsünü plan/gecmis.md'ye yaz.
import numpy as np, wave, sys, json
CFG=json.loads(sys.argv[1])
SR=44100; DUR=CFG['dur']; N=int(SR*DUR)
STYLE=CFG.get('style','haber'); KEY=int(CFG.get('key',0)); SEED=int(CFG.get('seed',1))
rng=np.random.default_rng(SEED)
out=np.zeros((N,2))
def mf(m): return 440*2**((m-69+KEY)/12)
def add(sig,t,gain=1.0,pan=0.0):
    i=int(t*SR)
    if i>=N or i<0: return
    j=min(N,i+len(sig)); s=sig[:j-i]*gain
    out[i:j,0]+=s*(1-max(0,pan)); out[i:j,1]+=s*(1+min(0,pan))
def T(d): return np.arange(int(d*SR))/SR
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same') if k>1 else x
def hp(x): return np.r_[x[0],np.diff(x)]
# --- davul ---
def kick(soft=False):
    t=T(.45); f=(45 if not soft else 55)+(110 if not soft else 70)*np.exp(-t*28)
    return np.tanh((2.2 if not soft else 1.2)*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(7 if not soft else 10)))*0.9
def snare(): t=T(.3); return hp(rng.standard_normal(len(t)))*0.6*np.exp(-t*14)+np.sin(2*np.pi*190*t)*np.exp(-t*20)*0.6
def clap():
    t=T(.35); x=hp(rng.standard_normal(len(t))); e=np.zeros(len(t))
    for d in (0,.011,.022): e+=np.exp(-np.maximum(0,t-d)*60)*(t>=d)
    return x*(e*0.5+np.exp(-t*12)*0.4)*0.7
def hat(d=0.03): t=T(.12); return hp(rng.standard_normal(len(t)))*np.exp(-t/d)
def rim(): t=T(.08); return np.sin(2*np.pi*1700*t)*np.exp(-t*80)+hp(rng.standard_normal(len(t)))*np.exp(-t*90)*.3
# --- enstrümanlar ---
def bass(f,d):
    t=T(d); s=np.sign(np.sin(2*np.pi*f*t))*0.5+np.sin(2*np.pi*f*t)*0.5
    return lp(s,24)*np.minimum(1,t/0.005)*np.exp(-t*3)
def sub808(f,d,glide=None):
    t=T(d); ff=f if glide is None else f+(glide-f)*np.minimum(1,t/0.12)
    return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(np.ones(len(t))*ff)/SR))*np.minimum(1,t/0.004)*np.exp(-t*1.2)
def rhodes(f,d):
    t=T(d); s=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+0.1*np.sin(2*np.pi*3*f*t)*np.exp(-t*8)
    return s*np.exp(-t*1.1)*(1+0.15*np.sin(2*np.pi*4.5*t))*np.minimum(1,t/0.01)
def piano(f,d):
    t=T(d); s=sum(np.sin(2*np.pi*k*f*t)*np.exp(-t*(1.5+k*1.2))/k for k in range(1,7))
    return s*np.minimum(1,t/0.004)
def marimba(f,d): t=T(d); return (np.sin(2*np.pi*f*t)+0.25*np.sin(2*np.pi*4*f*t)*np.exp(-t*30))*np.exp(-t*7)*np.minimum(1,t/0.002)
def bell(f,d): t=T(d); return (np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*3)+0.25*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*6))*np.exp(-t*2.2)
def saw(f,d,cut=8):
    t=T(d); s=sum(np.sin(2*np.pi*k*f*t)/k for k in range(1,cut))
    return s*np.minimum(1,t/0.005)*np.exp(-t*4)*0.6
def pad(freqs,d,soft=1.0):
    t=T(d); s=np.zeros(len(t))
    for f in freqs:
        for dt in (-0.7,0,0.7): s+=np.sin(2*np.pi*(f+dt)*t+rng.random()*6)
    a=np.minimum(1,t/0.4)*np.minimum(1,(d-t)/0.4)
    return s/len(freqs)/3*a*soft
# --- efektler ---
def boom(): t=T(1.6); f=30+90*np.exp(-t*10); return np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*2.2)
def riser(d): t=T(d); return hp(hp(rng.standard_normal(len(t))))*(t/d)**2*0.5
def whoosh(d=0.45): t=T(d); return hp(rng.standard_normal(len(t)))*np.sin(np.pi*t/d)**2*0.35
def tick(f=1800): t=T(.08); return np.sin(2*np.pi*f*t)*np.exp(-t*60)
# --- akorlar: (kök midi, aralıklar) ---
MAJ=(0,4,7); MIN=(0,3,7); M7=(0,4,7,11); m7=(0,3,7,10); SUS=(0,5,7)
STY={
 'haber':    dict(beat=.40,prog=[(40,MIN),(36,MAJ),(43,MAJ),(38,MAJ)],drums='four',bass='bass',lead=None),
 'lofi':     dict(beat=.70,prog=[(45,m7),(38,m7),(43,MAJ),(36,M7)],drums='lofi',bass='bass',lead='rhodes'),
 'synthwave':dict(beat=.55,prog=[(41,MIN),(37,MAJ),(44,MAJ),(39,MAJ)],drums='gate',bass='saw8',lead='arp'),
 'marimba':  dict(beat=.50,prog=[(36,MAJ),(43,MAJ),(45,MIN),(41,MAJ)],drums='clap',bass='sub',lead='marimba'),
 'trap':     dict(beat=.43,prog=[(38,MIN),(46,MAJ),(43,MIN),(45,MAJ)],drums='trap',bass='808',lead='bell'),
 'piyano':   dict(beat=.55,prog=[(38,MAJ),(45,MAJ),(47,MIN),(43,MAJ)],drums='soft',bass='sub',lead='piano'),
 'house':    dict(beat=.48,prog=[(45,m7),(41,M7),(36,MAJ),(43,SUS)],drums='house',bass='offbass',lead='stab'),
 'gerilim':  dict(beat=.45,prog=[(40,MIN),(40,MIN),(41,MAJ),(39,MAJ)],drums='tick',bass='808',lead='saw'),
}


# --- GİZEM (sinematik gerilim → çözülme) ---
if STYLE=='gizem':
    LIFT=float(CFG.get('lift',DUR*0.6)); tt=np.arange(N)/SR; base=38+KEY  # D2 civarı
    def f_(m): return 440*2**((m-69)/12)
    # karanlık dron: kök + küçük ikili (gerilim) + oktav, yavaş filtre nefesi
    dark=np.zeros(N)
    for m,g in ((base,1),(base+12,.5),(base+13,.18),(base+19,.25)):
        for dt in (-.4,.4): dark+=g*np.sin(2*np.pi*(f_(m)+dt)*tt+rng.random()*6)
    dark*=(0.75+0.25*np.sin(2*np.pi*0.18*tt))
    dk_env=np.clip(tt/1.2,0,1)*np.clip((LIFT+0.6-tt)/0.8,0,1)
    out[:,0]+=dark*dk_env*.16; out[:,1]+=np.roll(dark,300)*dk_env*.16
    # yüksek, cam gibi titreşen ton (esrarengiz)
    glass=np.sin(2*np.pi*f_(base+43)*tt)*(0.5+0.5*np.sin(2*np.pi*3.1*tt))*np.clip((tt-0.5)/2,0,1)*np.clip((LIFT-0.3-tt)/1.0,0,1)
    out[:,0]+=glass*.025; out[:,1]+=glass*.03
    # kalp atışı (lift'e kadar)
    hb=float(CFG.get('heart',0.86))
    t0=0.2
    while t0<LIFT-0.4:
        k=kick(True); add(k*np.exp(-np.arange(len(k))/SR*4),t0,.55); add(k*np.exp(-np.arange(len(k))/SR*4),t0+0.22,.35); t0+=hb
    # saat tik-takı
    c0,c1=CFG.get('clock',[0,4])
    x=c0; i=0
    while x<c1: add(tick(2600 if i%2==0 else 2100),x,.12,(-1)**i*.35); x+=0.5; i+=1
    for p_ in CFG.get('pings',[]): add(bell(f_(base+36),1.6),p_,.22,.2); add(bell(f_(base+43),1.2),p_+.12,.12,-.2)
    for b_ in CFG.get('booms',[]): add(boom(),b_,.9); add(lp(riser(.6)[::-1],5),b_,.18)
    for r_ in CFG.get('risers',[]): add(lp(riser(1.2),5),r_-1.2,.3)
    # çözülme: sıcak majör akorlar + yumuşak piyano arpej
    prog=[(base+12,MAJ),(base+12+7,MAJ),(base+12+9,MIN),(base+12+5,MAJ)]
    BT=0.55; k=0; t1=LIFT
    add(whoosh(.8),LIFT-.5,1.0); add(boom(),LIFT,.45)
    while t1<DUR:
        r,iv=prog[k%4]; ch=[f_(r+12+i) for i in iv]
        add(pad(ch,4*BT,1.0),t1,.3)
        for j in range(4): add(piano(ch[(j+k)%3]*2,BT*1.4),t1+j*BT,.14,(-1)**j*.25)
        add(sub808(f_(r-12),4*BT),t1,.25)
        t1+=4*BT; k+=1
    out*=np.clip((DUR-tt)/1.2,0,1)[:,None]*np.clip(tt/0.05,0,1)[:,None]
    out=out/np.max(np.abs(out)); out=np.tanh(out*1.5)/np.tanh(1.5)*0.85
    w=wave.open(CFG['out'],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',STYLE,KEY,SEED); sys.exit(0)
# --- TÜRKÜ (bağlama + darbuka, aksak 9/8) ---
def pluck(f,d,bright=0.5,decay=0.996):
    n=int(d*SR); P=max(2,int(SR/f)); y=np.zeros(n+P+1)
    y[:P]=lp(rng.standard_normal(P),2+int((1-bright)*6)); y[:P]-=y[:P].mean()
    for i in range(P,n+P,P):
        a=y[i-P:i]; b=np.r_[y[i-P+1:i+1]]
        k=min(P,n+P-i); y[i:i+k]=(0.5*(a+b)*decay)[:k]
    y=y[:n]; return y*np.minimum(1,np.arange(n)/(SR*0.002))
def baglama(f,d,g=1.0,trem=False):
    if trem:  # tezene tremolosu: hızlı ardışık vuruşlar
        st=0.055; sig=np.zeros(int(d*SR))
        for k in range(int(d/st)):
            x=pluck(f*(1+rng.normal(0,.0008)),min(.35,d-k*st)+.01,.75,.993)*(0.55+0.45*rng.random())
            i=int(k*st*SR); j=min(len(sig),i+len(x)); sig[i:j]+=x[:j-i]
        return sig*0.6
    x=pluck(f,d,.8,.997)+0.6*pluck(f*1.003,d,.7,.996)+0.35*pluck(f*2,d,.9,.994)
    t=np.arange(len(x))/SR; x=x+0.15*pluck(f*3,d,.9,.99)  # metalik tını (üst tel)
    return x*g
def ney(f,d):
    t=T(d); vib=1+0.006*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/0.4)
    ph=2*np.pi*np.cumsum(f*vib)/SR
    tone=np.sin(ph)+0.3*np.sin(2*ph)+0.08*np.sin(3*ph)
    br=lp(rng.standard_normal(len(t)),6)*0.12
    env=np.minimum(1,t/0.12)*np.minimum(1,(d-t)/0.25)
    return (tone+br)*np.clip(env,0,1)*0.5
def zurna(f,d):
    t=T(d); vib=1+0.012*np.sin(2*np.pi*6.2*t)*np.minimum(1,t/0.15)
    scoop=1-0.03*np.exp(-t*25)
    ph=2*np.pi*np.cumsum(f*vib*scoop)/SR
    amps=[.5,.7,1.0,.9,.75,.55,.4,.3,.2]
    x=sum(a*np.sin((k+1)*ph) for k,a in enumerate(amps))/3
    env=np.minimum(1,t/0.02)*np.clip((d-t)/0.05,0,1)
    return np.tanh(1.5*x)*env*0.45
def davul():
    t=T(.5); f=55+70*np.exp(-t*22)
    return np.tanh(2.5*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*6))+hp(rng.standard_normal(len(t)))*np.exp(-t*60)*.25
def cubuk(): t=T(.07); return (hp(rng.standard_normal(len(t)))*.7+np.sin(2*np.pi*1300*t)*.5)*np.exp(-t*70)
def dum(): t=T(.4); f=70+60*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*1.0
def tek(): t=T(.12); return (np.sin(2*np.pi*720*t)*.5+hp(rng.standard_normal(len(t)))*.6)*np.exp(-t*45)
def ka():  t=T(.08); return hp(rng.standard_normal(len(t)))*np.exp(-t*70)*.5
if STYLE=='turku':
    E=float(CFG.get('tempo',0.17)); BAR=9*E
    mk=CFG.get('makam',['hicaz','ussak'][SEED%2])
    SC={'hicaz':[0,1,4,5,7,8,10,12,13,16],'ussak':[0,1.5,3,5,7,8,10,12,13.5,15]}[mk]  # uşşak 2. derece ~ çeyrek ses
    tonic=50+KEY  # D3 civarı
    def nf(deg,oct=0): return 440*2**((tonic+12+SC[deg%len(SC)]+12*oct-69)/12)
    INTRO=CFG['intro']
    # dem: tonik + beşli, yumuşak
    for c in range(int(DUR/BAR)+1):
        add(pad([nf(0,-1),nf(4,-1)],BAR,0.7),c*BAR,0.10)
    # darbuka 2+2+2+3: D . T . D . T k T
    pat=[(0,'D'),(1,'k'),(2,'T'),(4,'D'),(5,'k'),(6,'T'),(7,'k'),(8,'T')]
    nbar=int(DUR/BAR)+1
    # melodi: elle yazılmış özgün türkü cümleleri (derece: 0=karar,4=güçlü). Her ölçü 4 nota (2+2+2+3), son nota uzun.
    PH=[[[4,3,2,3],[2,1,0,1],[2,3,4,5],[4,3,2,2]],[[5,4,3,4],[3,2,1,2],[3,2,1,1],[2,1,1,0]],
        [[0,1,2,3],[4,4,3,4],[5,4,3,2],[3,2,1,0]],[[7,6,5,4],[5,4,3,4],[3,2,1,2],[1,0,1,0]]]
    order=[(SEED+i)%4 for i in range(8)]
    MEL=[n for o in order for bar in PH[o] for n in bar]
    sparse=CFG.get('perc','darbuka'); NEY=CFG.get('ney',False); wi=0
    for b in range(nbar):
        t0=b*BAR; intro=t0<INTRO
        for pos,kind in pat:
            if sparse=='yok': break
            if (intro or sparse=='hafif') and kind=='k': continue
            fn=({'D':davul,'T':cubuk,'k':cubuk} if sparse=='davul' else {'D':dum,'T':tek,'k':ka})[kind]; add(fn(),t0+pos*E,(.45 if kind=='D' else .22 if kind=='T' else .1)*(0.7 if intro else 1),(-.2 if kind=='T' else .1))
        # bağlama ritmi: aksak gruplar 2+2+2+3 → her grubun başında nota, son grupta uzun (tremolo)
        groups=[(0,2),(2,2),(4,2),(6,3)]
        phrase_end=(b%4==3)
        for gi,(gs,gl) in enumerate(groups):
            deg=MEL[wi%len(MEL)]; wi+=1
            long=(gi==3)
            if NEY and long: add(ney(nf(deg,1),gl*E+.5),t0+gs*E,.32,0)
            if CFG.get('zurna') and not intro:
                add(zurna(nf(deg,1),gl*E*.95),t0+gs*E,.30,.05)
                if not long and gi%2==0: add(zurna(nf(deg+1,1),E*.45),t0+(gs+1)*E,.18,.05)
            add(baglama(nf(deg),gl*E+(.25 if long else .1),trem=long and not NEY),t0+gs*E,(.5 if not intro else .4)*(.7 if NEY else 1),(-.15 if gi%2 else .15))
            if not long and gi==1 and b%2==1:  # süsleme: ara nota (ölççü aşırı)
                add(baglama(nf(deg+1),E*.9),t0+(gs+1)*E,.3,.1)
    t=np.arange(N)/SR; out*=np.clip((DUR-t)/1.2,0,1)[:,None]*np.clip(t/0.05,0,1)[:,None]
    for tt in CFG.get('booms',[]): add(boom(),tt,.6)
    for tt in CFG.get('whoosh',[]): add(whoosh(),tt-.25,.8)
    for tt in CFG.get('ticks',[]): add(tick(1600),tt,.2)
    out=out/np.max(np.abs(out)); out=np.tanh(out*1.6)/np.tanh(1.6)*0.85  # akustik tını: hafif sıkıştırma, distorsiyon yok
    w=wave.open(CFG['out'],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',STYLE,mk,KEY,SEED); sys.exit(0)
S=STY[STYLE]; BEAT=S['beat']; INTRO=CFG['intro']
nb=int(DUR/BEAT)+1
# seed'e göre melodi motifi (akor tonlarından)
motif=[int(x) for x in rng.integers(0,4,8)]; octs=[int(x) for x in rng.integers(0,2,8)]
for b in range(nb):
    t=b*BEAT; bar=b//4; pos=b%4; intro=t<INTRO
    root,iv=S['prog'][bar%4]; ch=[mf(root+12+i) for i in iv]
    d=S['drums']
    if d=='four':
        if not intro or pos%2==0: add(kick(),t,.9 if not intro else .6)
        if pos==2 and not intro: add(snare(),t,.5)
        add(hat(),t+BEAT/2,.18,.3)
        if not intro: add(hat(.015),t+BEAT/4,.08,-.3); add(hat(.015),t+3*BEAT/4,.08,-.3)
    elif d=='lofi':
        if pos in (0,) or (pos==2 and rng.random()<.5): add(kick(True),t,.7)
        if pos in (1,3) and not intro: add(snare(),t,.28)
        for k in range(2): add(hat(.02),t+k*BEAT/2+(0.06 if k else 0),.09,.2)
    elif d=='gate':
        add(kick(),t,.8 if not intro else .5)
        if pos in (1,3) and not intro: add(snare(),t,.55); add(clap(),t,.3)
        add(hat(.01),t+BEAT/2,.12,.3)
    elif d=='clap':
        if pos in (0,2): add(kick(True),t,.8)
        if pos in (1,3) and not intro: add(clap(),t,.45)
        add(rim(),t+BEAT*.75,.12,-.4); add(hat(.015),t+BEAT/2,.1,.3)
    elif d=='trap':
        if pos==0 or (pos==2 and b%8==6): add(kick(),t,.85)
        if pos==2 and not intro: add(clap(),t,.5); add(snare(),t,.25)
        n=4 if (b%8==7 and not intro) else 2
        for k in range(n): add(hat(.012),t+k*BEAT/n,.11,.25)
    elif d=='soft':
        if pos==0: add(kick(True),t,.55)
        if pos==2 and not intro: add(rim(),t,.25)
        add(hat(.01),t+BEAT/2,.06,.3)
    elif d=='house':
        add(kick(),t,.85 if not intro else .5)
        if pos in (1,3) and not intro: add(clap(),t,.4)
        add(hat(.04),t+BEAT/2,.2,.25)
    elif d=='tick':
        if pos==0: add(kick(),t,.7)
        add(tick(2200),t,.07,(-1)**b*.4); add(tick(2200),t+BEAT/2,.04)
    # bas
    bs=S['bass']; f=mf(root)
    if bs=='bass': add(bass(f,BEAT*.9),t,.45); add(bass(f,BEAT*.4),t+BEAT/2,.3)
    elif bs=='sub' and pos in (0,2): add(sub808(f,BEAT*1.8),t,.4)
    elif bs=='808' and pos==0: add(sub808(f,BEAT*3.6,glide=(f*1.5 if bar%4==3 else None)),t,.55)
    elif bs=='saw8':
        for k in range(2): add(lp(saw(f,BEAT*.45),8),t+k*BEAT/2,.35)
    elif bs=='offbass': add(bass(f*2,BEAT*.4),t+BEAT/2,.45)
    # melodi/lead
    ld=S['lead']
    if ld and (not intro or ld in ('piano','marimba','rhodes')):
        m=motif[b%8]; nt=mf(root+24+iv[m%len(iv)]+12*octs[b%8])
        if ld=='rhodes' and pos==0: [add(rhodes(c*2,BEAT*3.5),t+i*.02,.12,-.2+i*.2) for i,c in enumerate(ch)]
        if ld=='rhodes' and pos==3 and rng.random()<.6: add(rhodes(nt,BEAT*1.5),t+BEAT/2,.1,.3)
        if ld=='arp':
            for k in range(4): add(saw(ch[(b*4+k+motif[k])%len(ch)]*2,BEAT*.24,cut=6),t+k*BEAT/4,.09,(-1)**k*.3)
        if ld=='marimba':
            add(marimba(nt,BEAT*.9),t,.22,.2)
            if motif[(b+3)%8]>1: add(marimba(mf(root+24+iv[(m+1)%len(iv)]),BEAT*.5),t+BEAT*.5,.16,-.2)
        if ld=='bell' and (pos in (0,3) or motif[b%8]==2): add(bell(nt,BEAT*2),t,.13,.15)
        if ld=='piano':
            for k in range(2): add(piano(ch[(pos*2+k+m)%len(ch)]*2,BEAT*1.2),t+k*BEAT/2,.16,(-1)**k*.25)
        if ld=='stab' and pos in (0,1,3) and (b+motif[pos])%3!=0: [add(lp(saw(c*2,BEAT*.3,cut=10),4),t+BEAT/2,.06) for c in ch]
        if ld=='saw' and pos==0: add(lp(saw(nt/2,BEAT*3,cut=10),12),t,.1)
# pad
padg={'haber':.16,'lofi':.08,'synthwave':.18,'marimba':.07,'trap':.1,'piyano':.1,'house':.1,'gerilim':.2}[STYLE]
for c in range(int(DUR/(4*BEAT))+1):
    root,iv=S['prog'][c%4]
    add(pad([mf(root+12+i) for i in iv],4*BEAT),c*4*BEAT,padg if c*4*BEAT>=INTRO else padg*.6)
if STYLE=='lofi':  # plak cızırtısı
    cr=rng.standard_normal(N)*(rng.random(N)<0.0006)*0.6; out[:,0]+=cr; out[:,1]+=cr
for t in CFG.get('beeps',[]): add(tick(1000),t,.25)
for t in CFG.get('booms',[]): add(boom(),t,.85)
for t in CFG.get('risers',[]): add(riser(.8),t-.8,.8)
for t in CFG.get('whoosh',[]): add(whoosh(),t-.25,1.0)
for i,t in enumerate(CFG.get('ticks',[])): add(tick(1500+(i%4)*200),t,.28,(-1)**i*.3)
for t in CFG.get('pops',[]): add(tick(2400),t,.12)
t=np.arange(N)/SR; out*=np.clip((DUR-t)/1.2,0,1)[:,None]*np.clip(t/0.05,0,1)[:,None]
out=out/np.max(np.abs(out)); out=np.tanh(out*min(4.0,0.16/np.sqrt((out**2).mean())))*0.88  # ses yüksekliği stiller arasında eşit
w=wave.open(CFG['out'],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',STYLE,KEY,SEED)
