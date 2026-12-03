# Builds share/dimo-share.png (1170x2532 phone wallpaper) from the QR PNGs.
from PIL import Image, ImageDraw, ImageFont
import os
D=os.path.dirname(os.path.abspath(__file__))
W,H=1170,2532
img=Image.new("RGB",(W,H))
top,bot=(20,50,74),(31,90,110)
d=ImageDraw.Draw(img)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip(top,bot)))
G="/System/Library/Fonts/Supplemental/Georgia Bold.ttf"; A="/System/Library/Fonts/Avenir Next.ttc"
f=lambda p,s,i=0: ImageFont.truetype(p,s,index=i)
def c(y,txt,font,fill="white"):
    w=d.textlength(txt,font=font); d.text(((W-w)/2,y),txt,font=font,fill=fill)
c(300,"D I M O",f(G,190))
c(540,"Mission Trip",f(A,64,0),"#f3d9c2")
d.line([(435,660),(735,660)],fill="#c8692b",width=6)
c(710,"San Ysidro, Honduras",f(A,72,8))
c(810,"March 7-12, 2027",f(A,64,0))
c(900,"$1,650  ·  $100 deposit to register",f(A,46,0),"#d7e3ea")
q=440
for i,(name,label) in enumerate([("dimo-qr-trip-info","Trip Info"),("dimo-qr-register","Register")]):
    x=95+i*(q+100); y=1220
    d.rounded_rectangle([x-20,y-20,x+q+20,y+q+20],radius=36,fill="white")
    img.paste(Image.open(f"{D}/qr/{name}.png").convert("RGB").resize((q,q),Image.NEAREST),(x,y))
    lf=f(A,60,8); w=d.textlength(label,font=lf); d.text((x+(q-w)/2,y+q+60),label,font=lf,fill="white")
c(1960,"Scan with your phone camera",f(A,44,0),"#d7e3ea")
c(2040,"Info meetings: Dec 15 · Jan 15 · Feb 15",f(A,44,0),"#d7e3ea")
c(2100,"Discovery Church, Orlando",f(A,44,0),"#d7e3ea")
os.makedirs(f"{D}/share",exist_ok=True); img.save(f"{D}/share/dimo-share.png")
