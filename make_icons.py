from PIL import Image, ImageDraw, ImageFont
import os
res='android/app/src/main/res'
def coin(size,pad):
    im=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(im)
    m=int(size*pad); d.ellipse([m,m,size-m,size-m],fill=(245,158,11,255))
    m2=int(size*(pad+0.07)); d.ellipse([m2,m2,size-m2,size-m2],outline=(11,17,32,255),width=max(2,size//40))
    try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(size*0.42))
    except Exception: f=ImageFont.load_default()
    d.text((size/2,size/2),'$',font=f,fill=(11,17,32,255),anchor='mm')
    return im
for k,(l,a) in {'mdpi':(48,108),'hdpi':(72,162),'xhdpi':(96,216),'xxhdpi':(144,324),'xxxhdpi':(192,432)}.items():
    d=f'{res}/mipmap-{k}'
    bg=Image.new('RGBA',(l,l),(11,17,32,255)); bg.alpha_composite(coin(l,0.12))
    bg.convert('RGB').save(f'{d}/ic_launcher.png')
    mask=Image.new('L',(l,l),0); ImageDraw.Draw(mask).ellipse([0,0,l-1,l-1],fill=255)
    rnd=Image.new('RGBA',(l,l),(0,0,0,0)); rnd.paste(bg,(0,0),mask); rnd.save(f'{d}/ic_launcher_round.png')
    coin(a,0.30).save(f'{d}/ic_launcher_foreground.png')
open(f'{res}/drawable/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle"><solid android:color="#0B1120"/></shape>\n')
p=f'{res}/drawable-v24/ic_launcher_foreground.xml'
if os.path.exists(p): os.remove(p)
open(f'{res}/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources><color name="ic_launcher_background">#0B1120</color></resources>\n')
