# 2026-12-01 Reel: "POV: an AI shopping bot checks your website" - gets SKIPPED, DFE upgrades the site, added to shortlist.
# Reusable: bot() draws DFE's original "AI shopper" robot; shop_panel() draws a mock shop website in before/after states.
import sys,math,random,subprocess
from common import *
from game import blob,gfill,heart,star,ctext,outline_text,ease,W,H,FPS
DUR=22.0; GROUND=1450; MX=215
PX0,PY0,PX1,PY1=420,930,1030,GROUND   # shop website panel
BOTX,BOTY=745,700
FAILS=[(3.7,"PRICE?"),(5.3,"IN STOCK?"),(6.9,"STILL LOADING?")]
SKIP=8.0; LEAVE=9.2; CONT=10.0
FIXES=[(11.6,"CLEAR PRICES"),(12.9,"STOCK STATUS"),(14.2,"FAST + MOBILE")]
RETURN=14.9; PASS=[16.0,16.5,17.0]; WIN=17.4; END=19.2
random.seed(11); CONF=[(random.uniform(0,W),random.uniform(-500,0),random.uniform(-150,150),random.uniform(500,900),random.choice([C1,C2,C3,(255,196,0)]),random.uniform(10,22)) for _ in range(160)]
LIGHT=(225,212,248)
def alpha_poly(img,pts,col,a):
    m=Image.new("L",img.size,0); ImageDraw.Draw(m).polygon(pts,fill=a)
    img.paste(Image.new("RGB",img.size,col),(0,0),m)
def tick(d,cx,cy,s,col=(40,180,100),w=None):
    w=w or max(4,int(s*0.22)); d.line((cx-s*0.5,cy,cx-s*0.15,cy+s*0.38,cx+s*0.55,cy-s*0.45),fill=col,width=w,joint="curve")
def cross(d,cx,cy,s,col=C3,w=None):
    w=w or max(4,int(s*0.22))
    d.line((cx-s/2,cy-s/2,cx+s/2,cy+s/2),fill=col,width=w); d.line((cx-s/2,cy+s/2,cx+s/2,cy-s/2),fill=col,width=w)
def bot(img,d,cx,cy,t,mood="scan",s=1.0):
    cy=cy+12*math.sin(t*4)*s
    # jet flames
    for sg in (-1,1):
        fx=cx+sg*55*s; fl=40*s+12*s*math.sin(t*40+sg)
        d.polygon([(fx-20*s,cy+150*s),(fx+20*s,cy+150*s),(fx,cy+150*s+fl)],fill=(255,196,0))
        d.polygon([(fx-10*s,cy+150*s),(fx+10*s,cy+150*s),(fx,cy+150*s+fl*0.6)],fill=C3)
    # body
    d.rounded_rectangle((cx-95*s,cy+50*s,cx+95*s,cy+155*s),int(30*s),fill=(52,30,90),outline=NAVY,width=int(6*s))
    d.rounded_rectangle((cx-70*s,cy+78*s,cx+70*s,cy+128*s),int(14*s),fill=LIGHT)
    d.text((cx,cy+103*s),"AI SHOPPER",font=font(BOLD,int(24*s)),fill=NAVY,anchor="mm")
    # arms + shopping bag
    wave_=math.sin(t*6)*10*s if mood=="happy" else 0
    d.line((cx-95*s,cy+90*s,cx-150*s,cy+140*s-wave_),fill=NAVY,width=int(12*s))
    d.line((cx+95*s,cy+90*s,cx+150*s,cy+130*s),fill=NAVY,width=int(12*s))
    bx,by=cx+150*s,cy+130*s
    d.arc((bx-24*s,by-10*s,bx+24*s,by+30*s),180,360,fill=NAVY,width=int(6*s))
    gfill(img,(bx-40*s,by+10*s,bx+40*s,by+85*s),"rr",int(10*s))
    # antenna
    d.line((cx,cy-95*s,cx,cy-140*s),fill=NAVY,width=int(8*s))
    on=(t*3)%1<0.5
    d.ellipse((cx-16*s,cy-160*s,cx+16*s,cy-128*s),fill=C3 if on else C2)
    # head
    d.rounded_rectangle((cx-130*s,cy-100*s,cx+130*s,cy+60*s),int(46*s),fill=NAVY)
    gfill(img,(cx-130*s,cy-100*s,cx+130*s,cy-88*s),"rr",int(6*s))
    d.rounded_rectangle((cx-108*s,cy-78*s,cx+108*s,cy+40*s),int(32*s),fill=(20,8,40))
    ey=cy-22*s
    for sg in (-1,1):
        ex=cx+sg*48*s
        if mood=="happy":
            d.arc((ex-28*s,ey-20*s,ex+28*s,ey+30*s),200,340,fill=(120,255,190),width=int(10*s))
        elif mood=="no":
            cross(d,ex,ey,40*s,C3,int(10*s))
        else:
            look=math.sin(t*5)*10*s if mood=="scan" else 0
            d.rounded_rectangle((ex-20*s+look,ey-26*s,ex+20*s+look,ey+26*s),int(12*s),fill=(120,220,255))
    if mood=="happy": d.arc((cx-30*s,cy-4*s,cx+30*s,cy+30*s),20,160,fill=(120,255,190),width=int(7*s))
    elif mood=="no": d.line((cx-26*s,cy+20*s,cx+26*s,cy+20*s),fill=C3,width=int(7*s))
    else: d.line((cx-18*s,cy+18*s,cx+18*s,cy+18*s),fill=(120,220,255),width=int(6*s))
def shop_panel(img,d,t,fixed,greyed=False):
    """fixed: set of fixes applied (0 prices, 1 stock, 2 speed)."""
    x0,y0,x1,y1=PX0,PY0,PX1,PY1
    d.rounded_rectangle((x0,y0,x1,y1+30),36,fill="white",outline=NAVY,width=8)
    d.rounded_rectangle((x0+8,y0+8,x1-8,y0+80),28,fill=LIGHT)
    for k,c in enumerate([C3,(255,196,0),(80,200,120)]): d.ellipse((x0+30+k*38,y0+32,x0+54+k*38,y0+56),fill=c)
    d.rounded_rectangle((x0+150,y0+26,x1-30,y0+62),18,fill="white")
    d.text((x0+170,y0+44),"yourshop.in",font=font(REG,26),fill=GREY,anchor="lm")
    cw=(x1-x0-60)//2
    for i in range(2):
        cx0=x0+20+i*(cw+20); cy0=y0+105
        d.rounded_rectangle((cx0,cy0,cx0+cw,cy0+400),22,fill=(248,244,255),outline=LIGHT,width=4)
        # product image
        d.rounded_rectangle((cx0+16,cy0+16,cx0+cw-16,cy0+190),16,fill=LIGHT)
        if 2 in fixed or i==1:
            # simple product illustration: a sneaker-ish shape / a mug
            px,py=cx0+cw//2,cy0+105
            if i==0:
                d.rounded_rectangle((px-80,py-10,px+80,py+40),24,fill=C2); d.rounded_rectangle((px-80,py-50,px+10,py+20),30,fill=C2)
                d.rectangle((px-84,py+34,px+84,py+50),fill="white")
            else:
                d.rounded_rectangle((px-50,py-55,px+40,py+55),16,fill=C1); d.arc((px+15,py-30,px+75,py+30),270,90,fill=C1,width=14)
        else:
            sx,sy=cx0+cw//2,cy0+103
            for k in range(8):
                a=k*math.pi/4+t*6; r=34; col=lerp(LIGHT,NAVY,k/7)
                d.ellipse((sx+r*math.cos(a)-9,sy+r*math.sin(a)-9,sx+r*math.cos(a)+9,sy+r*math.sin(a)+9),fill=col)
        d.rounded_rectangle((cx0+16,cy0+210,cx0+cw-40,cy0+232),11,fill=(215,205,230))
        d.rounded_rectangle((cx0+16,cy0+246,cx0+cw-100,cy0+266),10,fill=(230,222,242))
        if 0 in fixed:
            d.text((cx0+18,cy0+310),["₹1,499","₹399"][i],font=font(BOLD,46),fill=NAVY,anchor="lm")
        else:
            d.text((cx0+18,cy0+310),"DM for price",font=font(BOLD,30),fill=GREY,anchor="lm")
        if 1 in fixed:
            d.rounded_rectangle((cx0+16,cy0+345,cx0+180,cy0+385),20,fill=(40,180,100))
            d.text((cx0+98,cy0+365),"In stock",font=font(BOLD,24),fill="white",anchor="mm")
        else:
            d.rounded_rectangle((cx0+16,cy0+345,cx0+180,cy0+385),20,fill=(230,222,242))
            d.text((cx0+98,cy0+365),"???",font=font(BOLD,24),fill=GREY,anchor="mm")
    if greyed:
        ov=Image.new("L",(x1-x0,y1-y0+30),120); img.paste(Image.new("RGB",ov.size,(60,50,80)),(x0,y0),ov)
def bg(img,d,t):
    for i in range(6):
        cx=(i*420-t*50)%(W+600)-300; cy=600+(i%3)*130
        for dx,r in ((0,50),(50,64),(105,46)): d.ellipse((cx+dx-r,cy-r,cx+dx+r,cy+r),fill=(238,230,252))
    img.paste(gradient(W,22),(0,GROUND)); d.rectangle((0,GROUND+22,W,H),fill=NAVY)
    for i in range(10): d.rectangle((i*120+20,GROUND+60,i*120+80,GROUND+80),fill=(52,30,90))
def shake(t):
    for th in [a for a,_ in FAILS]+[SKIP]:
        if th<=t<th+0.35: k=1-(t-th)/0.35; return int(20*k*math.sin(t*90)),int(14*k*math.cos(t*77))
    return 0,0
def beam(img,t,bx,by,good):
    sweep=(math.sin(t*5)+1)/2
    yy=PY0+100+sweep*(PY1-PY0-140)
    alpha_poly(img,[(bx-40,by+10),(bx+40,by+10),(PX1-20,yy+30),(PX0+20,yy+30)],(120,255,190) if good else (120,220,255),70)
    ImageDraw.Draw(img).line((PX0+20,yy+30,PX1-20,yy+30),fill=(40,180,100) if good else (60,160,230),width=6)
def bubble(img,d,x,y,txt,col=NAVY):
    f=font(BOLD,60 if len(txt)<10 else 50); w=d.textlength(txt,font=f)+70
    d.rounded_rectangle((x-w/2,y-60,x+w/2,y+60),40,fill="white",outline=col,width=7)
    d.polygon([(x+w/2-110,y+50),(x+w/2-40,y+50),(x+w/2-20,y+105)],fill="white")
    d.line((x+w/2-110,y+56,x+w/2-20,y+105,x+w/2-40,y+56),fill=col,width=7)
    d.text((x,y),txt,font=f,fill=col,anchor="mm")
def endcard(img,d,t):
    img.paste(gradient(W,16),(0,0)); img.paste(gradient(W,16),(0,H-16))
    lt=t-END; p=ease(lt/0.5)
    l=logo_at(int(600*(0.85+0.15*p))); img.paste(l,((W-l.width)//2,250),l)
    q=ease((lt-0.3)/0.5)
    if q>0:
        ctext(d,610+int(30*(1-q)),"AI shoppers are here.",66,GREY,False)
        grad_text(img,(W//2,710+int(30*(1-q))),"Is your website ready?",font(BOLD,72),anchor="mm")
    blob(img,d,360,1120-int(abs(math.sin(lt*5))*40),t,"idle",0.95,glow=True)
    bot(img,d,720,930,t,"happy",0.6)
    q=ease((lt-0.8)/0.5)
    if q>0:
        ctext(d,1200,"Get a FREE website audit",58,C2)
        gfill(img,(W//2-420,1260,W//2+420,1420),"rr",80); ctext(d,1340,"DM us \"WEBSITE\"",76,"white")
        ctext(d,1490,"Websites  |  Apps  |  Games  |  Marketing",38,GREY,False)
    ctext(d,1590,"@dfe_technology",46,GREY)
def frame(t):
    img=Image.new("RGB",(W,H),(250,246,255)); d=ImageDraw.Draw(img)
    if t>=END: endcard(img,d,t); return img
    bg(img,d,t); sx,sy=shake(t)
    fixed={i for i,(th,_) in enumerate(FIXES) if t>=th}
    shop_panel(img,d,t,fixed,greyed=(SKIP<=t<CONT))
    d=ImageDraw.Draw(img)
    # ---- robot position / mood
    if t<0.6: bx=W+200-(W+200-BOTX)*ease(t/0.6); mood="scan"
    elif t<LEAVE: bx=BOTX; mood="no" if t>=SKIP else "scan"
    elif t<RETURN: bx=BOTX+(W+300-BOTX)*ease((t-LEAVE)/0.6); mood="no"
    else: bx=W+300-(W+300-BOTX)*ease((t-RETURN)/0.6); mood="happy" if t>=WIN else "scan"
    by=BOTY
    scanning=(1.0<=t<SKIP) or (RETURN+0.6<=t<WIN)
    if scanning: beam(img,t,bx+sx,by+sy,t>=RETURN); d=ImageDraw.Draw(img)
    if bx<W+250: bot(img,d,bx+sx,by+sy,t,mood)
    # fail checks
    for th,lab in FAILS:
        if th-0.9<=t<th+0.6: bubble(img,d,330,560,lab)
        if th<=t<th+0.6:
            k=(t-th)/0.6; cross(d,PX0+300,PY0+300,180+40*k,C3,30)
            outline_text(d,(MX,1150-int(80*k)),"OUCH!",int(80+26*k),C3,"white",8)
    # pass checks
    for i,th in enumerate(PASS):
        if th<=t<WIN+0.2:
            tick(d,PX0+120+i*190,PY0+260,120,(40,180,100),24)
    # mascot
    mstate="idle"; my=GROUND
    for th,_ in FAILS:
        if th<=t<th+0.55: mstate="hurt"
    if SKIP<=t<CONT: mstate="hurt"
    if CONT<=t<11.0: mstate="run"
    for th,_ in FIXES:
        if th-0.7<=t<th-0.1:
            k=(t-(th-0.7))/0.6; my=GROUND-int(260*math.sin(k*math.pi)); mstate="run"
    if t>=WIN: my=GROUND-int(abs(math.sin((t-WIN)*6))*90); mstate="idle"
    blob(img,d,MX+sx,my,t,mstate,1.0,glow=(CONT<=t<RETURN))
    # power-up coins flying into the website
    for th,lab in FIXES:
        if th-0.5<=t<th:
            k=(t-(th-0.5))/0.5; px=MX+60+(PX0+300-MX-60)*k; py=1100-160*math.sin(k*math.pi)
            gfill(img,(px-60,py-60,px+60,py+60)); d.ellipse((px-60,py-60,px+60,py+60),outline=(255,196,0),width=8); star(d,px,py,36,"white")
        if th<=t<th+0.8:
            k=(t-th)/0.8; outline_text(d,(PX0+300,PY0-40-int(30*k)),"+ "+lab,int(58+8*k),C1,"white",8)
    # HUD
    hearts=3-sum(1 for th,_ in FAILS if t>=th)
    if t>=CONT: hearts=3
    for i in range(3): heart(d,95+i*78,215,60,C3 if i<hearts else (215,205,230))
    sl="1/1" if t>=WIN else "0/1"
    gfill(img,(W-420,180,W-70,250),"rr",35); ctext(d,215,f"SHORTLIST: {sl}",34,"white",x=W-245)
    # captions
    if t<2.6:
        ctext(d,380,"POV: an AI shopping bot",62)
        q=ease((t-0.25)/0.4)
        if q>0:
            s=0.6+0.4*q+0.03*math.sin(t*9)
            grad_text(img,(W//2,490),"checks your website",font(BOLD,int(84*s)),anchor="mm")
    elif t<SKIP:
        ctext(d,380,"It wants answers",64); ctext(d,455,"in seconds...",64,GREY,False)
    elif t<CONT:
        ov=Image.new("L",(W,1000),110); img.paste(Image.new("RGB",(W,1000),NAVY),(0,300),ov); d=ImageDraw.Draw(img)
        k=ease((t-SKIP)/0.25); s=1.6-0.6*k
        outline_text(d,(W//2,430),"SKIPPED!",int(140*s),"white",C3,12)
        if t>=LEAVE: ctext(d,570,"...it went to your competitor",54,(255,196,0))
    elif t<11.2:
        k=ease((t-CONT)/0.3)
        gfill(img,(W//2-int(450*k),380,W//2+int(450*k),540),"rr",70)
        if k>0.9: ctext(d,460,"TEAM DFE JOINED!",76,"white")
    elif t<RETURN:
        ctext(d,400,"Power-up your website:",60,GREY,False)
        cur=[lab for th,lab in FIXES if t>=th-0.5]
        if cur: grad_text(img,(W//2,510),cur[-1],font(BOLD,96),anchor="mm")
    elif t<WIN:
        ctext(d,400,"Round 2...",64,GREY,False)
        grad_text(img,(W//2,500),"Scanning again",font(BOLD,90),anchor="mm")
    else:
        lt=t-WIN
        for (x0,y0,vx,vy,c,r) in CONF:
            x=x0+vx*lt; y=y0+vy*lt+200*lt*lt
            if y<H: d.rectangle((x,y,x+r,y+r*0.6),fill=c)
        s=ease(lt/0.35)
        grad_text(img,(W//2,400),"ADDED TO",font(BOLD,max(10,int(110*s))),anchor="mm")
        grad_text(img,(W//2,520),"SHORTLIST!",font(BOLD,max(10,int(120*s))),anchor="mm")
    ctext(d,1620,"@dfe_technology",40,(200,190,225))
    img.paste(gradient(W,16),(0,0))
    return img
TEXTS=["POV: an AI shopping bot","checks your website","It wants answers","in seconds...","SKIPPED!","...it went to your competitor","TEAM DFE JOINED!",
 "Power-up your website:","Round 2...","Scanning again","ADDED TO","SHORTLIST!","SHORTLIST: 0/1","OUCH!","AI shoppers are here.","Is your website ready?",
 "Get a FREE website audit","DM us \"WEBSITE\"","Websites  |  Apps  |  Games  |  Marketing","@dfe_technology","yourshop.in","DM for price","₹1,499","₹399","In stock","???","AI SHOPPER"]+[l for _,l in FAILS]+["+ "+l for _,l in FIXES]
if __name__=="__main__":
    check_glyphs(TEXTS)
    if len(sys.argv)>1:
        ims=[frame(float(x)) for x in sys.argv[1:]]
        sheet=Image.new("RGB",(360*len(ims),640),"white")
        for i,im in enumerate(ims): sheet.paste(im.resize((360,640)),(360*i,0))
        sheet.save("sheet.jpg",quality=88); sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
     "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","ai_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(int(DUR*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
