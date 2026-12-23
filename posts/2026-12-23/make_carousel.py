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
items=[("Show every room type clearly","Real photos, bed type, AC or non-AC, the view and what's included. Guests compare fast."),
("Add a \"Check availability\" button","Let it open WhatsApp with dates and number of guests already typed. Easy for them, easy for you."),
("Make it fast on mobile data","Travellers browse on the train and on the go. Compress photos and keep pages light."),
("Write a \"How to reach us\" section","Distance from the beach, Puri railway station and Bhubaneswar airport, plus a Google Maps link."),
("Show your real Google reviews","Link your Google Business Profile so guests can see genuine reviews before they call.")]
total=len(items)+2; texts=[]
for i in range(1,total+1):
    img,d=base(i,total)
    if i==1:
        d.text((80,290),"Puri hotel owners:",font=font(BOLD,68),fill=NAVY)
        grad_text(img,(80,380),"Get more",font(BOLD,112)); grad_text(img,(80,510),"direct bookings",font(BOLD,96))
        d.text((80,720),"5 website fixes before",font=font(REG,48),fill=GREY)
        d.text((80,785),"the New Year rush. Save it.",font=font(REG,48),fill=GREY)
        btn(img,d,80,960,430,100,50,"Swipe >>",44)
        texts+=["Puri hotel owners:","Get more","direct bookings","5 website fixes before","the New Year rush. Save it."]
    elif i==total:
        d.text((80,240),"Hotel, homestay or shop",font=font(BOLD,58),fill=NAVY)
        d.text((80,315),"anywhere in Odisha?",font=font(BOLD,58),fill=NAVY)
        grad_text(img,(80,405),"We'll check your site.",font(BOLD,84))
        y=580
        for s in ["Websites that load fast & sell","Mobile apps","Games","Digital marketing & SEO"]:
            img.paste(gradient(18,18),(90,y+22)); d.text((130,y),s,font=font(REG,44),fill=NAVY); y+=74
        btn(img,d,80,920,920,130,40,"FREE website audit",56)
        d.text((W//2,1105),"WhatsApp +91 84802 67352",font=font(BOLD,46),fill=NAVY,anchor="mm")
        grad_text(img,(W//2,1170),"dfetechnology.in",font(BOLD,46),anchor="mm")
    else:
        t,b=items[i-2]; texts+=[t,b]
        grad_text(img,(70,230),str(i-1).zfill(2),font(BOLD,260)); y=560
        for line in wrap(d,t,font(BOLD,76),940): d.text((70,y),line,font=font(BOLD,76),fill=NAVY); y+=96
        y+=40; img.paste(gradient(140,10),(70,y)); y+=60
        for line in wrap(d,b,font(REG,44),940): d.text((70,y),line,font=font(REG,44),fill=GREY); y+=66
    img.save(f"{OUT}/slide{i}.jpg","JPEG",quality=92)
check_glyphs(texts+["Swipe >>","FREE website audit","WhatsApp +91 84802 67352","dfetechnology.in","We'll check your site.","Hotel, homestay or shop","anywhere in Odisha?"])
