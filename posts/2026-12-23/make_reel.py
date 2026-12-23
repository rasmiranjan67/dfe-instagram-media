import sys; sys.path.insert(0,"/home/claude/dfe-instagram-media/brand")
from kinetic import *
S=sys.argv[1]
hook=[("Puri hotel owners:",64,False),("New Year guests",100,True),("are searching now.",88,True),("Is your website ready?",52,False)]
beats=[("1","Real room photos + what's included","AC - Sea view - Breakfast"),
       ("2","A \"Check availability\" WhatsApp button","Dates + guests >>"),
       ("3","Fast on mobile data","Light pages, small photos"),
       ("4","A \"How to reach us\" section","Beach - Station - Maps")]
end={"lines":[("Puri hotels &",58,False),("Odisha businesses:",58,False),("FREE website audit",80,True),("WhatsApp +91 84802 67352",50,False)],"cta":"dfetechnology.in"}
check_glyphs([h[0] for h in hook]+[x for b in beats for x in b]+[l[0] for l in end["lines"]]+[end["cta"],"e.g.","@dfe_technology"])
total=2.6+2.7*4+3.8
make_music(S+"/music.wav",total,[2.6+2.7*i for i in range(5)])
render(S+"/reel-puri-hotel-website.mp4",hook,beats,end,wav=S+"/music.wav")
