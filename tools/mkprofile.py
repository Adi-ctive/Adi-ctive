# Builds every graphic on the profile page, in the portfolio's own language.
from PIL import Image, ImageDraw, ImageFont
import os
SS=2
BG=(4,7,13); CARD=(9,14,21); EDGE=(25,34,46)
WHITE=(255,255,255); MUT=(207,219,228); DIM=(125,138,151)
OR=(255,122,30); BLUE=(159,220,255)
AF=os.path.join(os.path.dirname(__file__),'..','brand','archivo.ttf')
def f(s,w='Regular'):
    ft=ImageFont.truetype(AF,int(s*SS)); ft.set_variation_by_name(w); return ft
def ls(d,xy,t,ft,fill,sp=0):
    x,y=xy
    for ch in t:
        d.text((x,y),ch,font=ft,fill=fill); x+=d.textlength(ch,font=ft)+sp*SS
    return x
def lsw(d,t,ft,sp=0):
    return sum(d.textlength(c,font=ft)+sp*SS for c in t)

def section(label, out, w=1000, h=78):
    im=Image.new('RGB',(w*SS,h*SS),BG); d=ImageDraw.Draw(im)
    d.rectangle([0,int(30*SS),int(5*SS),int(52*SS)],fill=OR)
    x=ls(d,(18*SS,int(30.5*SS)),label.upper(),f(20,'SemiBold'),WHITE,3.0)
    d.line([(x+int(16*SS),int(42*SS)),((w-6)*SS,int(42*SS))],fill=EDGE,width=int(1*SS))
    im.resize((w,h),Image.LANCZOS).save(out)

def card(name, line, tags, out, w=1000):
    probe=ImageDraw.Draw(Image.new('RGB',(10,10)))
    ft=f(17); maxw=(w-60)*SS; words=line.split(); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd).strip()
        if probe.textlength(t,font=ft)>maxw and cur: lines.append(cur); cur=wd
        else: cur=t
    if cur: lines.append(cur)
    h=78+26*len(lines)+16+46
    im=Image.new('RGB',(w*SS,h*SS),BG); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,(w-1)*SS,(h-1)*SS],radius=int(10*SS),fill=CARD,outline=EDGE,width=int(1*SS))
    d.rounded_rectangle([0,int(26*SS),int(4*SS),int(70*SS)],radius=int(2*SS),fill=OR)
    d.text((30*SS,26*SS),name,font=f(30,'SemiBold'),fill=WHITE)
    y=78
    for ln in lines:
        d.text((30*SS,y*SS),ln,font=ft,fill=MUT); y+=26
    tf=f(13,'Medium'); x=30*SS; ty=(h-42)*SS
    for tg in tags:
        tw=lsw(d,tg.upper(),tf,1.6)
        d.rounded_rectangle([x,ty,x+tw+int(22*SS),ty+int(27*SS)],radius=int(13*SS),outline=EDGE,width=int(1*SS))
        ls(d,(x+int(11*SS),ty+int(5*SS)),tg.upper(),tf,BLUE,1.6)
        x+=tw+int(32*SS)
    im.resize((w,h),Image.LANCZOS).save(out)

def stack(groups,out,w=1000):
    probe=ImageDraw.Draw(Image.new('RGB',(10,10))); ft=f(16)
    LX=168; laid=[]
    sep='   ' + chr(183) + '   '
    for title,items in groups:
        rows=[[]]; x=LX*SS
        for k,it in enumerate(items):
            seg=it+('' if k==len(items)-1 else sep)
            wseg=probe.textlength(seg,font=ft)
            if x+wseg>(w-10)*SS and rows[-1]:
                rows.append([]); x=LX*SS
            rows[-1].append(seg); x+=wseg
        laid.append((title,rows))
    PAD=22; LH=27
    h=PAD+sum(LH*len(r)+PAD+16 for _,r in laid)-16
    im=Image.new('RGB',(w*SS,h*SS),BG); d=ImageDraw.Draw(im)
    y=PAD
    for gi,(title,rows) in enumerate(laid):
        ls(d,(2*SS,(y+1)*SS),title.upper(),f(15,'SemiBold'),OR,2.0)
        yy=y
        for row in rows:
            x=LX*SS
            for seg in row:
                d.text((x,yy*SS),seg,font=ft,fill=MUT); x+=d.textlength(seg,font=ft)
            yy+=LH
        y=yy+PAD
        if gi<len(laid)-1:
            d.line([(2*SS,y*SS),((w-6)*SS,y*SS)],fill=(16,22,30),width=int(1*SS)); y+=16
    im.resize((w,h),Image.LANCZOS).save(out)
