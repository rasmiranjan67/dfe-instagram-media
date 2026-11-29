# chiptune + SFX for boss.py (2026-11-29). Writes boss.wav
import numpy as np, wave
sr=44100; D=22.5; N=int(sr*D); out=np.zeros(N)
def sq(f,dur,vol=0.1,duty=0.5):
    t=np.arange(int(sr*dur))/sr; w=np.where((t*f)%1<duty,1.0,-1.0)
    return vol*w*np.minimum(1,t/0.005)*np.minimum(1,(dur-t)/0.02)
def tri(f,dur,vol=0.15):
    t=np.arange(int(sr*dur))/sr; return vol*(2*np.abs(2*((t*f)%1)-1)-1)*np.minimum(1,(dur-t)/0.02)
def add(x,start):
    i=int(start*sr); x=x[:max(0,N-i)]; out[i:i+len(x)]+=x
def sweep(f0,f1,dur,vol):
    t=np.arange(int(sr*dur))/sr; f=f0+(f1-f0)*t/dur
    return vol*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*3)
nf=lambda n:440*2**((n-69)/12)
e=60/160/2
boss_mel=[69,72,76,75,74,72,71,72,69,72,76,79,78,76,75,76]; boss_bass=[45,45,45,45,41,41,44,44]
hero_mel=[72,76,79,76,74,77,81,77,72,76,79,84,83,79,76,74]; hero_bass=[48,48,55,55,53,53,55,55]
def music(a,b,mel,bass,trans=0,vol=1.0):
    k=0; t=a
    while t<b-e:
        add(sq(nf(mel[k%16]+trans),e*0.9,0.05*vol,0.25),t)
        if k%2==0: add(tri(nf(bass[(k//2)%8]+trans),e*1.8,0.16*vol),t)
        if k%4==2: add(np.random.randn(int(sr*0.04))*0.05*vol*np.exp(-np.arange(int(sr*0.04))/300),t)
        k+=1; t+=e
music(0.35,6.9,boss_mel,boss_bass); music(7.4,13.8,hero_mel,hero_bass,2); music(15.0,22.5,hero_mel,hero_bass,7,0.8)
t=np.arange(int(sr*0.6))/sr; add(0.35*np.random.randn(len(t))*np.exp(-t*7)+0.3*np.sin(2*np.pi*60*t)*np.exp(-t*5),0.35)  # slam
for th in (3.6,5.0,6.4):
    add(sweep(900,300,0.25,0.05),th-0.9)
    t=np.arange(int(sr*0.25))/sr; f=400*np.exp(-t*8); add(0.18*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*6),th)
for i,n in enumerate([67,64,60,55]): add(sq(nf(n),0.12,0.08),6.9+i*0.12)
for i,n in enumerate([72,76,79,84]): add(sq(nf(n),0.1,0.1),7.4+i*0.09)
for th in (9.4,11.2,13.0):
    add(sweep(300,1600,0.3,0.06),th-0.5)
    t=np.arange(int(sr*0.3))/sr; add(0.25*np.random.randn(len(t))*np.exp(-t*14),th)
    add(sq(nf(83),0.07,0.1),th+0.05); add(sq(nf(88),0.2,0.1),th+0.12)
t=np.arange(int(sr*0.8))/sr; add(0.3*np.random.randn(len(t))*np.exp(-t*5),13.8)
for i,n in enumerate([60,64,67,72,76,79,84,88]): add(sq(nf(n),0.09,0.09),14.0+i*0.08)
for i in range(10): add(sq(nf(72+i),0.07,0.05),15.1+i*0.08)
t=np.arange(N)/sr; out*=np.minimum(1,(D-t)/1.5)
out=out/np.abs(out).max()*0.8
w=wave.open("boss.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
