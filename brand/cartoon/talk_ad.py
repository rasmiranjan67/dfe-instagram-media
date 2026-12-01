# Cartoon talking ad: shop owner (Rahul) + DFE web expert (Priya). Website from Rs 599, 140+ websites in 2026, call +91 84802 67352.
# Reusable: person() draws an original flat cartoon person with talking mouth, blinking, gestures and expressions.
import sys,math,random,subprocess
from common import *
from game import gfill,star,ctext,outline_text,ease,W,H,FPS
DUR=25.5; FLOOR=1590
RX,PX=300,790
SKIN_R,SKIN_P=(176,112,72),(206,142,100)
# (start,end,speaker,text)
LINES=[(0.15,2.7,"R","Customers keep asking for my website..."),
       (2.7,4.4,"P","So get one made!"),
       (4.4,6.6,"R","A website? That costs a LOT!"),
       (6.6,9.2,"P","Starting at just ₹599."),
       (9.2,11.0,"R","WHAT?! Only ₹599?!"),
       (11.0,14.2,"P","Yes! We delivered 140+ websites in 2026."),
       (14.2,15.9,"R","Even for my shop?"),
       (15.9,19.2,"P","Shop site, online store, landing page. We build it!"),
       (19.2,20.9,"R","Calling you right now!")]
END=20.9
SLAM=7.55; SHOCK=9.2; BADGE=11.9; LIST=[16.3,17.1,17.9]
random.seed(5); CONF=[(random.uniform(0,W),random.uniform(-500,0),random.uniform(-150,150),random.uniform(500,900),random.choice([C1,C2,C3,(255,196,0)]),random.uniform(10,22)) for _ in range(160)]
def speaking(t):
    for a,b,s,_ in LINES:
        if a<=t<b: return s,a,b
    return None,0,0
def mouth_open(t,a,b):
    if t>b-0.25: return 0
    return max(0,abs(math.sin((t-a)*17))*0.9+0.1*math.sin(t*41))
def person(img,d,x,floor,t,who,talking=0.0,expr="normal",gesture=0.0,bob=0.0):
    s=1.0; y0=floor-bob
    shirt=(255,176,32) if who=="R" else C1
    skin=SKIN_R if who=="R" else SKIN_P
    pants=NAVY
    # shadow
    d.ellipse((x-130,floor-14,x+130,floor+14),fill=(220,208,238))
    # legs + shoes
    for sg in (-1,1):
        d.rounded_rectangle((x+sg*45-30,y0-230,x+sg*45+30,y0-20),20,fill=pants)
        d.rounded_rectangle((x+sg*45-40+sg*10,y0-34,x+sg*45+40+sg*10,y0),16,fill=(40,30,50))
    # torso
    if who=="P":
        d.rounded_rectangle((x-105,y0-500,x+105,y0-200),60,fill=shirt)
        d.text((x,y0-360),"DFE",font=font(BOLD,62),fill="white",anchor="mm")
    else:
        d.rounded_rectangle((x-115,y0-500,x+115,y0-200),60,fill=shirt)
        d.polygon([(x-30,y0-500),(x+30,y0-500),(x,y0-455)],fill="white")
        for k in range(3): d.ellipse((x-6,y0-430+k*55,x+6,y0-418+k*55),fill=(150,95,10))
    # arms: left arm (viewer's) and right arm; gesture raises the arm toward the other person
    sh_y=y0-470
    toward=1 if who=="R" else -1
    def arm(sx,ang,length=200):
        ex=sx+math.sin(ang)*length; ey=sh_y+math.cos(ang)*length
        d.line((sx,sh_y,ex,ey),fill=shirt,width=56,joint="curve")
        d.line((sx+(ex-sx)*0.55,sh_y+(ey-sh_y)*0.55,ex,ey),fill=skin,width=40)
        d.ellipse((ex-30,ey-30,ex+30,ey+30),fill=skin)
        return ex,ey
    back=-toward
    arm(x+back*100,back*0.18)
    ga=toward*(0.2+gesture*1.9)
    hx,hy=arm(x+toward*100,ga)
    # neck + head
    d.rounded_rectangle((x-28,y0-610,x+28,y0-480),12,fill=skin)
    hy0=y0-700; r=120
    tilt=math.sin(t*3)*4
    hcx,hcy=x+tilt,hy0
    if who=="P":   # long hair behind
        d.rounded_rectangle((hcx-135,hcy-110,hcx+135,hcy+150),70,fill=(30,20,30))
    d.ellipse((hcx-r,hcy-r,hcx+r,hcy+r),fill=skin)
    # ears
    for sg in (-1,1): d.ellipse((hcx+sg*r-22,hcy-10,hcx+sg*r+22,hcy+40),fill=skin)
    if who=="R":
        d.chord((hcx-r-4,hcy-r-14,hcx+r+4,hcy+r-40),180,360,fill=(25,20,25))
        d.rectangle((hcx-r+4,hcy-60,hcx-r+30,hcy-10),fill=(25,20,25)); d.rectangle((hcx+r-30,hcy-60,hcx+r-4,hcy-10),fill=(25,20,25))
    else:
        d.chord((hcx-r-6,hcy-r-12,hcx+r+6,hcy+r-30),180,360,fill=(30,20,30))
        d.pieslice((hcx-r-10,hcy-r-30,hcx+40,hcy+50),180,270,fill=(30,20,30))
    # eyes
    ey=hcy+5; big=expr=="shock"
    blink=(t%3.4)<0.12 and not big
    for sg in (-1,1):
        ex=hcx+sg*44
        if blink: d.line((ex-18,ey,ex+18,ey),fill=NAVY,width=6)
        else:
            rw,rh=(30,36) if big else (20,24)
            d.ellipse((ex-rw,ey-rh,ex+rw,ey+rh),fill="white")
            pr=12 if big else 11; lx=toward*6
            d.ellipse((ex-pr+lx,ey-pr,ex+pr+lx,ey+pr),fill=NAVY)
            d.ellipse((ex-4+lx+3,ey-7,ex+2+lx+3,ey-1),fill="white")
        # eyebrows
        by=ey-(56 if big else 40)
        if expr=="worried": d.line((ex-22,by+(-8 if sg<0 else 8)*-1,ex+22,by+(8 if sg<0 else -8)*-1),fill=(25,20,25),width=9)
        elif expr=="smug": d.line((ex-22,by+(6 if sg<0 else -6),ex+22,by+(-6 if sg<0 else 6)),fill=(25,20,25),width=9)
        else: d.arc((ex-24,by-8,ex+24,by+20),200,340,fill=(25,20,25),width=9)
    if who=="R": d.chord((hcx-40,hcy+38,hcx+40,hcy+70),180,360,fill=(25,20,25))  # mustache
    # cheeks
    for sg in (-1,1): d.ellipse((hcx+sg*72-18,hcy+40,hcx+sg*72+18,hcy+58),fill=(235,120,120) if who=="P" else (200,100,80))
    # mouth
    my=hcy+78
    if expr=="shock": d.ellipse((hcx-26,my-14,hcx+26,my+44),fill=(90,20,40))
    elif talking>0.05:
        h=8+talking*40; d.rounded_rectangle((hcx-30,my-6,hcx+30,my-6+h),14,fill=(90,20,40))
        if h>22: d.ellipse((hcx-16,my-6+h-16,hcx+16,my-6+h-2),fill=(230,90,110))
    elif expr=="worried": d.arc((hcx-26,my,hcx+26,my+30),200,340,fill=(90,20,40),width=7)
    else: d.arc((hcx-34,my-26,hcx+34,my+18),20,160,fill=(90,20,40),width=8)
    return hx,hy
def bg(img,d,t,cam):
    d.rectangle((0,0,W,FLOOR),fill=(246,240,255))
    # shop shelf behind Rahul
    for k in range(3):
        yy=860+k*150; d.rectangle((40-cam,yy,520-cam,yy+16),fill=(205,185,235))
        for j in range(4):
            c=[(255,196,0),C2,(120,200,230),C3][(j+k)%4]
            d.rounded_rectangle((70+j*110-cam,yy-90+((j*37+k*19)%30),150+j*110-cam,yy),10,fill=c)
    # window with clouds on right
    d.rounded_rectangle((620-cam,780,1020-cam,1150),24,fill=(225,240,255),outline=(205,185,235),width=12)
    for k,(cx,cy) in enumerate([(720,880),(900,1000)]):
        ox=(t*20+k*80)%120-60
        for dx,r in ((0,30),(32,40),(66,28)): d.ellipse((cx+ox+dx-r-cam,cy-r,cx+ox+dx+r-cam,cy+r),fill="white")
    # floor
    d.rectangle((0,FLOOR,W,H),fill=(225,212,248)); img.paste(gradient(W,12),(0,FLOOR))
    for i in range(9): d.line((i*140-40,FLOOR+12,i*140-140,H),fill=(210,195,238),width=4)
def bubble(img,d,txt,who,t,a):
    f=font(BOLD,60); maxw=820
    n=max(1,int((t-a)*26)); shown=txt[:n]
    lines=wrap(d,txt,f,maxw)
    lh=78; bw=max(d.textlength(l,font=f) for l in lines)+90; bh=len(lines)*lh+60
    cx=W//2; top=560-bh//2+20
    pop=min(1,(t-a)/0.15);
    if pop<1: bw*=0.85+0.15*pop; bh*=0.85+0.15*pop
    x0,y0,x1,y1=cx-bw/2,top,cx+bw/2,top+bh
    col=(255,176,32) if who=="R" else C1
    tx=RX+60 if who=="R" else PX-60
    d.polygon([(tx-40,y1-6),(tx+40,y1-6),(tx+(30 if who=="R" else -30),y1+95)],fill=col)
    d.rounded_rectangle((x0-8,y0-8,x1+8,y1+8),48,fill=col)
    d.rounded_rectangle((x0,y0,x1,y1),42,fill="white")
    d.polygon([(tx-28,y1-2),(tx+28,y1-2),(tx+(24 if who=="R" else -24),y1+70)],fill="white")
    # typewriter
    used=0; yy=y0+30+lh/2
    for l in lines:
        part=shown[used:used+len(l)]; used+=len(l)+1
        if part:
            lw=d.textlength(l,font=f)
            d.text((cx-lw/2,yy),part,font=f,fill=NAVY,anchor="lm")
        yy+=lh
    name="Rahul, shop owner" if who=="R" else "Priya, DFE Technology"
    nw=d.textlength(name,font=font(BOLD,30))+40
    d.rounded_rectangle((x0+40,y0-30,x0+40+nw,y0+20),25,fill=col)
    d.text((x0+60,y0-5),name,font=font(BOLD,30),fill="white" if who=="P" else NAVY,anchor="lm")
def shake(t):
    for th,amp in ((SLAM,26),(SHOCK,20)):
        if th<=t<th+0.4: k=1-(t-th)/0.4; return int(amp*k*math.sin(t*90)),int(amp*0.7*k*math.cos(t*77))
    return 0,0
def endcard(img,d,t):
    lt=t-END
    img.paste(gradient(W,16),(0,0)); img.paste(gradient(W,16),(0,H-16))
    p=ease(lt/0.4)
    l=logo_at(int(560*(0.85+0.15*p))); img.paste(l,((W-l.width)//2,220),l)
    q=ease((lt-0.2)/0.4)
    if q>0:
        ctext(d,600+int(30*(1-q)),"Professional website",70)
        ctext(d,690+int(30*(1-q)),"starting at just",50,GREY,False)
        s=0.7+0.3*ease((lt-0.35)/0.3)
        grad_text(img,(W//2,830),"₹599",font(BOLD,int(200*s)),anchor="mm")
    q=ease((lt-0.7)/0.4)
    if q>0:
        bw=620; d.rounded_rectangle((W//2-bw/2,960,W//2+bw/2,1030),35,fill=(255,240,243),outline=C3,width=3)
        star(d,W//2-bw/2+45,995,20,C3); ctext(d,995,"140+ websites delivered in 2026",32,NAVY,x=W//2+20)
    q=ease((lt-1.1)/0.4)
    if q>0:
        y=1100+int(40*(1-q))
        d.rounded_rectangle((90,y,W-90,y+230),44,fill=NAVY)
        ctext(d,y+55,"Call / WhatsApp",36,(217,204,240),False)
        ring=math.sin(lt*30)*6 if (lt*1.2)%1<0.4 else 0
        # phone icon
        px,py=200,y+145
        d.rounded_rectangle((px-28+ring,py-48,px+28+ring,py+48),14,fill=C3); d.rounded_rectangle((px-18+ring,py-36,px+18+ring,py+30),6,fill="white")
        d.text((W//2+50,y+145),"+91 84802 67352",font=font(BOLD,70),fill="white",anchor="mm")
    q=ease((lt-1.5)/0.4)
    if q>0:
        gfill(img,(W//2-300,1370,W//2+300,1480),"rr",55); ctext(d,1425,"or DM us \"WEBSITE\"",48,"white")
    ctext(d,1560,"@dfe_technology",44,GREY)
def frame(t):
    img=Image.new("RGB",(W,H),(250,246,255)); d=ImageDraw.Draw(img)
    if t>=END: endcard(img,d,t); return img
    sx,sy=shake(t)
    bg(img,d,t,0)
    sp,a,b=speaking(t)
    # Rahul
    r_expr="worried" if t<6.6 else ("shock" if SHOCK-1.6<t<11.6 else "normal")
    r_talk=mouth_open(t,a,b) if sp=="R" else 0
    r_g=0.0
    if sp=="R": r_g=0.35+0.15*math.sin(t*6)
    if t>=19.2: r_g=0.0
    r_bob=0
    if SHOCK<=t<SHOCK+0.5: r_bob=int(120*math.sin((t-SHOCK)/0.5*math.pi))
    person(img,d,RX+sx,FLOOR+sy,t,"R",r_talk,r_expr,r_g,r_bob)
    if t>=19.2:   # phone at ear
        hx,hy=RX-90+sx,FLOOR-720
        d.rounded_rectangle((hx-30,hy-55,hx+30,hy+55),14,fill=NAVY); d.ellipse((hx-30,hy+20,hx+30,hy+80),fill=SKIN_R)
    # Priya
    p_expr="smug" if 6.6<=t<9.2 else "normal"
    p_talk=mouth_open(t,a,b) if sp=="P" else 0
    p_g=(0.45+0.2*math.sin(t*5)) if sp=="P" else 0.05
    person(img,d,PX+sx,FLOOR+sy,t,"P",p_talk,p_expr,p_g,0)
    # bubble
    if sp: bubble(img,d,[l for l in LINES if l[0]==a][0][3],sp,t,a)
    # top HUD hook / effects (y 200-420)
    if t<2.7:
        q=ease(t/0.3)
        d.text((W//2,270),"No website?",font=font(BOLD,int(110*(0.6+0.4*q))),fill=C3,anchor="mm")
        ctext(d,365,"Watch this...",46,GREY,False)
    if SLAM-0.05<=t<11.0:
        k=ease((t-SLAM)/0.25); s=2.2-1.2*k
        if t>=SLAM:
            gfill(img,(W//2-260,190,W//2+260,440),"rr",60)
            d.text((W//2,315),"₹599",font=font(BOLD,int(180*min(s,1.4))),fill="white",anchor="mm")
            for i in range(8):
                ang=i*math.pi/4+0.3; rr=300+40*math.sin(t*8+i)
                star(d,W//2+math.cos(ang)*rr*1.1,315+math.sin(ang)*rr*0.45,18,(255,196,0))
    if BADGE<=t<14.2:
        k=ease((t-BADGE)/0.3)
        bw=int(820*k)
        if bw>40:
            d.rounded_rectangle((W//2-bw/2,230,W//2+bw/2,380),75,fill=(255,240,243),outline=C3,width=6)
            if k>0.9:
                star(d,W//2-330,305,34,C3)
                ctext(d,285,"140+ WEBSITES",62,NAVY,x=W//2+30); ctext(d,345,"delivered in 2026",36,GREY,False,x=W//2+30)
    if 15.9<=t<19.2:
        items=["Shop websites","Online stores","Landing pages"]
        for i,(th,it) in enumerate(zip(LIST,items)):
            if t>=th:
                k=ease((t-th)/0.25); y=200+i*76; x0=W//2-300-int(80*(1-k))
                d.rounded_rectangle((x0,y,x0+600,y+68),34,fill="white",outline=C1,width=4)
                d.ellipse((x0+12,y+10,x0+60,y+58),fill=(40,180,100))
                d.line((x0+24,y+34,x0+33,y+45,x0+49,y+22),fill="white",width=7)
                d.text((x0+80,y+34),it,font=font(BOLD,40),fill=NAVY,anchor="lm")
    if t>=19.2:
        lt=t-19.2
        for (x0,y0,vx,vy,c,r) in CONF:
            x=x0+vx*lt; y=y0+vy*lt+200*lt*lt
            if y<H: d.rectangle((x,y,x+r,y+r*0.6),fill=c)
    img.paste(gradient(W,16),(0,0))
    return img
TEXTS=[l[3] for l in LINES]+["Rahul, shop owner","Priya, DFE Technology","No website?","Watch this...","₹599","140+ WEBSITES","delivered in 2026",
 "Shop websites","Online stores","Landing pages","Professional website","starting at just","140+ websites delivered in 2026","Call / WhatsApp","+91 84802 67352","or DM us \"WEBSITE\"","@dfe_technology","DFE"]
if __name__=="__main__":
    check_glyphs(TEXTS)
    if len(sys.argv)>1:
        ims=[frame(float(x)) for x in sys.argv[1:]]
        sheet=Image.new("RGB",(360*len(ims),640),"white")
        for i,im in enumerate(ims): sheet.paste(im.resize((360,640)),(360*i,0))
        sheet.save("sheet.jpg",quality=88); sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
     "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","talk_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
