# chiptune + SFX for ai_shopper.py (2026-12-01). Writes ai.wav
import numpy as np, wave
sr=44100; D=22.0; N=int(sr*D); out=np.zeros(N)
def sq(f,dur,vol=0.1,duty=0.5):
    t=np.arange(int(sr*dur))/sr; w=np.where((t*f)%1<duty,1.0,-1.0)
    return vol*w*np.minimum(1,t/0.005)*np.minimum(1,(dur-t)/0.02)
def tri(f,dur,vol=0.15):
    t=np.arange(int(sr*dur))/sr; return vol*(2*np.abs(2*((t*f)%1)-1)-1)*np.minimum(1,(dur-t)/0.02)
def add(x,start):
    i=int(start*sr); x=x[:max(0,N-i)]; out[i:i+len(x)]+=x
def sweep(f0,f1,dur,vol,decay=3):
    t=np.arange(int(sr*dur))/sr; f=f0+(f1-f0)*t/dur
    return vol*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*decay)
nf=lambda n:440*2**((n-69)/12)
e=60/150/2
mel=[72,74,76,79,76,74,72,67,69,72,74,76,74,72,69,67]; bass=[48,48,43,43,45,45,43,43]
hero=[72,76,79,76,74,77,81,77,72,76,79,84,83,79,76,74]; hbass=[48,48,55,55,53,53,55,55]
def music(a,b,m,bs,trans=0,vol=1.0):
    k=0; t=a
    while t<b-e:
        add(sq(nf(m[k%16]+trans),e*0.9,0.05*vol,0.25),t)
        if k%2==0: add(tri(nf(bs[(k//2)%8]+trans),e*1.8,0.16*vol),t)
        if k%4==2: add(np.random.randn(int(sr*0.04))*0.05*vol*np.exp(-np.arange(int(sr*0.04))/300),t)
        k+=1; t+=e
music(0,8.0,mel,bass); music(10.0,17.4,hero,hbass,2); music(17.4,22,hero,hbass,7,0.8)
add(sweep(1500,300,0.6,0.05,2),0.0)                     # robot fly-in whoosh
for k in range(14): add(sq(nf(91+(k%2)*3),0.04,0.03),1.0+k*0.45)   # scanning blips
for th in (3.7,5.3,6.9):                                 # wrong-answer buzzer
    add(sq(110,0.35,0.12)+sq(116,0.35,0.08),th)
add(sq(nf(60),0.15,0.1),8.0); add(sq(nf(55),0.15,0.1),8.17); add(sq(nf(48),0.5,0.1),8.34)  # skipped
add(sweep(300,1800,0.6,0.05,2),9.2)                      # robot leaves
for i,n in enumerate([72,76,79,84]): add(sq(nf(n),0.1,0.1),10.0+i*0.09)   # team joined
for th in (11.6,12.9,14.2):                              # jump + coin
    add(sweep(300,1500,0.15,0.05,0),th-0.7)
    add(sq(nf(83),0.07,0.1),th); add(sq(nf(88),0.25,0.1),th+0.07)
add(sweep(1500,300,0.6,0.05,2),14.9)
for th in (16.0,16.5,17.0): add(sq(nf(84),0.12,0.09),th)  # ding x3
for i,n in enumerate([60,64,67,72,76,79,84,88]): add(sq(nf(n),0.09,0.09),17.4+i*0.08)
t=np.arange(N)/sr; out*=np.minimum(1,(D-t)/1.5)
out=out/np.abs(out).max()*0.8
w=wave.open("ai.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
