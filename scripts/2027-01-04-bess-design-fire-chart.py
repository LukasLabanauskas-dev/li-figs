from PIL import Image, ImageDraw, ImageFont
import math
W,H=1080,1350
BG=(38,40,44); INK=(236,236,232); MUTE=(160,164,170); ACC=(242,166,50); BAR=(120,170,200)
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
M=60
d.text((M,60),"BESS FIRE ROUND ROBIN | 11 SUBMISSIONS, SAME PROJECT DATA",font=f('Inter-SemiBold.otf',23),fill=MUTE)
d.text((M,104),"One 5 MWh LFP unit.",font=f('Inter-Bold.otf',60),fill=INK)
d.text((M,174),"Peak design fire: 2 to 185 MW.",font=f('Inter-Bold.otf',60),fill=ACC)
for i,s in enumerate(["Peak heat release rates proposed for a full-unit fire.",
                      "Amber bars: two scenarios from one submission. No unit-scale test given."]):
    d.text((M,268+i*36),s,font=f('Inter-Regular.otf',26),fill=INK)
rows=[("Ultra-fast t\u00b2 growth",2.0,None),
      ("Module curves x propagation",5.3,None),
      ("factors 0.6 (rack), 0.5 (unit)",None,None),
      ("5 min per module, 24 modules",8.88,None),
      ("Module, rack, unit estimate",10,15),
      ("Stacked module curves, cool",110,None),
      ("Stacked module curves, hot",185,None)]
# layout
x0=M; lab_w=0
cx0=M; cy0=400
plot_l=M; plot_r=W-M
y=cy0
lo,hi=1,300
def X(v): return plot_l+ (math.log10(v)-math.log10(lo))/(math.log10(hi)-math.log10(lo))*(plot_r-plot_l)
rowh=108
items=[("Ultra-fast t\u00b2 growth",2.0,None,False),
       ("Module curves x propagation factors 0.6 (rack), 0.5 (unit)",5.3,None,False),
       ("5 min per module (UL FSRI tests), 24-module unit",8.88,None,False),
       ("Scaled module, rack and unit estimate",10,15,False),
       ("Stacked module curves, cool scenario",110,None,True),
       ("Stacked module curves, hot scenario",185,None,True)]
axis_y=cy0+len(items)*rowh+10
for xv in [1,2,5,10,20,50,100,200]:
    xx=X(xv); d.line((xx,cy0-10,xx,axis_y),fill=(70,73,78),width=1)
    t=f"{xv}"; tw=d.textlength(t,font=f('Inter-Regular.otf',22))
    d.text((xx-tw/2,axis_y+10),t,font=f('Inter-Regular.otf',22),fill=MUTE)
d.text((plot_l,axis_y+44),"Peak heat release rate, MW (log scale)",font=f('Inter-Medium.otf',23),fill=MUTE)
for i,(lab,v,v2,hot) in enumerate(items):
    yy=cy0+i*rowh
    d.text((plot_l,yy),lab,font=f('Inter-Medium.otf',25),fill=INK)
    by=yy+38; col=ACC if hot else BAR
    if v2 is None:
        d.rectangle((X(lo),by,X(v),by+34),fill=col)
        t=f"{v:g} MW"
    else:
        d.rectangle((X(lo),by,X(v),by+34),fill=col)
        d.rectangle((X(v),by,X(v2),by+34),outline=col,width=3)
        t=f"{v:g} to {v2:g} MW"
    xe=X(v2 or v)+12
    tf=f('Inter-Bold.otf',28); tw=d.textlength(t,font=tf)
    if xe+tw>W-M: xe=X(v2 or v)-tw-12; d.text((xe,by+1),t,font=tf,fill=BG)
    else: d.text((xe,by+1),t,font=tf,fill=INK)
y=axis_y+100
for s in ["Four of the eleven submissions stated no peak value. Two said no",
          "defensible scaling exists without a large-scale test."]:
    d.text((M,y),s,font=f('Inter-Regular.otf',25),fill=INK); y+=36
y=H-110
d.line((M,y,W-M,y),fill=(90,94,100),width=2); y+=18
for s in ["Data: Tables 3 to 5, Funk, Restuccia, Journal of Loss Prevention",
          "in the Process Industries 2027, 106223. CC BY 4.0."]:
    d.text((M,y),s,font=f('Inter-Regular.otf',22),fill=MUTE); y+=30
im.save('/home/user/li-figs/figs/2027-01-04/bess-design-fire-chart.jpg',quality=92)
print(axis_y, y)
