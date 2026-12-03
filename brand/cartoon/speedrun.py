# 2026-12-03 Reel: APP SPEEDRUN - "Just a SIMPLE app" -> feature creep crates crush the run -> retry in MVP MODE (catalog, cart, pay) -> launched
# Run from brand/cartoon:  python3 speedrun.py 0.5 4 7 10 14 19   (contact sheet)   |  python3 speedrun.py  (render speedrun_tmp.mp4)
import sys,math,random,subprocess
from common import *
from game import blob,gfill,heart,star,ctext,outline_text,ease,world,W,H,FPS
DUR=21.0; GROUND=1450; MX=330
CRATES=[(2.7,"CHAT"),(3.25,"AR FILTERS"),(3.8,"CRYPTO"),(4.35,"DARK MODE"),(4.9,"SOCIAL FEED"),(5.45,"AI EVERYTHING")]
FAIL=6.2; RETRY=7.9; MVP=8.9
PICKS=[(9.9,"CATALOG"),(10.9,"CART"),(11.9,"PAY")]
LAUNCH=12.9; TIP=15.4; END=17.6
CW,CH=300,84
random.seed(11); CONF=[(random.uniform(0,W),random.uniform(-500,0),random.uniform(-150,150),random.uniform(500,900),random.choice([C1,C2,C3,(255,196,0)]),random.uniform(10,22)) for _ in range(160)]
TUMBLE=[(random.uniform(-700,700),random.uniform(-1100,-500),random.uniform(-400,400)) for _ in CRATES]
_cs={}
def crate(lab):
    if lab in _cs: return _cs[lab]
    im=Image.new("RGBA",(CW+20,CH+20),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((10,10,CW+10,CH+10),16,fill=(52,30,90),outline=C3,width=6)
    d.line((22,22,52,22),fill=(255,196,0),width=6)
    d.text((CW//2+10,CH//2+10),lab,font=font(BOLD,40 if len(lab)<11 else 34),fill="white",anchor="mm")
    _cs[lab]=im; return im
def speed(t):
    if t<FAIL: return 560*(1-0.13*sum(1 for th,_ in CRATES if t>=th))
    if t<MVP: return 0
    if t<LAUNCH: return 900
    return 0
def cam(t):
    # integrate speed numerically (cheap: 1/30 s steps)
    c=0.0; s=0.0
    while s<t: c+=speed(s)/FPS; s+=1/FPS
    return c
def timer(t):
    if t<FAIL: v=t*(1+0.9*sum(1 for th,_ in CRATES if t>=th))
    elif t<MVP: v=99.9
    else: v=min(t-MVP,LAUNCH-MVP)*1.0+0.0
    v=min(v,99.9); return f"{int(v)//60:02d}:{v%60:04.1f}"
def phone(img,d,cx,cy,s,lt):
    w,h=320*s,600*s
    d.rounded_rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),int(50*s),fill=NAVY)
    d.rounded_rectangle((cx-w/2+16*s,cy-h/2+40*s,cx+w/2-16*s,cy+h/2-40*s),int(30*s),fill="white")
    gfill(img,(cx-60*s,cy-h/2+70*s,cx+60*s,cy-h/2+190*s),"rr",int(28*s))
    if s>0.5: d.text((cx,cy-h/2+130*s),"APP",font=font(BOLD,int(40*s)),fill="white",anchor="mm")
    for k,lab in enumerate(["CATALOG","CART","PAY"]):
        y=cy-h/2+240*s+k*95*s
        d.rounded_rectangle((cx-w/2+40*s,y,cx+w/2-40*s,y+70*s),int(20*s),fill=(240,232,252),outline=C2,width=max(1,int(4*s)))
        if s>0.5: d.text((cx,y+35*s),lab,font=font(BOLD,int(32*s)),fill=NAVY,anchor="mm")
def frame(t):
    img=Image.new("RGB",(W,H),(250,246,255)); d=ImageDraw.Draw(img)
    if t>=END:
        img.paste(gradient(W,16),(0,0)); img.paste(gradient(W,16),(0,H-16))
        lt=t-END; p=ease(lt/0.5)
        l=logo_at(int(620*(0.85+0.15*p))); img.paste(l,((W-l.width)//2,280),l)
        q=ease((lt-0.3)/0.5)
        if q>0:
            ctext(d,650+int(30*(1-q)),"Planning an app?",80); ctext(d,745+int(30*(1-q)),"Start with the right core.",50,GREY,False)
        blob(img,d,W//2,1120-int(abs(math.sin(lt*5))*50),t,"idle",0.95,glow=True)
        q=ease((lt-0.8)/0.5)
        if q>0:
            gfill(img,(W//2-380,1210,W//2+380,1370),"rr",80); ctext(d,1290,"DM us \"APP\"",80,"white")
            ctext(d,1450,"Websites  |  Apps  |  Games  |  Marketing",38,GREY,False)
        ctext(d,1560,"@dfe_technology",46,GREY)
        return img
    c=cam(t)
    world(img,d,t,c)
    # shake on each crate landing and on fail
    sx=sy=0
    for th in [x for x,_ in CRATES]+[FAIL]:
        if th<=t<th+0.25: k=1-(t-th)/0.25; sx,sy=int(16*k*math.sin(t*90)),int(12*k*math.cos(t*77))
    # mascot state
    landed=[lab for th,lab in CRATES if t>=th]
    st="run"; my=GROUND; glow=False; sc=1.0
    if t<FAIL:
        n=len(landed); my=GROUND+int(4*n)
        if any(th<=t<th+0.3 for th,_ in CRATES): st="hurt"
        if n>=5: st="hurt"
    elif t<MVP: st="hurt" if t<RETRY else "idle"
    elif t<LAUNCH:
        glow=True
        for th,_ in PICKS:
            if abs(t-th)<0.4: my=GROUND-int(330*(1-((t-th)/0.4)**2))
    else: st="idle"; glow=True
    mx=MX+sx
    if t>=LAUNCH: mx=MX-60
    blob(img,d,mx,my+sy,t,st,1.0,glow=glow)
    # crates stack / falling / tumbling
    top=my+sy-170
    if t<FAIL+1.6:
        for i,(th,lab) in enumerate(CRATES):
            if t<th-0.45: continue
            wob=math.sin(t*7+i)*(4*i) if t<FAIL else 0
            tx=mx-CW//2-10+wob; ty=top-(i+1)*CH+6*i
            if t<th: k=(t-(th-0.45))/0.45; ty=ty-max(150,ty-690)*(1-k)**2
            ang=0
            if t>=FAIL:
                lt=t-FAIL; vx,vy,va=TUMBLE[i]; tx+=vx*lt; ty+=vy*lt+1800*lt*lt; ang=va*lt
            im=crate(lab)
            if ang: im=im.rotate(ang,expand=True,resample=Image.BICUBIC)
            if ty<H: img.paste(im,(int(tx),int(ty)),im)
    # pick blocks
    for th,lab in PICKS:
        bx=MX+900*(th-t)
        if t<th and -150<bx<W+150 and t>=MVP-0.3:
            by=GROUND-330-200+8*math.sin(t*6)
            gfill(img,(bx-75,by-75,bx+75,by+75),"rr",22); d.rounded_rectangle((bx-75,by-75,bx+75,by+75),22,outline=(255,196,0),width=7)
            d.text((bx,by+4),"?",font=font(BOLD,96),fill="white",anchor="mm")
        if th<=t<th+0.9:
            k=(t-th)/0.9; outline_text(d,(MX+120,820-int(100*k)),"+ "+lab,int(70+14*k),C2,"white",8)
    # finish flag + phone
    if LAUNCH-1.0<=t<LAUNCH+0.15:
        fx=MX+900*(LAUNCH-t)+420 if t<LAUNCH else MX+420
        d.rectangle((fx,GROUND-560,fx+14,GROUND),fill=NAVY)
        for r in range(4):
            for q in range(5): d.rectangle((fx+14+q*36,GROUND-560+r*36,fx+50+q*36,GROUND-524+r*36),fill=NAVY if (r+q)%2==0 else "white")
    if t>=LAUNCH:
        lt=t-LAUNCH; s=ease(lt/0.4)
        if s>0.05: phone(img,d,W//2+190,GROUND-430+int(10*math.sin(t*4)),0.95*s,lt)
    # HUD
    hearts=3
    if t<FAIL: hearts=3-min(3,len(landed)//2)
    elif t<MVP: hearts=0
    for i in range(3): heart(d,95+i*78,215,60,C3 if i<hearts else (215,205,230))
    red=(CRATES[1][0]<=t<MVP)
    gfill(img,(W-360,180,W-70,250),"rr",35)
    if red: d.rounded_rectangle((W-360,180,W-70,250),35,fill=C3)
    ctext(d,215,timer(t),40,"white",x=W-215)
    gfill(img,(W//2-150,180,W//2+150,250),"rr",35) if t<MVP else None
    if t<MVP: ctext(d,215,"APP SPEEDRUN",32,"white")
    else:
        d.rounded_rectangle((W//2-150,180,W//2+150,250),35,fill=(255,196,0)); ctext(d,215,"MVP MODE",36,NAVY)
    # captions
    if t<CRATES[0][0]:
        ctext(d,380,"Client:",58,GREY,False)
        q=ease((t-0.15)/0.35); s=0.6+0.4*q+0.03*math.sin(t*9)
        grad_text(img,(W//2,500),"\"Just a SIMPLE app\"",font(BOLD,int(96*s)),anchor="mm")
        ctext(d,620,"Speedrun starts... GO!",54)
    elif t<FAIL:
        ctext(d,380,"Also add...",64,GREY,False)
        grad_text(img,(W//2,490),landed[-1] if landed else "",font(BOLD,100),anchor="mm") if landed else None
        ctext(d,600,f"Features: {len(landed)}",50)
    elif t<RETRY:
        ov=Image.new("RGBA",(W,H),(30,12,58,140)); img.paste(ov,(0,0),ov); d=ImageDraw.Draw(img)
        k=t-FAIL
        outline_text(d,(W//2,470),"RUN FAILED!",int(110+10*math.sin(k*10)),"white",C3,10)
        ctext(d,610,"Over budget. Over time.",58,(255,196,0))
        ctext(d,700,"Zero users yet.",58,"white")
        if k<0.6: outline_text(d,(MX+60,1000-int(80*k)),"OUCH!",int(90+30*k),C3,"white",8)
    elif t<MVP:
        k=ease((t-RETRY)/0.3)
        gfill(img,(W//2-int(470*k),390,W//2+int(470*k),570),"rr",80)
        if k>0.9: ctext(d,480,"RETRY: MVP MODE",76,"white")
        ctext(d,660,"(Minimum Viable Product)",48,GREY,False)
    elif t<LAUNCH:
        ctext(d,380,"Build only what users",58,GREY,False)
        ctext(d,450,"need on day one:",58,GREY,False)
        cur=[lab for th,lab in PICKS if t>=th]
        grad_text(img,(W//2,580)," + ".join(cur) if cur else "...",font(BOLD,84),anchor="mm")
    elif t<TIP:
        lt=t-LAUNCH
        for (x0,y0,vx,vy,cc,r) in CONF:
            x=x0+vx*lt; y=y0+vy*lt+200*lt*lt
            if y<H: d.rectangle((x,y,x+r,y+r*0.6),fill=cc)
        s=ease(lt/0.35)
        grad_text(img,(W//2,400),"APP LAUNCHED!",font(BOLD,max(10,int(116*s))),anchor="mm")
        if lt>0.6:
            gfill(img,(W//2-420,540,W//2+420,700),"rr",40)
            d.text((W//2,585),"ACHIEVEMENT UNLOCKED",font=font(BOLD,38),fill="white",anchor="mm")
            d.text((W//2,650),"Real users, real feedback",font=font(REG,44),fill="white",anchor="mm")
    else:
        lt=t-TIP; q=ease(lt/0.4)
        d.rounded_rectangle((90,360,W-90,760),40,fill="white",outline=C2,width=6)
        ctext(d,430,"PRO TIP",44,C2)
        ctext(d,520+int(20*(1-q)),"Launch the core first.",62)
        ctext(d,600+int(20*(1-q)),"Add features when",58,NAVY,False)
        ctext(d,670+int(20*(1-q)),"real users ask for them.",58,NAVY,False)
    ctext(d,1600,"@dfe_technology",40,(200,190,225))
    img.paste(gradient(W,16),(0,0))
    return img
if __name__=="__main__":
    check_glyphs(["\"Just a SIMPLE app\"","Client:","Speedrun starts... GO!","Also add...","Features: 6","RUN FAILED!","Over budget. Over time.","Zero users yet.","OUCH!","RETRY: MVP MODE","(Minimum Viable Product)","Build only what users","need on day one:","CATALOG + CART + PAY","APP LAUNCHED!","ACHIEVEMENT UNLOCKED","Real users, real feedback","PRO TIP","Launch the core first.","Add features when","real users ask for them.","Planning an app?","Start with the right core.","DM us \"APP\"","Websites  |  Apps  |  Games  |  Marketing","@dfe_technology","APP SPEEDRUN","MVP MODE","00:99.9?"]+[l for _,l in CRATES])
    if len(sys.argv)>1:
        ims=[frame(float(x)) for x in sys.argv[1:]]
        sheet=Image.new("RGB",(360*len(ims),640),"white")
        for i,im in enumerate(ims): sheet.paste(im.resize((360,640)),(360*i,0))
        sheet.save(sys.argv[0].replace(".py","_sheet.jpg") if False else "sheet.jpg",quality=88); sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
     "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","speedrun_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
