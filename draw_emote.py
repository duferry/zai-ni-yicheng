from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, numpy as np

FONTS = os.path.join(os.environ.get('WINDIR', r'C:\Windows'), 'Fonts')
OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
W = H = 1024
img = Image.new('RGBA', (W,H), (0,0,0,0))

# warm winter-sky vertical gradient
top = np.array([251,245,225], dtype=np.float32)
bot = np.array([224,244,243], dtype=np.float32)
grad = np.zeros((H,W,3), dtype=np.float32)
for y in range(H):
    t = y/(H-1)
    grad[y,:,:] = top*(1-t) + bot*t
bg = Image.fromarray(np.dstack([grad.astype(np.uint8), np.full((H,W),255,np.uint8)]), 'RGBA')
mask = Image.new('L',(W,H),0)
ImageDraw.Draw(mask).rounded_rectangle([16,16,1008,1008], radius=116, fill=255)
img.paste(bg, (0,0), mask)
d = ImageDraw.Draw(img)

# soft moon
moon = Image.new('RGBA',(W,H),(0,0,0,0))
md = ImageDraw.Draw(moon)
md.ellipse([755,105,925,275], fill=(255,250,214,180))
md.ellipse([790,95,955,260], fill=(0,0,0,0))
img.alpha_composite(moon.filter(ImageFilter.GaussianBlur(1.5)))
d = ImageDraw.Draw(img)

# snowflakes
def snow(dr,cx,cy,r,col,w=6):
    for k in range(6):
        a=math.pi/3*k
        x2=cx+math.cos(a)*r; y2=cy+math.sin(a)*r
        dr.line((cx,cy,x2,y2),fill=col,width=w)
        for f in (0.55,0.8):
            bx=cx+math.cos(a)*r*f; by=cy+math.sin(a)*r*f
            for s in (-1,1):
                b=a+s*math.pi/3
                dr.line((bx,by,bx+math.cos(b)*r*0.28,by+math.sin(b)*r*0.28),fill=col,width=w)
snow(d,105,125,38,(112,171,184,220),5)
snow(d,905,300,30,(112,171,184,220),4)
snow(d,126,480,24,(112,171,184,200),4)
snow(d,878,560,22,(112,171,184,200),4)
snow(d,84,690,18,(112,171,184,160),4)
snow(d,940,760,22,(112,171,184,170),4)
# little snow specks
for sx,sy,sr in [(190,230,4),(230,110,3),(810,180,4),(860,420,3),(70,320,3),(940,105,3),(160,560,3),(880,690,3),(250,420,2),(760,620,2)]:
    d.ellipse([sx-sr,sy-sr,sx+sr,sy+sr],fill=(112,171,184,170))

# water (clipped by rounded mask)
water = Image.new('RGBA',(W,H),(0,0,0,0))
wd = ImageDraw.Draw(water)
pts=[(0,800)]
for x in range(0,W+10,10):
    pts.append((x, 800 + 16*math.sin(x/64.0)))
pts += [(W,H),(0,H)]
wd.polygon(pts, fill=(143,214,214,230))
wd.line([(x, 815+16*math.sin(x/64.0)) for x in range(0,W+10,10)], fill=(255,255,255,140), width=5)
wd.line([(x, 852+12*math.sin(x/50.0+1.0)) for x in range(0,W+10,10)], fill=(255,255,255,110), width=4)
wd.line([(x, 925+14*math.sin(x/70.0+2.0)) for x in range(0,W+10,10)], fill=(255,255,255,110), width=4)
img.paste(water, (0,0), Image.composite(water.getchannel('A'), Image.new('L',(W,H),0), mask))
d = ImageDraw.Draw(img)

# boat hull
hull=[(300,705),(716,705),(650,808),(370,808)]
d.polygon(hull, fill=(47,82,101,255))
d.line(hull+[hull[0]], fill=(24,53,68,255), width=12, joint='curve')
d.line([(320,730),(700,730)], fill=(240,196,98,255), width=12)
d.line([(350,775),(666,775)], fill=(87,139,154,255), width=8)
# bow lantern post
d.line([(700,705),(738,565)], fill=(57,87,101,255), width=14)
d.line([(738,565),(738,630)], fill=(57,87,101,255), width=8)
# lantern glow + body
glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
gd.ellipse([690,585,786,682], fill=(255,226,131,120)); glow=glow.filter(ImageFilter.GaussianBlur(18)); img.alpha_composite(glow); d=ImageDraw.Draw(img)
d.ellipse([705,600,770,667], fill=(255,198,82,255), outline=(110,75,37,255), width=8)
d.line([(738,578),(738,600)], fill=(110,75,37,255), width=6)
d.line([(738,668),(738,690)], fill=(110,75,37,255), width=8)
d.line([(711,636),(764,636)], fill=(255,231,153,240), width=5)

# mast and sail
d.line([(512,450),(512,704)], fill=(77,57,39,255), width=18)
# sail (one big curved quadrilateral, with gold stripes)
sail=[(528,458),(658,505),(682,666),(528,652)]
d.polygon(sail, fill=(248,202,103,255))
d.line(sail+[sail[0]], fill=(118,74,39,255), width=10, joint='curve')
d.line([(528,522),(658,560)], fill=(222,145,67,255), width=12)
d.line([(528,590),(682,622)], fill=(222,145,67,255), width=12)
# sail face? small red patch/seal on sail
d.rounded_rectangle([552,470,606,520], radius=10, fill=(176,58,43,255))
d.text((579,495), '渡', font=ImageFont.truetype(os.path.join(FONTS, 'simkai.ttf'), 40), anchor='mm', fill=(255,244,220,255))
# little pennant at mast top
d.polygon([(512,420),(584,440),(512,462)], fill=(176,58,43,255))
d.line([(512,412),(512,462)], fill=(77,57,39,255), width=10)

# face on hull
for ex in (435,575):
    d.ellipse([ex-17,730,ex+17,768], fill=(249,247,233,255))
    d.ellipse([ex-8,744,ex+8,762], fill=(23,45,54,255))
for ex in (395,615):
    d.ellipse([ex-22,745,ex+22,771], fill=(244,152,143,150))
d.arc([465,748,545,800], 15, 165, fill=(249,247,233,255), width=10)

# main title
title='载你一程'
font=ImageFont.truetype(os.path.join(FONTS, 'STKAITI.TTF'), 150)
d.text((512,205), title, font=font, anchor='mm', fill=(20,66,82,255), stroke_width=3, stroke_fill=(20,66,82,255))
# subtitle top-left small
ssf=ImageFont.truetype(r'C:\Windows\Fonts\simkai.ttf', 44)
d.text((96,90), '冬至 · 2026', font=ssf, anchor='lm', fill=(32,87,100,235))

# seal bottom right
d.rounded_rectangle([830,806,948,924], radius=16, fill=(160,56,42,255))
d.rounded_rectangle([842,818,936,912], radius=10, outline=(250,223,186,230), width=4)
d.text((889,864), '渡', font=ImageFont.truetype(r'C:\Windows\Fonts\simkai.ttf', 78), anchor='mm', fill=(255,244,224,255))

# border
d.rounded_rectangle([18,18,1006,1006], radius=112, outline=(28,69,82,255), width=22)
d.rounded_rectangle([42,42,982,982], radius=90, outline=(206,171,111,200), width=6)

full=img
full.save(os.path.join(OUT,'渡-载你一程-1024.png'))
small=img.resize((512,512), Image.Resampling.LANCZOS)
small.save(os.path.join(OUT,'渡-载你一程.png'))
print('wrote', os.path.join(OUT,'渡-载你一程.png'), os.path.getsize(os.path.join(OUT,'渡-载你一程.png')))