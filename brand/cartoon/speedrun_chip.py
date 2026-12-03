# chiptune + SFX for speedrun.py (2026-12-03). Writes speedrun.wav
import numpy as np, wave
sr=44100; D=21.0; N=int(sr*D); out=np.zeros(N); np.random.seed(5)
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
mel=[72,76,79,76,74,77,81,77,72,76,79,84,83,79,76,74]; bass=[48,48,55,55,53,53,55,55]
def music(a,b,trans=0,vol=1.0,bpm=150,slow=None):
    k=0; t=a
    while t<b-0.05:
        e=60/bpm/2*(1+(slow(t) if slow else 0))
        add(sq(nf(mel[k%16]+trans),e*0.9,0.05*vol,0.25),t)
        if k%2==0: add(tri(nf(bass[(k//2)%8]+trans),e*1.8,0.16*vol),t)
        if k%4==2: add(np.random.randn(int(sr*0.04))*0.05*vol*np.exp(-np.arange(int(sr*0.04))/300),t)
        k+=1; t+=e
CR=[2.7,3.25,3.8,4.35,4.9,5.45]
# start beeps + run music that drags as crates pile up
for i,n in enumerate([72,72,84]): add(sq(nf(n),0.12 if i<2 else 0.25,0.09),0.1+i*0.25)
music(0.85,6.2,slow=lambda t:0.12*sum(1 for c in CR if t>=c))
for c in CR:
    add(sweep(1200,500,0.3,0.03),c-0.4)
    t=np.arange(int(sr*0.25))/sr; f=380*np.exp(-t*8); add(0.18*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*6),c)
    add(0.2*np.random.randn(int(sr*0.12))*np.exp(-np.arange(int(sr*0.12))/800),c)
t=np.arange(int(sr*0.7))/sr; add(0.35*np.random.randn(len(t))*np.exp(-t*6)+0.3*np.sin(2*np.pi*55*t)*np.exp(-t*4),6.2)  # crash
for i,n in enumerate([67,64,60,55]): add(sq(nf(n),0.26,0.09),6.6+i*0.28)
for i,n in enumerate([60,64,67,72]): add(sq(nf(n),0.1,0.1),7.9+i*0.09)  # retry
music(8.9,12.9,2,bpm=190)
for th in (9.9,10.9,11.9):
    add(sweep(300,1500,0.15,0.06),th-0.4)
    add(sq(nf(83),0.07,0.1),th); add(sq(nf(88),0.22,0.1),th+0.07)
for i,n in enumerate([60,64,67,72,76,79,84,88]): add(sq(nf(n),0.09,0.09),12.9+i*0.08)
add(sq(nf(84),0.5,0.08),13.6); add(sq(nf(88),0.5,0.06),13.6)
for i in range(8): add(sq(nf(76+i),0.06,0.05),13.7+i*0.07)
music(14.4,21.0,7,0.8)
t=np.arange(N)/sr; out*=np.minimum(1,(D-t)/1.5)
out=out/np.abs(out).max()*0.8
w=wave.open("speedrun.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
