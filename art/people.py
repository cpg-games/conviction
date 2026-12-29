from cast import *
# the old hatched busts lived here until 2026-12-28; cast.py replaced them
def body(I,cx,top,w,fill,h=720,H=(1,.1,72,7,.42),lean=0):
    return I.shape([(cx-w*.18+lean,top),(cx-w*.42,top+34),(cx-w*.52,top+130),(cx-w*.56,h+40),(cx+w*.56,h+40),(cx+w*.54,top+140),(cx+w*.4,top+32),(cx+w*.16+lean,top)],fill,3.,hatch=H)
