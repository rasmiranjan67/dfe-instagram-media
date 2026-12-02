import sys; sys.path.insert(0,"/home/claude/dfe-instagram-media/brand")
from kinetic import *
S=sys.argv[1]
hook=[("They found your website...",64,False),("but couldn't",104,True),("contact you.",104,True),("Fix these 4 things today",48,False)]
beats=[("1","WhatsApp button on every page","Chat with us >>"),
       ("2","Phone number you can TAP","Text, not an image"),
       ("3","Address with a Maps link","Get directions >>"),
       ("4","Enquiry form: 3 fields max","Name - Phone - Need")]
end={"lines":[("Is your website",62,False),("making it easy",62,False),("to reach you?",80,True)],"cta":"DM us \"WEBSITE\""}
check_glyphs([h[0] for h in hook]+[x for b in beats for x in b]+[l[0] for l in end["lines"]]+[end["cta"],"e.g.","@dfe_technology"])
total=2.6+2.7*4+3.8
make_music(S+"/music.wav",total,[2.6+2.7*i for i in range(5)])
render(S+"/reel.mp4",hook,beats,end,wav=S+"/music.wav")
