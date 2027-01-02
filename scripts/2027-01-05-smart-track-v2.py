from PIL import Image, ImageDraw
import numpy as np
src='figs/2027-01-05/smart-track-vs-pack.jpg'
im=Image.open(src).convert('RGB'); a=np.array(im)
out=a.copy()
BG=np.array([231,204,161]); HATCH=np.array([230,203,160])
DX=37
def srcx(x,dx):
    if x < 1200-dx: return x+dx
    if x < 1300: return 1200+(x-(1200-dx))*100/(100+dx)
    if x <= 1730: return x
    if x <= 1830+dx: return 1730+(x-1730)*100/(100+dx)
    return x-dx
for y in range(1080,1372):
    dx=int(round(DX*min(1,max(0,(y-1080)/100))))
    if dx==0: continue
    for x in range(1030,2045):
        s=srcx(x,dx); s0=int(s); f=s-s0
        s1=min(s0+1,2047)
        out[y,x]=(a[y,s0]*(1-f)+a[y,s1]*f).astype(np.uint8)
im=Image.fromarray(out); d=ImageDraw.Draw(im)
ink=(40,28,20)
# redraw dimension arrow at new tyre centres
L,R=1184-DX,1843+DX
d.rectangle((1100,1385,1960,1478),fill=tuple(BG))
d.rectangle((L-2,1398,L+2,1470),fill=ink); d.rectangle((R-2,1398,R+2,1470),fill=ink)
d.rectangle((L+10,1438,R-10,1441),fill=ink)
d.polygon([(L+4,1439.5),(L+50,1424),(L+50,1455)],fill=ink)
d.polygon([(R-4,1439.5),(R-50,1424),(R-50,1455)],fill=ink)
# move CG symbols down (to about 0.6 m at drawing scale); left one 10 px lower
def move_cg(cx,cy,ny,r=44):
    sym=Image.fromarray(a).crop((cx-r,cy-r,cx+r,cy+r))
    mask=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(mask).ellipse((0,0,2*r-1,2*r-1),fill=255)
    d.ellipse((cx-r-2,cy-r-2,cx+r+2,cy+r+2),fill=tuple(HATCH))
    im.paste(sym,(cx-r,ny-r),mask)
# locate symbol centres precisely
def centre(x0,x1,y0,y1):
    sub=(a[y0:y1,x0:x1].sum(2)<200); ys,xs=np.where(sub); return int(xs.mean())+x0,int(ys.mean())+y0
cR=centre(1460,1570,880,990); cL=centre(480,595,880,990); print('centres',cR,cL)
# erase old left CG arrow (below symbol)
d.rectangle((cL[0]-26,cL[1]+46,cL[0]+26,1042),fill=tuple(HATCH))
move_cg(cR[0],cR[1],1077); move_cg(cL[0],cL[1],1087)
# new small arrow under left CG
x=cL[0]; d.rectangle((x-2,1134,x+2,1166),fill=ink); d.polygon([(x,1182),(x-11,1162),(x+11,1162)],fill=ink)
# remove stray arrow beside left car's right tyre
d.rectangle((925,1185,985,1345),fill=tuple(BG))
im.save('figs/2027-01-05/smart-track-vs-pack-v2.jpg',quality=92)
p=im.copy(); p.thumbnail((1000,1000)); p.save('figs/2027-01-05/smart-track-vs-pack-v2-preview.jpg',quality=85)
