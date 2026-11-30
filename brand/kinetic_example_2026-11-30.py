import sys; sys.path.insert(0,"/home/claude/dfe-instagram-media/brand")
from kinetic import *
S=sys.argv[1]
hook=[("Your Instagram bio",76,False),("has 3 seconds",104,True),("to sell.",104,True),("Fix these 4 things today",48,False)]
beats=[("1","Say WHAT you do + WHERE","Custom cakes | Bhubaneswar"),
       ("2","Give ONE clear action","DM \"ORDER\" to book yours"),
       ("3","Use a link that actually works","WhatsApp chat\nor a fast website"),
       ("4","Make Highlights your menu","Prices  -  Reviews  -  FAQs")]
end={"lines":[("Want a profile + website",62,False),("that turns visitors",62,False),("into customers?",80,True)],"cta":"DM us \"GROW\""}
check_glyphs([h[0] for h in hook]+[x for b in beats for x in b]+[l[0] for l in end["lines"]]+[end["cta"],"e.g.","@dfe_technology"])
total=2.6+2.7*4+3.8
make_music(S+"/music.wav",total,[2.6+2.7*i for i in range(5)])
render(S+"/reel.mp4",hook,beats,end,wav=S+"/music.wav")
