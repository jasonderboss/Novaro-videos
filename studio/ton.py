"""Stimme, Wortzeiten und Musik. Aufruf: ton.py skript.json arbeitsordner"""
import sys,json,re,os,glob,zlib,numpy as np,soundfile as sf
from piper_tts import PiperVoice,SynthesisConfig
W=os.environ.get('NOVARO_WORK','/tmp/nv')
src,out=sys.argv[1:3];S=json.load(open(src));os.makedirs(out,exist_ok=True)
on=glob.glob(W+'/tts/high/*/*.onnx')[0]
V=PiperVoice.load(on,config_path=on+'.json');TEMPO=float(os.environ.get('TEMPO') or S.get('tempo',1.03))
cfg=SynthesisConfig(length_scale=TEMPO,noise_scale=.6)
SR=V.config.sample_rate
TOK=re.compile(r'\{([^|}]+)\|([^}]+)\}')          # {Anzeige|Aussprache}
def say(p):
  x=np.concatenate([k.audio_float_array for k in V.synthesize(p,cfg)]);nz=np.where(abs(x)>.012)[0]
  return x[max(0,nz[0]-int(.02*SR)):nz[-1]+int(.06*SR)]
clips=[];cur=.12;scenes=[]
for i,s in enumerate(S['szenen']):
  st=cur;words=[]
  prot=TOK.sub(lambda m:m.group(0).replace(' ','\x01').replace('.','\x02').replace(',','\x03').replace(':','\x04'),s['sag'])
  for p in re.findall(r'[^.:?!]+[.:?!]+',prot):
    p=p.strip().replace('\x02','.').replace('\x03',',').replace('\x04',':')
    toks=[]
    for w in p.split(' '):
      w=w.replace('\x01',' ');m=TOK.search(w)
      toks.append((w[:m.start()]+m.group(1)+w[m.end():],w[:m.start()]+m.group(2)+w[m.end():]) if m else (w,w))
    x=say(' '.join(t[1] for t in toks));d=len(x)/SR;clips.append((cur,x))
    wt=[len(t[1])+1.5+(3 if t[1].endswith(',') else 0) for t in toks];u=cur
    for j,(t,q) in enumerate(zip(toks,wt)):
      e=u+d*q/sum(wt);words.append(dict(w=t[0],a=round(u,3),b=round(e,3),end=j==len(toks)-1 or t[0].endswith(',')));u=e
    cur+=d+.16
  cur+=s.get('pause',.32)-.16
  if i==len(S['szenen'])-1:cur+=.9
  scenes.append(dict(start=round(st,3),end=round(cur,3),words=words,bild=s['bild']))
D=cur
# Ziel: über 61 s (Creator Rewards verlangt mehr als 1 Minute). Zu kurz -> einmal etwas langsamer sprechen.
if D<61 and 'TEMPO' not in os.environ:
  t=TEMPO*67/D
  if t<=1.3:
    t=min(t,1.12);os.environ['TEMPO']=str(t);os.execv(sys.executable,[sys.executable]+sys.argv)
if not 61<=D<=90:sys.exit('LÄNGE %.1f s passt nicht (61 bis 90 s). Text im Skript ergänzen oder kürzen.'%D)
y=np.zeros(int(D*SR)+SR//10,np.float32)
for s,x in clips:i=int(s*SR);y[i:i+len(x)]+=x
sf.write(out+'/vo.wav',y/abs(y).max()*.9,SR)
json.dump(dict(dur=D,thema=S['thema'],nr=S['nr'],quelle=S.get('quelle',''),scenes=scenes),open(out+'/tl.json','w'),ensure_ascii=False)
open(out+'/tl.js','w').write('window.DATA='+open(out+'/tl.json').read())
# Musik: je Thema andere Akkorde und anderes Tempo, je Video andere Melodie
sr=44100;n=int(D*sr);rng=np.random.default_rng(zlib.crc32(S['id'].encode()))
ST={'Motivation':(116,[55,43.65,65.41,49],0),'Disziplin':(100,[41.2,41.2,49,46.25],1),'Ernährung':(108,[58.27,49,65.41,43.65],2),'Übungen':(124,[49,49,58.27,43.65],0),'Gym':(140,[46.25,46.25,36.71,41.2],3)}
bpm,roots,drum=ST[S['thema']];b=60/bpm;m=np.zeros(n+sr*2)
def tt(d):return np.arange(int(d*sr))/sr
def add(t,x,g):
  i=int(t*sr)
  if 0<=i<n:m[i:i+len(x)]+=x[:len(m)-i]*g
def nz(k):return np.diff(rng.standard_normal(k+1))
def bass(f,d):t=tt(d);return sum(np.sin(2*np.pi*f*q*t)/q for q in range(1,6))*np.exp(-t*5)*np.minimum(1,t*200)
def pl(f):t=tt(.5);return(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*np.minimum(1,t*300)
k=tt(.32);kick=np.sin(2*np.pi*(48*k+102*(1-np.exp(-k*32))/32))*np.exp(-k*9)
h=tt(.05);hat=nz(len(h))*np.exp(-h*90);c=tt(.2);clap=nz(len(c))*np.exp(-c*22)
KP=[[0,1,2,3],[0,1.5,2],[0,1,2,3],[0,.75,2.5]][drum];CP=[[1,3],[1,3],[1,3],[2]][drum];BP=[[0,.5,.75,1.5,2,2.5,3,3.5],[0,.75,2,2.75],[0,1.5,2,3.5],[0,.75,1.5,2.5,3.25]][drum]
scale=[0,3,5,7,10,12,15];mel=[[int(rng.choice(scale)) for _ in range(8)] for _ in range(2)]
sc=scenes;q0=sc[min(1,len(sc)-1)]['start'];brk=sc[int(len(sc)*.55)]
# Einstieg (Bildtyp hook): Musik sofort da, Schlag auf jeden Schnitt
hits=[]
norm=lambda w:re.sub(r'[^a-zäöüß0-9]','',w.lower())
def at(s,k):
  w,_,z=k.partition('/');f=[x for x in s['words'] if norm(x['w']).startswith(norm(w))]
  if len(f)<int(z or 1):sys.exit('Stichwort fehlt: '+k)
  return f[int(z or 1)-1]['a']-.05
for s in sc:
  if s['bild']['typ']!='hook':continue
  for j,x in enumerate(s['bild']['takte']):
    hits.append((at(s,x['k']) if j else s['start']-.1,.5))
    if 'stempel' in x:hits.append((at(s,x['stempel']['k']),.9))
if sc[0]['bild']['typ']=='hook':q0=0
bt=tt(.7);boom=np.sin(2*np.pi*(38*bt+130*(1-np.exp(-bt*22))/22))*np.exp(-bt*5)+.35*nz(len(bt))*np.exp(-bt*30)
for a,g in hits:add(max(0,a),boom,g*1.5)
t=0.;bar=0
while t<D-1:
  f=roots[bar%4];quiet=t<q0-.1 or brk['start']<=t<brk['end']
  for p in KP if not quiet else[0]:add(t+p*b,kick,.75 if not quiet else .5)
  if not quiet:
    for p in CP:add(t+p*b,clap,.13)
    for p in range(8):add(t+p*b/2,hat,.10 if p%2 else .05)
  for p in BP if not quiet else[0,2]:add(t+p*b,bass(f,.4),.2)
  for j,s in enumerate(mel[(bar//2)%2]):add(t+j*b/2,pl(f*4*2**(s/12)),.06)
  t+=4*b;bar+=1
wn=rng.standard_normal(int(.35*sr));wn=np.convolve(wn,np.ones(9)/9,'same')*np.sin(np.pi*np.arange(len(wn))/len(wn))**2
for s in sc[1:]:add(s['start']-.2,wn,.5)
m=np.tanh(m[:n]*1.1)*np.minimum(1,(D-np.arange(n)/sr)/.8);sf.write(out+'/mu.wav',m*.7,sr)
print('Länge %.1f s'%D)
