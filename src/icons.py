from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
OUT="site"
svg=__import__('lib').LOGO_SVG.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"','')
open(f"{OUT}/favicon.svg","w").write(svg)
def icon(sz):
    s=sz*4; im=Image.new("RGBA",(s,s),(0,0,0,0)); d=ImageDraw.Draw(im)
    g=Image.new("RGBA",(s,s)); gd=ImageDraw.Draw(g)
    for y in range(s):
        t=y/s; c=tuple(int(a+(b-a)*t) for a,b in zip((44,198,192),(11,95,110))); gd.line([(0,y),(s,y)],fill=c+(255,))
    m=Image.new("L",(s,s),0); ImageDraw.Draw(m).rounded_rectangle([0,0,s-1,s-1],radius=int(s*.28),fill=255); im.paste(g,(0,0),m)
    k=s/100
    pts=[(50,22),(39,26),(35,36),(37,51),(38,62),(45,71),(49,62),(50,58),(51,62),(55,71),(62,62),(63,51),(65,36),(61,26)]
    d.polygon([(x*k,y*k) for x,y in pts],fill="white")
    return im.resize((sz,sz),Image.LANCZOS)
icon(180).save(f"{OUT}/apple-touch-icon.png")
icon(64).save(f"{OUT}/favicon.ico",sizes=[(16,16),(32,32),(48,48),(64,64)])
# OG image
W,H=1200,630; im=Image.new("RGB",(W,H),"#0b3b46"); d=ImageDraw.Draw(im)
for r,c in [(420,(27,110,161)),(300,(226,98,44))]:
    pass
d.ellipse([820,-200,1400,380],fill="#0e6f74"); d.ellipse([950,380,1300,730],fill="#8a3d33")
def f(sz,b=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
im.paste(icon(110),(80,70),icon(110))
d.text((210,85),"AG Dental",font=f(54),fill="white"); d.text((212,148),"A BRAND OF AG HEALTHCARE",font=f(22),fill="#ffc7bb")
d.text((80,250),"Dental implants from ₹13,500",font=f(56),fill="white")
d.text((80,330),"Clear aligners & Invisalign · Painless root canal",font=f(34,False),fill="#cfdce8")
d.rounded_rectangle([80,430,560,500],radius=35,fill="#ff6f59"); d.text((112,446),"Call +91 98854 36838",font=f(30),fill="white")
im.save(f"{OUT}/assets/og.png",optimize=True)
