# Builds the App Store screenshots from the simulator captures in this folder: python3 build.py
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, os
from scipy import ndimage as nd
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../'; A=HERE+'/../../../../../Bhagavad-Gita-Verses-iOS-App/'; os.makedirs(OUT+'options',exist_ok=True)
W,H=1320,2868; ink=(32,58,52); F=A+'Shared/Resources/Fonts/EB_Garamond/'; G=np.array([16,34,34.])
def font(n,s,w):
    f=ImageFont.truetype(F+n,s); f.set_variation_by_axes([w]); return f
t=font('EBGaramond-VariableFont_wght.ttf',116,600); b=font('SourceSans3-VariableFont_wght.ttf',68,400)
icon=Image.open(HERE+'/feather.png').convert('RGBA'); icon=icon.crop(icon.getbbox()); icon.thumbnail((200,200),Image.LANCZOS)
S=lambda n:Image.open(f'{HERE}/{n}.png').convert('RGB')
def over(a): return G+(1-G/255)*np.clip(a,0,255)      # light drawn on black, moved onto the app green
bar=S('st-explain').crop((860,60,1320,160))
def lock():
    a=np.asarray(S('st-lockdone')).astype(float).copy(); d=np.asarray(S('st-date')).astype(float)
    a[225:325]=d[225:325]; a[:225]=0; a[2600:]=0
    a[225:660]*=1.7                                    # the clock was caught still fading in
    y0,y1=690,850; row=a[y0:y1].copy(); xs=np.where(row.max((0,2))>60)[0]; c=(xs[0]+xs[-1])//2
    a[y0:y1]=np.roll(row,660-c,1)                       # where a spacer widget on each side puts it
    im=Image.fromarray(over(a).round().astype('uint8')); im.paste(bar,(860,60)); 
    ImageDraw.Draw(im).rounded_rectangle((425,2826,895,2840),7,fill=(236,240,238)); return im
def home():
    p=np.asarray(S('st-home0')).astype(float); m=np.zeros(p.shape[:2],bool)
    l,n=nd.label(nd.binary_fill_holes(p.max(2)>22))
    for i,s in enumerate(nd.find_objects(l),1):
        h,w=s[0].stop-s[0].start,s[1].stop-s[1].start
        if h>150 and s[0].start<2300: m[s]|=l[s]==i
    d=np.zeros_like(m); d[2480:2800]=nd.binary_fill_holes(p[2480:2800].max(2)>60)
    l,n=nd.label(d)
    for i,s in enumerate(nd.find_objects(l),1):
        if 150<s[0].stop-s[0].start<260 and s[1].stop-s[1].start<260: m[s]|=l[s]==i
    m|=m[:,::-1]                                        # the layout is symmetric; dark tiles are only half found
    q=nd.gaussian_filter(m.astype(float),.8)[...,None]
    return Image.fromarray((over(p)*(1-q)+p*q).round().astype('uint8'))
def wheel():
    im=S('wb-59'); im.paste(bar,(860,60)); return im
def private():
    im=Image.new('RGB',(1320,2868),tuple(int(x) for x in G)); im.paste(S('st-explain').crop((0,0,1320,165)),(0,0))
    e=Image.open(HERE+'/eye.png'); e=e.crop(e.getbbox()); e.thumbnail((430,430),Image.LANCZOS); im.paste(e,((1320-e.width)//2,1330-e.height//2),e); return im
def rr(size,r):
    m=Image.new('L',(size[0]*2,size[1]*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]*2-1,size[1]*2-1),r*2,fill=255); return m.resize(size,Image.LANCZOS)
def shadow(im,box,r,a,blur,dy,col=(120,108,86)):
    s=Image.new('L',(W,H),0); ImageDraw.Draw(s).rounded_rectangle((box[0],box[1]+dy,box[2],box[3]+dy),r,fill=a); im.paste(col,(0,0),s.filter(ImageFilter.GaussianBlur(blur)))
def page(p,h,s,pop=None):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        q=y/H; d.line([(0,y),(W,y)],fill=tuple(round(x+(z-x)*q) for x,z in zip((249,245,238),(221,210,190))))
    im.paste(icon,((W-icon.width)//2,90),icon); d.text((W/2,400),h,font=t,fill=ink,anchor='mm'); d.multiline_text((W/2,585),s,font=b,fill=ink,anchor='mm',align='center',spacing=22)
    w=960; p=p.resize((w,round(w*p.height/p.width)),Image.LANCZOS); x,y=(W-w)//2,775; r=128
    shadow(im,(x-18,y-6,x+w+18,y+p.height+30),r+18,70,28,0); d.rounded_rectangle((x-16,y-16,x+w+16,y+p.height+16),r+16,fill=(238,230,214)); im.paste(p,(x,y),rr(p.size,r))
    if pop:
        card,cy,rad=pop; x0=(W-card.width)//2; y0=y+round(cy*w/1320)-card.height//2; box=(x0,y0,x0+card.width,y0+card.height)
        shadow(im,box,rad,190,34,22,(10,20,18)); im.paste(card,(x0,y0),rr(card.size,rad))
    return im
def lockcard():
    w,h,r=1140,330,70; a=np.linspace(0,1,h)[:,None,None]; c=np.array([52,78,72])*(1-a)+np.array([34,58,54])*a
    im=Image.fromarray(np.broadcast_to(c,(h,w,3)).round().astype('uint8').copy()); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),r,outline=(104,128,120),width=3)
    d.multiline_text((w/2,h/2-6),'Act without attachment\nto the outcome.',font=font('EBGaramond-VariableFont_wght.ttf',98,400),fill=(246,239,226),anchor='mm',align='center',spacing=14); return im
def homecard(hm):
    a=np.asarray(S('st-home0')).astype(int).max(2); l,_=nd.label(nd.binary_fill_holes(a>22)); s=max((o for o in nd.find_objects(l) if o[0].start<500 and o[1].stop-o[1].start>900),key=lambda o:o[1].stop-o[1].start)
    c=hm.crop((s[1].start,s[0].start,s[1].stop,s[0].stop)); k=1150/c.width; return c.resize((1150,round(c.height*k)),Image.LANCZOS),(s[0].start+s[0].stop)/2,round(118*k)
hm=home(); lk=lock(); LT=('Stay Immersed','The lesson of the week\nright on your Lock Screen'); HT=('Stay Immersed','The verse of the week\nright on your Home Screen')
R={'1-verse':page(S('st-verse'),'Live Aligned','Weekly lessons and verses\nfrom the Bhagavad Gita'),
'2-lesson':page(S('st-explain'),'Live Aligned','A plain explanation\nfor every lesson'),
'3-lock-screen':page(lk,*LT,(lockcard(),905,70)),
'4-wheel':page(wheel(),'Find Clarity','Pick how you feel\nand receive guidance'),
'5-home-screen':page(hm,*HT,homecard(hm)),
'6-color':page(S('st-color'),'Find Clarity','Guidance for when you\ndon’t have the words'),
'7-journal':page(S('st-journal'),'Find Clarity','Write what you’re going through\nand receive guidance'),
'8-bookmarks':page(S('st-marks'),'Live Aligned','Your guiding verses and lessons,\njust a tap away'),
'9-private':page(private(),'Stay Private','What you write stays on your phone.\nNo account, no tracking, no paywalls'),
'options/lock-screen-no-zoom':page(lk,*LT),'options/home-screen-no-zoom':page(hm,*HT)}
for k,v in R.items(): v.save(OUT+k+'.png')
def sheet(ks,f):
    c=Image.new('RGB',(len(ks)*500,1076),'white'); [c.paste(R[k].resize((490,1065),Image.LANCZOS),(i*500+5,5)) for i,k in enumerate(ks)]; c.save(OUT+f)
K=list(R); sheet(K[:9],'overview.png'); sheet([K[2],K[9],K[4],K[10]],'options/zoom-or-not.png')
