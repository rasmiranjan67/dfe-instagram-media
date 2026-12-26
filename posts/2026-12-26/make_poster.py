import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "brand"))
from adposter import poster
poster(os.path.join(os.path.dirname(__file__), "rourkela-free-website-audit.jpg"), "Rourkela",
       ["IS YOUR", "ROURKELA", "BUSINESS", "INVISIBLE?"], ["Get a FREE website", "audit from DFE"],
       chips=(("FREE website audit", "speed, Google, WhatsApp"), ("Found on Google", "\"supplier near me\"")),
       shop="Your Business")
