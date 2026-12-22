"""Som in motion: the original picture cut into movable parts, posed frame by frame on the 128 grid.

Used by build_sprite.py for a character file with `"motion": "som"`. Every mask
and joint below is placed for assets/office-cat.png; only pixels the picture
hides (raised arms, chair back, the mouse under the paw) are drawn new, in its
own colours. `strip(name)` gives one PNG strip of a pose's frames, stepped by a
discrete SMIL translate; `scene(p)` gives one frame.
"""
import base64
import io
import os
from math import hypot

from PIL import Image, ImageChops, ImageDraw

N=128;SRC=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets','office-cat.png')
_i=Image.open(SRC).convert('RGBA').resize((N,N),Image.BOX)
_a=_i.getchannel('A').point(lambda v:255*(v>=128))
P=_i.convert('RGB').quantize(48,method=Image.MEDIANCUT,dither=Image.NONE).convert('RGBA');P.putalpha(_a)
K=(0,0,0);OUT=(24,16,18);FUR=(243,166,82);DK=(190,90,38);LT=(253,213,163);WH=(243,253,254);SH=(163,177,204);SK=(240,191,130);INK=(43,35,37)
CH=(45,50,70);NECK=(184,98,50)
def poly(p):
    m=Image.new('L',(N,N));ImageDraw.Draw(m).polygon(p,fill=255);return m
def box(*b):
    m=Image.new('L',(N,N));ImageDraw.Draw(m).rectangle(b,fill=255);return m
sub=ImageChops.subtract;add=ImageChops.lighter
def cut(m):
    o=Image.new('RGBA',(N,N));o.paste(P,(0,0),m);o.putalpha(ImageChops.darker(m,_a));return o
def put(c,l,dx=0,dy=0,maxy=N):
    t=Image.new('RGBA',(N,N));t.paste(l,(dx,dy))
    if maxy<N: ImageDraw.Draw(t).rectangle((0,maxy,N,N),fill=(0,0,0,0))
    c.alpha_composite(t)
HM=poly([(42,10),(52,10),(60,18),(75,18),(84,10),(91,10),(93,45),(90,48),(88,50),(86,53),(83,55),(79,57),(76,58),(59,58),(55,56),(51,54),(47,51),(45,49),(45,47),(42,46)])
MM=box(0,84,19,104)
LM=sub(box(33,81,69,110),box(25,98,42,111))
RM=box(84,80,105,94)
TM=sub(sub(poly([(51,54),(46,59),(41,66),(38,73),(35,80),(34,93),(92,93),(100,82),(100,78),(94,71),(89,62),(83,56),(80,52)]),HM),add(LM,RM))
MUGREST=cut(MM);HEAD,MUG,ARML,ARMR=cut(HM),cut(MM),cut(LM),cut(RM)
ImageDraw.Draw(MUG).rectangle((0,99,4,104),fill=(0,0,0,0));ImageDraw.Draw(MUG).line((0,104,19,104),fill=(0,0,0,0))
CHM=sub(box(20,46,52,93),add(TM,add(HM,add(LM,RM))))
STATIC=cut(sub(sub(sub(sub(sub(sub(Image.new('L',(N,N),255),HM),MM),LM),RM),TM),CHM))
_t=Image.new('RGBA',(N,N));_d=ImageDraw.Draw(_t)
_d.rectangle((57,46,79,60),fill=NECK+(255,));_d.polygon([(38,80),(52,80),(66,80),(66,92),(36,92)],fill=WH+(255,));_d.rectangle((84,79,89,92),fill=WH+(255,))
_d.line((90,79,90,92),fill=K+(255,));_d.line((35,80,35,92),fill=K+(255,));_d.line((36,80,36,92),fill=SH+(255,));_d.line((88,80,88,92),fill=SH+(255,))
put(_t,cut(TM));TORSO=_t
CHAIR=Image.new('RGBA',(N,N));_d=ImageDraw.Draw(CHAIR)
_d.rounded_rectangle((26,47,82,99),9,fill=CH+(255,),outline=K+(255,));_d.line((32,56,32,90),fill=(87,92,112,255),width=3);_d.rectangle((0,93,N,N),fill=(0,0,0,0));CHAIR.putalpha(ImageChops.darker(CHAIR.getchannel('A'),add(_a,box(47,0,127,127))))
put(CHAIR,cut(CHM))
TORSOR=TORSO.copy();_d=ImageDraw.Draw(TORSOR);_d.rectangle((84,72,100,93),fill=(0,0,0,0));_d.polygon([(84,72),(90,72),(89,92),(84,92)],fill=WH+(255,));_d.line((91,71,90,92),fill=K+(255,));_d.line((89,76,88,92),fill=SH+(255,))
TORSOU=TORSO.copy();_d=ImageDraw.Draw(TORSOU);_w=WH+(255,);_s=SH+(255,)
_d.rectangle((0,56,48,95),fill=(0,0,0,0));_d.rectangle((88,56,110,95),fill=(0,0,0,0))
_d.polygon([(49,62),(52,62),(60,73),(60,92),(49,92)],fill=_w);_d.polygon([(82,64),(89,62),(89,92),(82,92)],fill=_w)
_d.rectangle((48,70,48,92),fill=K+(255,));_d.line((49,74,49,92),fill=_s);_d.line((50,82,50,92),fill=_s)
_d.line((90,70,90,92),fill=K+(255,));_d.line((89,74,89,92),fill=_s);_d.line((88,82,88,92),fill=_s)
for _p in((50,72,55,79),(52,71,58,76),(85,72,82,79),(50,90,56,86)): _d.line(_p,fill=(203,213,230,255))
def mend(t,left=True,right=False):
    """Shirt that the picture's own arm used to hide: no cut edge, no old sleeve shadow, tie edge carried on down."""
    t=t.copy();d=ImageDraw.Draw(t);px=t.load();f=(203,213,230,255)
    for y in range(81,93):
        for x in range(60,70): px[x,y]=px[x,79]
    if left:
        d.rectangle((0,67,47,95),fill=(0,0,0,0));d.polygon([(48,67),(50,64),(54,72),(61,72),(61,92),(50,92),(48,80)],fill=_w)
        d.line([(47,74),(48,84),(49,92)],fill=K+(255,));d.line([(48,75),(49,84),(50,92)],fill=_s);d.line([(50,86),(51,92)],fill=_s)
        for y in range(80,93):
            for x in range(36,51):
                if px[x,y]==K+(255,): break
                px[x,y]=(0,0,0,0)
        for q in((51,78,56,82),(52,75,58,77),(53,91,58,88)): d.line(q,fill=f)
    if right:
        d.rectangle((92,66,104,95),fill=(0,0,0,0));d.polygon([(84,66),(91,66),(91,80),(89,92),(84,92)],fill=_w)
        d.line([(92,74),(91,84),(90,92)],fill=K+(255,));d.line([(91,75),(90,84),(89,92)],fill=_s)
        for y in range(70,93):
            for x in range(81,86):
                if px[x,y][3] and sum(px[x,y][:3])<560: px[x,y]=f if y%5 else _w
        d.line((88,78,84,82),fill=f)
    return t
TL,TR,TB=mend(TORSO),mend(TORSO,False,True),mend(TORSO,True,True);TORSOU=mend(TORSOU,False)
def part(c,fn,col,lo=None,hi=None,o=OUT):
    m=Image.new('L',(N,N));fn(ImageDraw.Draw(m))
    if o:
        q=m.copy()
        for d in((1,0),(-1,0),(0,1),(0,-1)): q=add(q,ImageChops.offset(m,*d))
        c.paste(o+(255,),(0,0),q)
    c.paste(col+(255,),(0,0),m)
    if lo: c.paste(lo+(255,),(0,0),sub(m,ImageChops.offset(m,-2,-2)))
    if hi: c.paste(hi+(255,),(0,0),sub(m,ImageChops.offset(m,1,2)))
    return m
def seg(a,b,w,w2=None):
    w2=w2 or w
    def fn(d):
        for i in range(25):
            t=i/24;x,y,r=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,(w+(w2-w)*t)/2;d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    return fn
def forearm(c,el,ha):
    """Forearm and paw as one silhouette (as in the picture): stripes, fur fading to a light paw, three toes."""
    L=max(1,hypot(ha[0]-el[0],ha[1]-el[1]));u=((ha[0]-el[0])/L,(ha[1]-el[1])/L);n=(-u[1],u[0])
    at=lambda k,w=0:(el[0]+u[0]*k+n[0]*w,el[1]+u[1]*k+n[1]*w)
    dot=lambda d,p,q:d.ellipse((p[0]-q,p[1]-q,p[0]+q,p[1]+q),fill=255)
    def shape(d):
        seg(at(min(5,L*.3)),at(max(0,L-3)),12,10.5)(d);dot(d,ha,6)
        for w,k in((-4,3.2),(0,4.6),(4,3.2)): dot(d,at(L+k,w),2.9)
        z=min(6,L*.3)-1;d.polygon([at(z,-12),at(z,12),at(z-14,12),at(z-14,-12)],fill=0)
    m=part(c,shape,FUR)
    px,mk=c.load(),m.load();side=1 if n[0]*.5+n[1]>0 else -1
    for y in range(N):
        for x in range(N):
            if not mk[x,y]: continue
            k=(x-el[0])*u[0]+(y-el[1])*u[1];w=((x-el[0])*n[0]+(y-el[1])*n[1])*side;t=k-L
            if t>-4+w*.25: col=(232,170,104) if w>4.2 else LT
            elif t>-6.5+w*.25: col=(247,190,120)
            else:
                f=(k+w*.35)%7.5;col=DK if w>4 or (f<2.3 and w>-3.5) else (251,190,112) if w<-3.6 else FUR
            px[x,y]=col+(255,)
    d=ImageDraw.Draw(c)
    for w in(-2,2): a,b=at(L+2.6,w),at(L+7,w*1.15);d.line((a[0],a[1],b[0],b[1]),fill=(92,58,40,255))
    return at,n
def arm(c,sh,el,ha,held=None,sleeve=True):
    """Sleeve from sh (a point inside the picture's own sleeve, or the shoulder) to the elbow, rolled cuff, forearm."""
    if sleeve:
        old=c.copy();m=Image.new('L',(N,N));d=ImageDraw.Draw(m);seg(sh,el,15,13.5)(d);q=m.copy()
        for t in((1,0),(-1,0),(0,1),(0,-1)): q=add(q,ImageChops.offset(m,*t))
        # outline the sleeve only against what is not shirt, so it grows out of the shoulder without a seam
        c.paste(OUT+(255,),(0,0),q);o,n_=old.load(),c.load();ring=sub(q,m).load()
        for y in range(N):
            for x in range(N):
                if ring[x,y] and o[x,y][3] and min(o[x,y][:3])>150 and hypot(x-sh[0],y-sh[1])<13: n_[x,y]=o[x,y]
        c.paste(WH+(255,),(0,0),m);z=sub(m,ImageChops.offset(m,-1,-2));ImageDraw.Draw(z).ellipse((sh[0]-9,sh[1]-9,sh[0]+9,sh[1]+9),fill=0);c.paste(SH+(255,),(0,0),z)
    if held: held()
    at,n=forearm(c,el,ha);L=hypot(ha[0]-el[0],ha[1]-el[1])
    k=min(6,L*.3);a,b=at(k,-6.6),at(k,6.6);z0,z1=at(k-4,7),at(k-4,-7)
    m=Image.new('L',(N,N));ImageDraw.Draw(m).polygon([a,b,z0,z1],fill=255)
    c.paste(WH+(255,),(0,0),m);d=ImageDraw.Draw(c)
    d.line((*a,*b),fill=OUT+(255,));d.line((*a,*z1),fill=OUT+(255,));d.line((*b,*z0),fill=OUT+(255,))
    e,f=at(k-4,-5),at(k-4,5);d.line((*e,*f),fill=SH+(255,))
def _mouse():
    """The picture's own mouse: its visible front and desk shadow are kept, only the back that the paw covers is drawn."""
    o=Image.new('RGBA',(N,N));d=ImageDraw.Draw(o);px,q=o.load(),P.load();O=(1,1,2,255)
    for y in range(102,111):
        for x in range(48,70):
            v=q[x,y]
            if v[3] and v[0]>v[2]+30 and v[0]<130 and (y>=108 or x<50+(y-101)*1.6): px[x,y]=v
    hull=[(50,102),(52,100),(55,99),(61,99),(65,100),(68,102),(69,104),(69,107),(66,108),(64,109),(59,109),(56,107),(52,105),(50,103)]
    d.polygon(hull,fill=(46,50,69,255),outline=O)
    d.line([(53,101),(56,100),(61,100),(64,101)],fill=(101,108,123,255));d.line([(52,102),(55,101),(62,101),(66,103)],fill=(78,91,112,255))
    d.line([(60,104),(62,103),(66,103)],fill=(86,95,112,255))
    for y in range(103,110):
        for x in range(50,70):
            v=q[x,y]
            if v[3] and v[0]<=v[2]+6 and (y>=106 or x>=64 or (y==105 and x>=58)): px[x,y]=v
    d.line([(60,101),(62,103),(64,105)],fill=(24,24,36,255));d.point([(61,102),(62,102)],fill=(116,132,142,255))
    d.line((69,98,69,103),fill=O);d.line((48,102,49,102),fill=(0,0,0,0))
    return o
MOUSE=_mouse()
def mouse(c): c.alpha_composite(MOUSE)
EX=((55,62),(74,81))
def head(p):
    h=HEAD.copy();px=h.load();d=ImageDraw.Draw(h);e=p.get('eye','open');k=p.get('look',0)
    if e=='open' and k:
        o=HEAD.load()
        for a,b in EX:
            for y in range(35,42):
                for x in range(a,b+1): px[x,y]=o[x-k,y] if a<=x-k<=b else (250,215,164,255)
    if e in('shut','happy','half','tight'):
        L=lambda *p:d.line(p,fill=INK+(255,))
        for a,b,f in((55,63,1),(74,82,-1)):
            if e=='half': d.rectangle((a,35,b,37),fill=SK+(255,));L(a,38,b,38);continue
            d.rectangle((a,35,b,41),fill=SK+(255,));d.rectangle((a,41,b,42),fill=(247,196,130,255))
            if e=='shut': L(a+2,40,b-2,40);d.point([(a+1,39),(b-1,39)],fill=INK+(255,))
            elif e=='happy': L(a+3,37,b-3,37);d.point([(a+2,38),(b-2,38),(a+1,39),(b-1,39)],fill=INK+(255,))
            else:
                x0,x1=(a+1,b-1) if f>0 else (b-1,a+1)
                L(x0,36,x1,39);L(x0,41,x1,39);L(x0,37,x1,39)
    if e=='wide':
        for a,b in EX: d.rectangle((a,35,b,41),fill=(255,255,255,255));d.rectangle((a+3,37,a+4,39),fill=INK+(255,))
    if p.get('slip'): b=h.crop((51,32,88,45));h.paste(h.crop((51,31,88,32)),(51,32));h.paste(b,(51,33))
    fog=p.get('fog',0);gl=p.get('glint')
    for x0,x1 in((53,64),(73,84)):
        for y in range(35,44):
            for x in range(x0,x1+1):
                r=px[x,y]
                if sum(r[:3])<230 and not(x0+2<=x<=x1-1 and 35<y<42): continue
                if fog: px[x,y]=tuple(int(v+(q-v)*(.45 if fog==1 else .78))//8*8 for v,q in zip(r[:3],(240,246,252)))+(255,)
                if gl is not None and 0<=(x-x0)+(y-35)-gl<3: px[x,y]=(255,255,255,255)
    y=p.get('yawn',0)
    if y:
        jaw=h.crop((44,49,92,60)).resize((48,11+y),0);h.paste((0,0,0,0),(44,49,92,60));h.alpha_composite(jaw,(44,49));d=ImageDraw.Draw(h);w=2+(y+1)//2
        d.ellipse((69-w,51,69+w,53+y),fill=(112,36,40,255),outline=(74,34,30,255))
        if y>2:
            d.ellipse((69-w+2,51+y-y//3,69+w-2,52+y),fill=(224,120,116,255))
            for x in(69-w+2,69+w-2): d.line((x,52,x,53),fill=(255,250,238,255))
        d.line((62,51,67,51),fill=(90,66,48,255));d.line((71,51,76,51),fill=(90,66,48,255));d.line((69,48,69,50),fill=INK+(255,))
    if p.get('lick'): d=ImageDraw.Draw(h);d.ellipse((63,52,69,57),fill=(224,120,116,255),outline=(112,36,40,255))
    for s,(a,b) in((p.get('earL',0),(43,59)),(p.get('earR',0),(76,91))):
        if s:
            t=h.crop((a,9,b+1,17));h.paste((0,0,0,0),(a,9,b+1,17));h.paste(t,(a+(-1 if a<60 else 1),10),t)
    return h
def rot(l,deg,cx,cy):
    b=l.resize((512,512),0).rotate(deg,Image.NEAREST,center=(cx*4,cy*4));return b.resize((N,N),0)
def zed(d,x,y,k=5):
    c=(140,160,220,255);d.line((x,y,x+k,y),fill=c);d.line((x+k,y,x,y+k),fill=c);d.line((x,y+k,x+k,y+k),fill=c)
MON=Image.new('RGBA',(N,N));MON.paste(P.crop((106,48,128,100)),(106,48))
COLLAR=cut(sub(poly([(51,55),(50,59),(56,66),(61,71),(65,67),(68,64),(75,64),(79,70),(82,62),(83,56),(79,52),(56,52)]),HM))
def mugview(t):
    """The mug seen from the front as it tips to the mouth: 0 level, 1 rim almost edge-on, 2 and 3 no opening, the base shows."""
    m=MUG.copy();d=ImageDraw.Draw(m);d.rectangle((5,102,19,104),fill=(0,0,0,0));O=(1,1,2,255)
    d.line((8,103,16,103),fill=O);d.line((6,102,7,102),fill=O);d.line((17,102,18,102),fill=O)
    d.line((8,102,16,102),fill=(158,152,148,255));d.point([(5,101),(19,101)],fill=O)
    if not t: return m
    body=MUG.crop((5,91,20,101));hd=MUG.crop((0,88,6,99));o=Image.new('RGBA',(N,N));d=ImageDraw.Draw(o)
    y0={1:90,2:88,3:88}[t];h={1:11,2:9,3:7}[t];b={1:2,2:6,3:9}[t]
    if b>2:
        d.ellipse((5,y0+h-b//2-1,19,y0+h+b//2+1),fill=(158,112,82,255),outline=O)
        d.ellipse((8,y0+h-b//2+1,16,y0+h+b//2-1),fill=(234,205,165,255),outline=(140,104,74,255))
        q=Image.new('L',(N,N));ImageDraw.Draw(q).rectangle((5,y0,19,y0+h-b//2+1),fill=255);ImageDraw.Draw(q).ellipse((5,y0+h-b-1,19,y0+h),fill=255)
        l=Image.new('RGBA',(N,N));l.paste(body.resize((15,h+1),0),(5,y0));o.paste(l,(0,0),q)
        d.arc((5,y0+h-b-1,19,y0+h),10,170,fill=(140,104,74,255))
        d.line((5,y0,5,y0+h),fill=(86,84,88,255));d.line((19,y0,19,y0+h),fill=O)
        d.line((6,y0-1,18,y0-1),fill=(217,231,237,255));d.line((7,y0-2,17,y0-2),fill=O);d.point([(6,y0-1),(18,y0-1)],fill=O)
    else:
        o.paste(body.resize((15,h),0),(5,y0));d.ellipse((5,y0-4,19,y0),fill=(102,57,42,255),outline=(217,231,237,255));d.arc((5,y0-5,19,y0-1),180,360,fill=O)
        d.line((19,y0-2,19,y0+h),fill=O);d.line((7,y0+h+1,17,y0+h+1),fill=O);d.line((6,y0+h,18,y0+h),fill=(158,152,148,255));d.point([(5,y0+h),(6,y0+h),(18,y0+h)],fill=O)
    o.alpha_composite(hd.resize((6,11 if t<3 else 9),0),(0,y0-1))
    return o
MUGV=[mugview(t) for t in range(4)]
def flip(l):
    """Mirror the mug on its own spot (x 0-19) so the handle points at the cat."""
    o=Image.new('RGBA',(N,N));o.paste(l.crop((0,0,20,N)).transpose(Image.FLIP_LEFT_RIGHT),(0,0));return o
MUGF=flip(MUGV[0]);ORIG=MUGREST;MUGREST=flip(MUGREST)
FOREM=poly([(33,81),(52,81),(53,86),(56,89),(60,91),(64,93),(69,95),(69,110),(33,110)])
SHIRTL=cut(sub(LM,FOREM));FORE=cut(ImageChops.darker(LM,FOREM))
def slide(c,n):
    """Mouse hand moves n px: shirt, tie and cuff stay put, the forearm stretches from the cuff and carries paw and mouse."""
    c.alpha_composite(SHIRTL);px,f=c.load(),FORE.load()
    for y in range(81,111):
        for x in range(33,70+n):
            q=x-n if x>=60+n else 47+int((x-47)*13/(13+n)) if x>47 else x
            v=f[q,y] if q<70 else (0,0,0,0)
            if v[3]: px[x,y]=v
            elif x<70 and f[x,y][3] and not px[x,y][3]: px[x,y]=(126,72,66,255)
def lift(c,n):
    """Keyboard paw taps: only the paw lifts, the sleeve and shirt stay."""
    put(c,ARMR);cuff=c.crop((88,74,99,82));d=ImageDraw.Draw(c);b=(91,82,105,94);t=ARMR.crop((b[0],b[1],b[2]+1,b[3]+1))
    for y in range(94-n,95): d.line((91,y,105,y),fill=(24,28,42,255))
    c.alpha_composite(t,(b[0],b[1]-n))
    c.alpha_composite(cuff,(88,74))  # the paw slides up under the cuff
def scene(p):
    g=p.get;c=Image.new('RGBA',(N,N));c.alpha_composite(CHAIR);sl=g('slump',0)
    T=TORSOU if g('armsup') else {(1,0):TL,(0,1):TR,(1,1):TB}.get((int(isinstance(g('L'),tuple)),int(isinstance(g('R'),tuple))),TORSO)
    if sl:  # slumping folds the shirt between shoulder and cuff; the cuffs stay on the desk with the arms
        t=Image.new('RGBA',(N,N));t.paste(T.crop((0,40,N,80)).resize((N,40-sl),0),(0,40+sl));t.paste(T.crop((0,80,N,N)),(0,80));T=t
    put(c,T,0,0,94);(sl or isinstance(g('L'),tuple) or isinstance(g('R'),tuple)) and ImageDraw.Draw(c).line((33,93,90,93),fill=K+(255,))
    if isinstance(g('L'),tuple) and g('L')[1][1]<73 and not g('armsup'):
        (sx,sy),(ex,ey),_h=g('L');q=(ex+(sx-ex)*.45,ey+(sy-ey)*.45+7);d=ImageDraw.Draw(c)
        d.polygon([q,(47,81),(48,86),(56,86),(54,66)],fill=_w);d.line([q,(46,80),(48,86)],fill=K+(255,));d.line([(q[0]+2,q[1]),(47,80),(49,86)],fill=_s)
    c.alpha_composite(STATIC)
    L,R=g('L'),g('R');hx,hy=g('head',(0,0));m=g('mug',(0,0));h=head(p)
    if g('lean'): h=rot(h,g('lean'),69,58)
    if R is None: put(c,ARMR)
    elif isinstance(R,int) or R=='tap': lift(c,1 if R=='tap' else -R)
    if R is not None: ImageDraw.Draw(c).line((90,94,105,94),fill=K+(255,))
    if L is None: put(c,ARML)
    elif isinstance(L,int): slide(c,L)
    else: mouse(c)
    if g('mug') is None: put(c,MUGREST)
    front=g('front')
    if front=='split': arm(c,*R)  # sleeve behind the head, forearm in front of the chin
    if not front: 
        if isinstance(R,tuple): arm(c,*R)
        if isinstance(L,tuple): arm(c,*L)
    if g('armsup'): c.alpha_composite(COLLAR)
    put(c,h,hx,hy)
    held=(lambda:put(c,MUGF if g('view')=='f' else MUGV[g('view',0)],*m)) if g('mug') else None
    if front:
        if isinstance(R,tuple): arm(c,*R,None,front!='split')
        if isinstance(L,tuple): arm(c,*L,held)
    if isinstance(R,tuple): c.alpha_composite(MON)
    d=ImageDraw.Draw(c)
    if g('bub'):
        b=g('bub');x,y=74+hx,48+hy;d.ellipse((x,y,x+b,y+b),fill=(200,232,252,255),outline=(110,165,205,255));d.point((x+b//3,y+b//3),fill=(255,255,255,255))
    for z in g('z',()): zed(d,*z)
    for x,y in g('st',()): d.rectangle((x,y,x+1,y+1),fill=(201,206,214,255))
    if g('bang'): d.rectangle((96,2,98,8),fill=(217,58,58,255));d.rectangle((96,10,98,12),fill=(217,58,58,255))
    if g('heart'):
        x,y=g('heart');d.rectangle((x,y,x+2,y+2),fill=(224,86,86,255));d.rectangle((x+4,y,x+6,y+2),fill=(224,86,86,255));d.rectangle((x,y+2,x+6,y+3),fill=(224,86,86,255));d.rectangle((x+1,y+4,x+5,y+4),fill=(224,86,86,255));d.rectangle((x+2,y+5,x+4,y+5),fill=(224,86,86,255));d.point((x+3,y+6),fill=(224,86,86,255))
    return c
S0=((4,80),(7,76));S1=((6,79),(4,74))
REST=((88,77),(100,88),(78,96))
def lerp(a,b,t): return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def frames(s):
    if s=='idle':
        a,b=dict(st=S0),dict(st=S1,head=(0,1))
        return [(a,1.1),(b,1.1),({**a,'eye':'shut'},.14),({**a,'look':-2},.9),({**a,'look':-2,'earL':1},.13),({**a,'look':-2},.13),({**a,'look':-2,'earL':1},.13),({**b,'look':-2},.7),({**b,'eye':'shut'},.14),({**a,'look':2},1),({**b,'look':2,'earR':1},.14),({**b,'look':2},.6),({**a,'look':2,'R':'tap'},.14),({**a,'look':2},.14),({**a,'look':2,'R':'tap'},.14),({**a,'look':2},.5)]
    if s in('work','alarmWork'):
        w=[(dict(look=2,st=S0,R='tap'),.18),(dict(look=2,st=S0,head=(0,1)),.18),(dict(look=2,st=S0,R='tap',head=(0,1)),.18),(dict(look=2,st=S1),.18),(dict(look=2,st=S1,L=1),.25),(dict(look=1,st=S1,L=2,head=(0,1)),.35),(dict(look=1,st=S0,L=1),.25)]
        if s=='alarmWork': return [({**p,'eye':'wide'},d) for p,d in w]
        return w*2+w[:2]+[(dict(look=0,st=S0,eye='shut'),.14)]+w[2:]
    if s=='done': return [(dict(eye='happy',st=S0),.6),(dict(eye='happy',st=S1,head=(0,1)),.6)]
    if s=='alarm': return [(dict(eye='wide',st=S0),.6),(dict(eye='wide',st=S1,head=(0,1)),.6)]
    if s=='glasses':
        q=lambda e,h:((88,71),e,h);low=dict(slip=1,eye='half')
        way=[q((94,79),(102,72)),q((95,79),(101,64)),q((96,79),(98,57)),q((97,78),(93,53))]
        t1,t2=q((97,78),(90,51)),q((97,77),(89,49))
        f=[(dict(st=S0),.6),(dict(st=S0,slip=1),.35),({**low,'st':S1,'head':(0,1)},.55),({**low,'st':S1,'head':(0,1),'R':-2},.09)]
        f+=[({**low,'st':S1,'head':(0,1),'R':w,'front':1},d) for w,d in zip(way,(.09,.08,.08,.1))]
        f+=[({**low,'st':S1,'head':(0,1),'R':t1,'front':1},.16),(dict(st=S0,eye='shut',R=t2,front=1),.28)]
        f+=[(dict(st=S0,R=t2,front=1,glint=k),.08) for k in(0,4,8,12)]+[(dict(st=S0,R=t1,front=1),.2)]
        f+=[(dict(st=S0,R=w,front=1),d) for w,d in zip(way[::-1],(.1,.1,.11,.12))]+[(dict(st=S1,R=-1),.1),(dict(st=S1,eye='happy'),.9)]
        return f
    if s=='coffee':
        A=lambda h,e,sh=(47,72):(sh,e,h);a=dict(front=1)
        reach=[(dict(a,st=S1,look=-2,L=A((36,89),(38,78))),.11),(dict(a,st=S1,look=-2,L=A((29,92),(36,81))),.12)]
        grip=dict(a,st=S0,look=-2,L=A((22,95),(35,82)))
        M=lambda mug,h,e,**k:dict(a,mug=mug,L=A(h,e),**k)
        l1=M((3,-7),(25,88),(36,81),look=-2,view='f');l2=M((12,-13),(34,82),(39,83),look=-2,view='f');l25=M((31,-19),(42,79),(38,84),look=-1)
        l3=M((49,-18),(51,80),(37,86));hold=M((55,-20),(57,77),(38,85))
        chin=M((57,-32),(58,67),(39,83),view=1,eye='half',fog=1)
        s1=M((57,-37),(58,62),(39,81),view=2,eye='shut',fog=2);s2=M((57,-38),(58,61),(39,80),view=3,eye='shut',fog=2,head=(0,-1));s3=M((57,-39),(58,60),(39,79),view=3,eye='shut',fog=2,head=(0,-2))
        f=[(dict(st=S0,look=-2),.6)]+reach+[(grip,.25),(l1,.12),(l2,.1),(l25,.09),(l3,.1),(hold,.35),(chin,.3)]
        f+=[(s1,.35),(s2,.5),(s3,.25),(s2,.3),(s3,.25),(s2,.4),(s1,.15),({**chin,'fog':2,'eye':'shut'},.15),({**hold,'fog':2,'eye':'happy','head':(0,1)},.8)]
        f+=[({**x,'eye':'happy','fog':1},.12) for x in(l3,l25,l2,l1)]+[(dict(grip,look=0,eye='happy'),.2),(dict(reach[0][0],look=0,eye='happy',heart=(98,16)),.13),(dict(eye='happy',st=S1,heart=(99,12)),.5),(dict(eye='happy',st=S0,heart=(98,8)),.6)]
        return f
    if s=='groom':
        A=lambda h,e,sh=(48,69):(sh,e,h);a=dict(front=1,st=S0)
        r1=dict(a,L=A((54,80),(37,86),(47,73)));r2=dict(a,L=A((56,70),(37,83),(47,72)))
        lick=[(dict(a,L=A((57,63),(37,79)),eye='half',yawn=2,lick=1,head=(-1,1)),.2),(dict(a,L=A((58,60),(37,77)),eye='shut',yawn=1,head=(-1,1),st=S1),.18)]
        w=[((52,51),(33,67),0,0),((50,45),(32,62),0,0),((49,39),(32,57),1,1),((51,34),(34,52),1,2),((52,39),(34,57),1,2),((52,46),(33,63),0,1)]
        rub=[(dict(a,L=A(h,e),eye='shut',earL=k,head=(1,y),lean=-4),.15) for h,e,k,y in w]
        return [(dict(st=S0),.5),(r1,.1),(r2,.1)]+lick*3+rub*2+[(dict(r2,eye='shut'),.12),(dict(r1,eye='happy'),.12),(dict(st=S1,eye='happy'),.8)]
    if s=='stretch':
        low=lambda le,l,re,r:dict(L=((44,73),le,l),R=((90,70),re,r),front=1,st=S0)
        up=lambda le,l,re,r,dx=0,dy=0:dict(L=((51,67),(le[0]+dx,le[1]+dy),(l[0]+dx,l[1]+dy)),R=((87,67),(re[0]+dx,re[1]+dy),(r[0]+dx,r[1]+dy)),st=S0,armsup=1)
        a=up((38,79),(32,68),(98,78),(103,67));b=up((35,71),(31,54),(100,70),(102,53))
        c=up((33,58),(26,36),(102,57),(108,35));P1=((36,47),(27,21),(100,46),(109,20))
        d,dl,dr=up(*P1),up(*P1,-1,-1),up(*P1,1,-1);t='tight'
        F=lambda q,y,e,hd=(0,0),**k:{**q,'eye':e,'yawn':y,'head':hd,**k}
        E=dict(earL=1,earR=1)
        return [(dict(st=S0,eye='half'),.6),(F({'st':S1},1,'half',(0,1)),.2),(F({'st':S1},2,'half',(0,1)),.2),(F(a,3,'shut'),.12),(F(b,4,'shut'),.11),(F(c,5,t,(0,-1)),.12),
            (F(d,6,t,(0,-1),**E),.35),(F(dl,7,t,(-1,-2),**E),.45),(F(d,7,t,(0,-2),**E),.12),(F(dr,7,t,(1,-2),**E),.45),(F(d,5,t,(0,-1),**E),.2),
            (F(c,3,'shut'),.16),(F(b,1,'shut'),.14),(F(a,0,'shut',(0,1)),.14),(dict(st=S1,eye='shut',head=(0,2)),.45),(dict(st=S0,eye='happy',head=(0,1)),.7),(dict(st=S0),.5)]
    if s=='sleep':
        nod=[(dict(eye='half',head=(0,1)),.9),(dict(eye='shut',head=(0,4),slump=1),.5),(dict(eye='half',head=(0,1)),.5),(dict(eye='shut',head=(-1,8),slump=3,lean=3),.25),(dict(eye='shut',head=(-3,20),slump=7,lean=5),.14)]
        z=((94,46),(101,34),(108,22));o=[]
        for i in range(8):
            u=i%4;dn=(0,1,1,0)[u];b=(0,4,7,4)[u]
            o.append((dict(eye='shut',head=(-5,34-dn),slump=12-dn,lean=7,bub=b,z=[(x+u,y-2*u) for j,(x,y) in enumerate(z) if j<=i//2],earL=int(i==5)),.55))
        return nod+o
    if s=='wake':
        z=dict(eye='shut',head=(-5,34),slump=12,lean=7,z=[(94,46)])
        return [(z,.3),({**z,'earL':1,'z':()},.2),(dict(eye='wide',head=(0,-3),bang=1),.35),(dict(eye='wide',head=(0,-2),bang=1),.3),(dict(eye='shut'),.12),(dict(eye='open'),.3),(dict(eye='shut'),.12),(dict(eye='happy',head=(0,1)),1)]
# How a pose plays: over and over, once (holding its last frame), or a first
# part once and the rest over and over (Som nods off once, then sleeps on).
ONCE=('glasses','groom','stretch','coffee','wake')
INTRO={'sleep':5}
STRIPS=('idle','work','done','alarm','alarmWork','glasses','groom','stretch','coffee','sleep','wake')
def seconds(s): return round(sum(d for _,d in frames(s)),2)
def step(part,idx,begin,once):
    D=round(sum(d for _,d in part),3);t=0;T=[]
    for _,d in part: T.append(t);t+=d
    return (f'<animateTransform attributeName="transform" type="translate" values="{";".join(f"0 {-N*i}" for i in idx)}" '
            f'keyTimes="{";".join(f"{x/D:.4f}" for x in T)}" dur="{D}s"'+(f' begin="{begin}s"' if begin else '')
            +' calcMode="discrete" '+('fill="freeze"/>' if once else 'repeatCount="indefinite"/>'))
def strip(s):
    fr=frames(s);uniq=[];idx=[]
    for p,_ in fr:
        im=scene(p)
        if im not in uniq: uniq.append(im)
        idx.append(uniq.index(im))
    n=len(uniq);sh=Image.new('RGBA',(N,N*n))
    for i,im in enumerate(uniq): sh.paste(im,(0,N*i))
    al=sh.getchannel('A').point(lambda v:255*(v>127));q=sh.convert('RGB').quantize(127,method=Image.MEDIANCUT,dither=Image.NONE)
    pal=[0,0,0]+q.getpalette()[:381];q=q.point(lambda v:v+1);q.putpalette(pal)
    q.paste(0,(0,0),ImageChops.invert(al));b=io.BytesIO();q.save(b,'PNG',optimize=True,transparency=0)
    k=INTRO.get(s,0)
    a=(step(fr[:k],idx[:k],0,True)+step(fr[k:],idx[k:],round(sum(d for _,d in fr[:k]),3),False)) if k else step(fr,idx,0,s in ONCE)
    return f'<image width="{N}" height="{N*n}" style="image-rendering:pixelated" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}">{a}</image>'
def check():
    """Cut up and put back together at rest, the parts must give the original picture (but for the turned mug)."""
    global MUGREST
    turned=MUGREST;MUGREST=ORIG;a,b=scene({}).load(),P.load();MUGREST=turned
    bad=[(x,y) for x in range(N) for y in range(N) if (a[x,y] if a[x,y][3] else 0)!=(b[x,y] if b[x,y][3] else 0)]
    assert not bad,f'{len(bad)} pixels differ from the original at rest: {bad[:8]}'
