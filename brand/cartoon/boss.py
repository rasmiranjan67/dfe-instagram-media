# 2026-11-29 Reel: BOSS LEVEL - DFE mascot vs "SLOW WEBSITE" boss (free website audit CTA)
import sys,math,random,subprocess
from common import *
from game import blob,gfill,heart,star,ctext,outline_text,ease,W,H,FPS
DUR=22.5; GROUND=1450; MX=250
BX0=790  # boss centre x
BOSS_HITS_ON_MASCOT=[(3.6,"SLOW LOAD"),(5.0,"NOT MOBILE"),(6.4,"NO BUY BUTTON")]
ATTACKS=[(9.4,"SPEED FIX"),(11.2,"MOBILE-READY"),(13.0,"CLEAR CTA")]
BACKUP=7.4; DEFEAT=13.8; END=17.4
random.seed(7); CONF=[(random.uniform(0,W),random.uniform(-500,0),random.uniform(-150,150),random.uniform(500,900),random.choice([C1,C2,C3,(255,196,0)]),random.uniform(10,22)) for _ in range(160)]
def boss(img,d,cx,t,hp,hurt=False,scale=1.0,drop=0.0):
    s=scale; w,h=400*s,520*s; y1=GROUND-6-drop; y0=y1-h
    if s<=0.05: return
    # legs
    for sg in (-1,1): d.rounded_rectangle((cx+sg*110*s-40*s,y1-50*s,cx+sg*110*s+40*s,y1+4),14,fill=(20,8,40))
    body=(cx-w/2,y0,cx+w/2,y1-40*s)
    d.rounded_rectangle(body,int(40*s),fill=(52,30,90) if not hurt else (120,40,90),outline=NAVY,width=int(10*s))
    # browser top bar
    d.rounded_rectangle((body[0]+18*s,y0+18*s,body[2]-18*s,y0+80*s),int(18*s),fill=(225,212,248))
    for k,c in enumerate([C3,(255,196,0),(80,200,120)]): d.ellipse((body[0]+40*s+k*42*s,y0+36*s,body[0]+66*s+k*42*s,y0+62*s),fill=c)
    # spinner on forehead
    scx,scy=cx+90*s,y0+49*s
    for k in range(8):
        a=k*math.pi/4+t*6; r=18*s
        col=lerp((225,212,248),NAVY,k/7)
        d.ellipse((scx+r*math.cos(a)-5*s,scy+r*math.sin(a)-5*s,scx+r*math.cos(a)+5*s,scy+r*math.sin(a)+5*s),fill=col)
    # angry eyes
    ey=y0+170*s
    for sg in (-1,1):
        ex=cx+sg*85*s
        if hurt:
            for a in (1,-1): d.line((ex-26*s,ey-26*s*a,ex+26*s,ey+26*s*a),fill="white",width=int(10*s))
        else:
            d.ellipse((ex-40*s,ey-36*s,ex+40*s,ey+36*s),fill="white")
            d.ellipse((ex-16*s-sg*8*s,ey-12*s,ex+16*s-sg*8*s,ey+20*s),fill=C3)
            d.line((ex-sg*50*s,ey-40*s,ex+sg*45*s,ey-72*s),fill=C3,width=int(16*s))
    # mouth with teeth
    my=y0+270*s
    d.rounded_rectangle((cx-110*s,my,cx+110*s,my+60*s),int(14*s),fill=(20,8,40))
    for k in range(6): d.polygon([(cx-105*s+k*36*s,my),(cx-87*s+k*36*s,my+22*s),(cx-69*s+k*36*s,my)],fill="white")
    # loading bar belly
    by=y0+380*s; bx0,bx1=cx-150*s,cx+150*s
    d.rounded_rectangle((bx0,by,bx1,by+46*s),int(22*s),fill=(225,212,248))
    pct=3 if hp>0 else 100
    fw=(bx1-bx0)*pct/100
    if fw>10: gfill(img,(bx0,by,bx0+fw,by+46*s),"rr",int(22*s))
    d.text((cx,by+80*s),f"LOADING... {pct}%",font=font(BOLD,int(34*s)),fill="white",anchor="mm")
def bosshp(img,d,hp):
    x0,x1,y=470,1010,740
    d.text((x0,y-44),"BOSS: SLOW WEBSITE",font=font(BOLD,34),fill=NAVY,anchor="lm")
    d.rounded_rectangle((x0,y,x1,y+40),20,fill=(225,212,248),outline=NAVY,width=4)
    fw=(x1-x0-8)*hp
    if fw>20: d.rounded_rectangle((x0+4,y+4,x0+4+fw,y+36),16,fill=C3)
def bg(img,d,t):
    for i in range(6):
        cx=(i*420-t*60)%(W+600)-300; cy=560+(i%3)*150
        for dx,r in ((0,50),(50,64),(105,46)): d.ellipse((cx+dx-r,cy-r,cx+dx+r,cy+r),fill=(238,230,252))
    # arena pillars
    for x in (40,W-90):
        d.rectangle((x,1000,x+50,GROUND),fill=(225,212,248),outline=(206,188,240),width=4)
    img.paste(gradient(W,22),(0,GROUND)); d.rectangle((0,GROUND+22,W,H),fill=NAVY)
    for i in range(10): d.rectangle((i*120+20,GROUND+60,i*120+80,GROUND+80),fill=(52,30,90))
def shake(t):
    for th in [0.35]+[a for a,_ in ATTACKS]+[DEFEAT]:
        if th<=t<th+0.35: k=1-(t-th)/0.35; return int(22*k*math.sin(t*90)),int(16*k*math.cos(t*77))
    return 0,0
def frame(t):
    img=Image.new("RGB",(W,H),(250,246,255)); d=ImageDraw.Draw(img)
    if t>=END:
        img.paste(gradient(W,16),(0,0)); img.paste(gradient(W,16),(0,H-16))
        lt=t-END; p=ease(lt/0.5)
        l=logo_at(int(620*(0.85+0.15*p))); img.paste(l,((W-l.width)//2,280),l)
        q=ease((lt-0.3)/0.5)
        if q>0:
            ctext(d,640+int(30*(1-q)),"Is a slow website",70); ctext(d,730+int(30*(1-q)),"your boss level?",70)
        blob(img,d,W//2,1100-int(abs(math.sin(lt*5))*50),t,"idle",0.95,glow=True)
        q=ease((lt-0.8)/0.5)
        if q>0:
            ctext(d,1190,"Get a FREE website audit",56,C2)
            gfill(img,(W//2-420,1250,W//2+420,1410),"rr",80); ctext(d,1330,"DM us \"WEBSITE\"",76,"white")
            ctext(d,1480,"Websites  |  Apps  |  Games  |  Marketing",38,GREY,False)
        ctext(d,1580,"@dfe_technology",46,GREY)
        return img
    bg(img,d,t)
    # state
    hearts=3
    for th,_ in BOSS_HITS_ON_MASCOT:
        if t>=th: hearts-=1
    hearts=max(hearts,0)
    if t>=BACKUP: hearts=3
    hp=1.0
    for th,_ in ATTACKS:
        if t>=th: hp-=1/3
    hp=max(0,hp)
    mstate="run" if 2.3<=t<3.2 or t>=BACKUP else "idle"
    for th,_ in BOSS_HITS_ON_MASCOT:
        if th<=t<th+0.5: mstate="hurt"
    my=GROUND
    if 6.9<=t<BACKUP: mstate="hurt"
    for th,_ in ATTACKS:
        if th-0.7<=t<th-0.1: my=GROUND-int(300*(1-((t-th+0.4)/0.3)**2)) if abs(t-th+0.4)<0.3 else GROUND
    bhurt=any(th<=t<th+0.5 for th,_ in ATTACKS)
    # boss entrance / defeat
    if t<0.35: drop=1400*(1-t/0.35)**2
    else: drop=0
    bscale=1.0
    if t>=DEFEAT: bscale=max(0,1-(t-DEFEAT)/0.6)
    sx,sy=shake(t)
    if bscale>0: boss(img,d,BX0+sx,t,hp,bhurt or t>=DEFEAT,bscale,drop)
    if t>=DEFEAT and t<DEFEAT+1.0:
        k=(t-DEFEAT)
        for a in range(12):
            ang=a*math.pi/6; r=80+500*k
            d.ellipse((BX0+r*math.cos(ang)-30,1150+r*math.sin(ang)-30,BX0+r*math.cos(ang)+30,1150+r*math.sin(ang)+30),fill=(225,212,248))
    mx=MX+sx
    blob(img,d,mx,my,t,mstate,1.0,glow=(BACKUP<=t<DEFEAT))
    # boss projectiles (loading spinners) to mascot
    for th,lab in BOSS_HITS_ON_MASCOT:
        if th-0.9<=t<th:
            k=(t-(th-0.9))/0.9; px=BX0-200+(MX+60-(BX0-200))*k; py=1180+40*math.sin(k*math.pi)
            d.rounded_rectangle((px-150,py-45,px+150,py+45),30,fill=NAVY,outline=C3,width=6)
            d.text((px,py),lab,font=font(BOLD,38 if len(lab)<11 else 32),fill="white",anchor="mm")
        if th<=t<th+0.6:
            k=(t-th)/0.6; outline_text(d,(MX+40,1000-int(80*k)),"OUCH!",int(90+30*k),C3,"white",8)
    # mascot attacks
    for th,lab in ATTACKS:
        if th-0.5<=t<th:
            k=(t-(th-0.5))/0.5; px=MX+80+(BX0-MX-80)*k; py=1150-80*math.sin(k*math.pi)
            gfill(img,(px-70,py-70,px+70,py+70)); d.ellipse((px-70,py-70,px+70,py+70),outline=(255,196,0),width=8); star(d,px,py,42,"white")
        if th<=t<th+0.8:
            k=(t-th)/0.8
            outline_text(d,(BX0,875-int(15*k)),"-33 HP",int(80+16*k),C3,"white",8)
    # HUD
    for i in range(3): heart(d,95+i*78,215,60,C3 if i<hearts else (215,205,230))
    gfill(img,(W-330,180,W-70,250),"rr",35); ctext(d,215,"BOSS LEVEL",36,"white",x=W-200)
    if bscale>0 and t>=0.35 and not (6.9<=t<BACKUP): bosshp(img,d,hp)
    # captions
    if t<2.3:
        q=ease((t-0.3)/0.4)
        ctext(d,390,"Every small business",60,GREY,False)
        ctext(d,465,"meets this boss:",60,GREY,False)
        if q>0:
            s=0.6+0.4*q+0.03*math.sin(t*9)
            grad_text(img,(W//2,600),"SLOW WEBSITE",font(BOLD,int(118*s)),anchor="mm")
    elif t<BACKUP-0.5:
        ctext(d,400,"Its attacks hit",64); ctext(d,480,"your customers...",64)
    elif t<BACKUP+1.4:
        ov=Image.new("RGBA",(W,H),(30,12,58,150)) if t<BACKUP else None
        if ov: img.paste(ov,(0,0),ov); d=ImageDraw.Draw(img)
        if t<BACKUP:
            outline_text(d,(W//2,520),"1 HEART LEFT!",110,"white",C3,10)
            if (t*3)%1<0.65: ctext(d,680,"CALL FOR BACKUP?",64,(255,196,0))
        else:
            k=ease((t-BACKUP)/0.3)
            gfill(img,(W//2-int(450*k),380,W//2+int(450*k),540),"rr",70)
            if k>0.9: ctext(d,460,"TEAM DFE JOINED!",76,"white")
    elif t<DEFEAT:
        ctext(d,410,"Combo attack:",60,GREY,False)
        cur=[lab for th,lab in ATTACKS if t>=th-0.5]
        if cur: grad_text(img,(W//2,520),cur[-1],font(BOLD,104),anchor="mm")
    else:
        lt=t-DEFEAT
        for (x0,y0,vx,vy,c,r) in CONF:
            x=x0+vx*lt; y=y0+vy*lt+200*lt*lt
            if y<H: d.rectangle((x,y,x+r,y+r*0.6),fill=c)
        s=ease(lt/0.35)
        grad_text(img,(W//2,470),"BOSS DEFEATED!",font(BOLD,max(10,int(122*s))),anchor="mm")
        if lt>0.7:
            gfill(img,(W//2-430,620,W//2+430,780),"rr",40)
            d.text((W//2,665),"ACHIEVEMENT UNLOCKED",font=font(BOLD,38),fill="white",anchor="mm")
            d.text((W//2,730),"Website loads fast",font=font(REG,44),fill="white",anchor="mm")
        if lt>1.3:
            bx0,bx1,by=W//2-300,W//2+300,1000
            f=min(1,(lt-1.3)/0.8)
            d.rounded_rectangle((bx0,by,bx1,by+56),28,fill=(225,212,248))
            if f>0.05: gfill(img,(bx0,by,bx0+(bx1-bx0)*f,by+56),"rr",28)
            ctext(d,by+110,f"LOADED {int(f*100)}%",56)
    ctext(d,1620,"@dfe_technology",40,(200,190,225))
    img.paste(gradient(W,16),(0,0))
    return img
if __name__=="__main__":
    check_glyphs(["SLOW WEBSITE","Every small business","meets this boss:","OUCH!","-33 HP","1 HEART LEFT!","CALL FOR BACKUP?","TEAM DFE JOINED!","BOSS DEFEATED!","ACHIEVEMENT UNLOCKED","LOADED 100%","DM us \"WEBSITE\"","Websites  |  Apps  |  Games  |  Marketing","LOADING... 3%"]+[l for _,l in ATTACKS+BOSS_HITS_ON_MASCOT])
    if len(sys.argv)>1:
        ims=[frame(float(x)) for x in sys.argv[1:]]
        sheet=Image.new("RGB",(270*len(ims),480),"white")
        for i,im in enumerate(ims): sheet.paste(im.resize((270,480)),(270*i,0))
        sheet.save("sheet.jpg",quality=88); sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
     "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","boss_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
