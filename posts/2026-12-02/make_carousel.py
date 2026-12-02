import sys; sys.path.insert(0,"/home/claude/dfe-instagram-media/brand/cartoon")
from common import *
from PIL import Image, ImageDraw
W,H=1080,1350; OUT=sys.argv[1]
def base(n,total):
    img=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(img)
    img.paste(gradient(W,14),(0,0)); img.paste(gradient(W,14),(0,H-14))
    l=logo_at(210); img.paste(l,(70,60),l)
    d.text((W-70,80),f"{n}/{total}",font=font(BOLD,30),fill=GREY,anchor="ra")
    d.text((W//2,H-70),"@dfe_technology",font=font(BOLD,28),fill=GREY,anchor="mm"); return img,d
def btn(img,d,x,y,w,h,r,text,fs):
    m=Image.new("L",(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255)
    img.paste(gradient(w,h),(x,y),m); d.text((x+w//2,y+h//2),text,font=font(BOLD,fs),fill="white",anchor="mm")
items=[("Open every page on your phone","Most visitors come on mobile. Check text size, buttons and menus with your thumb, not a laptop."),
("Send yourself a test enquiry","Fill every form and tap every WhatsApp and call button. Make sure the message really reaches you."),
("Check speed on mobile data","Switch off Wi-Fi and load the site. Compress big images and videos if it feels slow."),
("Set page titles for Google","Each page needs a clear title and description, like \"Cake shop in Bhubaneswar\"."),
("Look for the padlock (https)","An SSL certificate keeps forms safe and stops browsers warning people away.")]
total=len(items)+2; texts=[]
for i in range(1,total+1):
    img,d=base(i,total)
    if i==1:
        d.text((80,300),"Before your website",font=font(BOLD,68),fill=NAVY)
        grad_text(img,(80,390),"goes live,",font(BOLD,112)); grad_text(img,(80,520),"check these 5",font(BOLD,104))
        d.text((80,720),"A simple launch checklist.",font=font(REG,48),fill=GREY)
        d.text((80,785),"Save it for your next site.",font=font(REG,48),fill=GREY)
        btn(img,d,80,960,430,100,50,"Swipe >>",44)
    elif i==total:
        d.text((80,260),"Not sure if your site",font=font(BOLD,62),fill=NAVY)
        d.text((80,340),"passes?",font=font(BOLD,62),fill=NAVY)
        grad_text(img,(80,430),"We'll check it.",font(BOLD,100))
        y=640
        for s in ["Websites that load fast & sell","Mobile apps","Games","Digital marketing & SEO"]:
            img.paste(gradient(18,18),(90,y+22)); d.text((130,y),s,font=font(REG,44),fill=NAVY); y+=80
        btn(img,d,80,1010,920,150,40,"DM us \"WEBSITE\" for a free audit",46)
    else:
        t,b=items[i-2]; texts+= [t,b]
        grad_text(img,(70,230),str(i-1).zfill(2),font(BOLD,260)); y=560
        for line in wrap(d,t,font(BOLD,78),940): d.text((70,y),line,font=font(BOLD,78),fill=NAVY); y+=98
        y+=40; img.paste(gradient(140,10),(70,y)); y+=60
        for line in wrap(d,b,font(REG,44),940): d.text((70,y),line,font=font(REG,44),fill=GREY); y+=66
    img.save(f"{OUT}/slide{i}.jpg","JPEG",quality=92)
check_glyphs(texts+["Swipe >>","DM us \"WEBSITE\" for a free audit"])
