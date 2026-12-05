from PIL import Image, ImageDraw, ImageFont
import os
OUT="site"
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="24" fill="#1b6ea1"/><path d="M50 22c-9 0-15 6-15 14 0 5 2 9 2 15 0 8 2 20 8 20 5 0 4-13 5-13s0 13 5 13c6 0 8-12 8-20 0-6 2-10 2-15 0-8-6-14-15-14z" fill="#fff"/><path d="M50 22c-9 0-15 6-15 14 0 5 2 9 2 15" fill="none" stroke="#e2622c" stroke-width="5" stroke-linecap="round"/></svg>'
open(f"{OUT}/favicon.svg","w").write(svg)
def icon(sz):
    s=sz*4; im=Image.new("RGBA",(s,s),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,s-1,s-1],radius=int(s*.24),fill="#1b6ea1")
    k=s/100
    pts=[(50,22),(39,26),(35,36),(37,51),(38,62),(45,71),(49,62),(50,58),(51,62),(55,71),(62,62),(63,51),(65,36),(61,26)]
    d.polygon([(x*k,y*k) for x,y in pts],fill="white")
    return im.resize((sz,sz),Image.LANCZOS)
icon(180).save(f"{OUT}/apple-touch-icon.png")
icon(64).save(f"{OUT}/favicon.ico",sizes=[(16,16),(32,32),(48,48),(64,64)])
# OG image
W,H=1200,630; im=Image.new("RGB",(W,H),"#0d2b45"); d=ImageDraw.Draw(im)
for r,c in [(420,(27,110,161)),(300,(226,98,44))]:
    pass
d.ellipse([820,-200,1400,380],fill="#16466b"); d.ellipse([950,380,1300,730],fill="#7a3a22")
def f(sz,b=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
im.paste(icon(110),(80,70),icon(110))
d.text((210,85),"AG Dental",font=f(54),fill="white"); d.text((212,148),"MIYAPUR · HYDERABAD",font=f(22),fill="#ffb38f")
d.text((80,250),"Dental implants from ₹13,500",font=f(56),fill="white")
d.text((80,330),"Clear aligners & Invisalign · Painless root canal",font=f(34,False),fill="#cfdce8")
d.rounded_rectangle([80,430,560,500],radius=35,fill="#e2622c"); d.text((112,446),"Call +91 98854 36838",font=f(30),fill="white")
im.save(f"{OUT}/assets/og.png",optimize=True)
