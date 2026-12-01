# sound for talk_ad.py: soft chiptune bed, character "voice" blips, SFX. Writes talk.wav
import numpy as np, wave, random
from talk_ad import LINES,SLAM,SHOCK,BADGE,LIST,END,DUR
sr=44100; N=int(sr*DUR); out=np.zeros(N); random.seed(3)
def sq(f,dur,vol=0.1,duty=0.5):
    t=np.arange(int(sr*dur))/sr; w=np.where((t*f)%1<duty,1.0,-1.0)
    return vol*w*np.minimum(1,t/0.005)*np.minimum(1,(dur-t)/0.02)
def tri(f,dur,vol=0.15):
    t=np.arange(int(sr*dur))/sr; return vol*(2*np.abs(2*((t*f)%1)-1)-1)*np.minimum(1,(dur-t)/0.01)
def add(x,start):
    i=int(start*sr); x=x[:max(0,N-i)]; out[i:i+len(x)]+=x
def sweep(f0,f1,dur,vol,decay=3):
    t=np.arange(int(sr*dur))/sr; f=f0+(f1-f0)*t/dur
    return vol*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*decay)
nf=lambda n:440*2**((n-69)/12)
e=60/128/2
mel=[72,0,76,79,0,76,74,0,72,0,74,76,0,74,72,67]; bass=[48,48,53,53,55,55,48,48]
k=0; t=0.0
while t<END-e:
    if mel[k%16]: add(sq(nf(mel[k%16]),e*0.8,0.025,0.25),t)
    if k%2==0: add(tri(nf(bass[(k//2)%8]),e*1.8,0.10),t)
    if k%4==2: add(np.random.randn(int(sr*0.03))*0.03*np.exp(-np.arange(int(sr*0.03))/250),t)
    k+=1; t+=e
for a,b,s,_ in LINES:   # voice blips
    base=170 if s=="R" else 330; t=a+0.05
    while t<b-0.3:
        add(tri(base*random.choice([1,1.12,1.25,0.9,1.33]),0.06,0.16),t); t+=0.085
add(sweep(400,1400,0.25,0.05,2),0.0)
t=np.arange(int(sr*0.7))/sr; add(0.35*np.random.randn(len(t))*np.exp(-t*8)+0.4*np.sin(2*np.pi*55*t)*np.exp(-t*4),SLAM)
for i,n in enumerate([76,79,84]): add(sq(nf(n),0.1,0.08),SLAM+0.15+i*0.08)
add(sweep(200,900,0.25,0.08,0),SHOCK); add(sweep(900,300,0.3,0.06,2),SHOCK+0.25)
add(sq(nf(88),0.4,0.08)*np.exp(-np.arange(int(sr*0.4))/sr*5),BADGE); add(sq(nf(83),0.08,0.08),BADGE-0.08)
for th in LIST: add(sweep(600,1500,0.08,0.07,0),th)
for r in range(2):     # phone ring
    tt=np.arange(int(sr*0.6))/sr; add(0.08*(np.sin(2*np.pi*440*tt)+np.sin(2*np.pi*480*tt))*(np.sin(2*np.pi*20*tt)>0),19.4+r*0.8)
for i,n in enumerate([60,64,67,72,76,79,84]): add(sq(nf(n),0.09,0.08),END+i*0.08)
k=0; t=END+0.7; hero=[72,76,79,76,74,77,81,77]
while t<DUR-e:
    add(sq(nf(hero[k%8]+5),e*0.8,0.03,0.25),t)
    if k%2==0: add(tri(nf([53,53,60,60][(k//2)%4]),e*1.8,0.1),t)
    k+=1; t+=e
t=np.arange(N)/sr; out*=np.minimum(1,(DUR-t)/1.2)
out=out/np.abs(out).max()*0.85
w=wave.open("talk.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
