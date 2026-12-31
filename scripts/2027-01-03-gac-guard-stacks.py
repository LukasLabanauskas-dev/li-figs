from PIL import Image,ImageDraw,ImageFont
W=H=1080
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
im=Image.new('RGB',(W,H),(14,24,48))
# vertical gradient
for y in range(H):
    c=int(14+ (y/H)*10); im.paste((c,24+int(y/H*12),48+int(y/H*20)),(0,y,W,y+1))
d=ImageDraw.Draw(im)
AMB=(240,176,64); WHITE=(245,247,250); GREY=(170,182,205); DIM=(120,134,160)
d.text((56,48),"GAC AION + KU LEUVEN  |  EV BATTERY UNDERBODY GUARD",font=f('Inter-SemiBold.otf',22),fill=AMB)
d.text((56,92),"Plate dent behind composite: 10.4 mm.",font=f('Inter-Bold.otf',46),fill=WHITE)
d.text((56,150),"Behind 1 mm steel: 15.26 mm.",font=f('Inter-Bold.otf',46),fill=WHITE)
d.text((56,218),"150 J ball impact from below. Unglued panels, mean of 3 tests. Pass line: 10 mm.",font=f('Inter-Regular.otf',22),fill=GREY)
S=19  # px per mm
base=880  # y of impact face (bottom of stack)
cols=[(70,"Composite (C): 43% lighter",[("LGF/PP skin 1.3",1.3,(150,160,175)),("PP honeycomb 8",8,(92,100,118)),("LGF/PP skin 1.3",1.3,(150,160,175)),("Aluminum plate 1",1.0,(215,220,228))],10.4),
      (560,"Steel (F): 1 mm steel guard",[("590DP steel 1.0",1.0,(175,180,190)),("PP foam (MPP) 9",9,(70,78,96)),("Aluminum plate 1",1.0,(215,220,228))],15.26)]
SW=210
for x0,title,layers,dent in cols:
    d.text((x0,300),title,font=f('Inter-SemiBold.otf',26),fill=WHITE)
    y=base; lasty=10**6
    for name,t,col in layers:
        h=t*S; d.rectangle([x0,y-h,x0+SW,y],fill=col,outline=(14,24,48))
        if name.startswith('PP honeycomb'):
            for cx in range(x0+8,x0+SW,22): d.line([cx,y-h+2,cx,y-2],fill=(120,128,146),width=2)
        if name.startswith('PP foam'):
            import random; random.seed(1)
            for _ in range(160):
                px=random.randint(x0+4,x0+SW-4); py=random.randint(int(y-h+4),int(y-4)); d.ellipse([px-2,py-2,px+2,py+2],outline=(98,106,124))
        tx=x0+SW+14; ty=min(y-h/2-12,lasty-26); lasty=ty
        d.text((tx,ty),name+" mm",font=f('Inter-Regular.otf',19),fill=GREY)
        y-=h
    top=y
    # dent dimension above the plate
    dh=dent*S
    d.line([x0+SW/2,top-4,x0+SW/2,top-dh],fill=AMB,width=6)
    d.line([x0+SW/2-22,top-dh,x0+SW/2+22,top-dh],fill=AMB,width=4)
    d.text((x0+SW/2+34,top-dh-8),f"{dent} mm",font=f('Inter-Bold.otf',34),fill=AMB)
    d.text((x0+SW/2+34,top-dh+34),"plate dent",font=f('Inter-Regular.otf',19),fill=GREY)
    # 10 mm pass line
    py=top-10*S
    for xx in range(x0-10,int(x0+SW/2+24),14): d.line([xx,py,xx+7,py],fill=WHITE,width=2)
    d.text((x0-10,py+6),"10 mm",font=f('Inter-Regular.otf',17),fill=WHITE)
    # impact arrow from below
    cx=x0+SW/2
    d.line([cx,base+56,cx,base+14],fill=WHITE,width=4); d.polygon([(cx-12,base+20),(cx+12,base+20),(cx,base+4)],fill=WHITE)
    d.text((cx-60,base+60),"impact, 150 J",font=f('Inter-Regular.otf',18),fill=GREY)
d.text((56,985),"Schematic. Layers and dent depths drawn to one scale. Dent shapes not drawn.",font=f('Inter-Regular.otf',18),fill=DIM)
d.text((56,1016),"Data: Tables 3 to 5, Zeng, Huang, Hu, Tjahjowidodo, Wu (GAC Aion, GAC, KU Leuven),",font=f('Inter-Regular.otf',17),fill=DIM)
d.text((56,1044),"J. Manuf. Mater. Process. 2026, CC BY 4.0.",font=f('Inter-Regular.otf',17),fill=DIM)
im.save('/tmp/claude-0/-home-user/a0eeb383-4f82-59b2-86ed-9de8a0006d4a/scratchpad/pk/gac-card-v3.jpg',quality=93)
