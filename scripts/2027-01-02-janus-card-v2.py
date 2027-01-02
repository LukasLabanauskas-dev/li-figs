from PIL import Image, ImageDraw, ImageFont
src='figs/2027-01-02/janus-moorebank-card.jpg'
im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
bg=im.getpixel((40,700)); print('bg',bg)
ink_label=im.getpixel((0,0))
# find darkest pixel in label area for ink colour
reg=im.crop((60,695,200,720)); ink=min(reg.getdata(), key=sum); print('ink',ink)
reg2=im.crop((710,900,940,950)); ink2=min(reg2.getdata(), key=sum); print('ink2',ink2)
fb=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',22)
fr=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',22)
# patch label
d.rectangle((58,690,318,725),fill=bg)
d.text((60,692),'Temp sensors',font=fb,fill=ink)
# patch status right cell
d.rectangle((705,898,1020,958),fill=bg)
d.text((710,898),'Staged rollout planned,',font=fr,fill=ink2)
d.text((710,925),'with extra safety checks',font=fr,fill=ink2)
im.save('figs/2027-01-02/janus-moorebank-card-v2.jpg',quality=92)
p=im.copy(); p.thumbnail((1000,1000)); p.save('figs/2027-01-02/janus-moorebank-card-v2-preview.jpg',quality=85)
