from PIL import Image, ImageDraw, ImageFont

TERRAIN = ["ggsswwwgg","ggrs~w~sg","ggss~~ssg","lsssrrssg","ggss~~ssg","ggrs~w~sg","ggsswwwgg"]
COLORS = {"g":(63,122,78),"s":(201,176,120),"w":(29,95,122),"r":(90,95,102),"~":(122,74,110),"l":(232,210,122)}
ALLIES = [("Mara",1,3),("Fenn",0,1),("Bram",0,5),("Sella",1,2)]
FOES = [("Vex",7,3),("Rue",8,1),("Cobb",8,5),("Horror",7,2)]

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

def shot(path, title, allies, foes, highlights=(), banner=""):
    W,H = 1100,720
    img = Image.new("RGB",(W,H),(7,19,31)); d = ImageDraw.Draw(img)
    d.rectangle([0,0,W,70], fill=(11,42,61))
    d.text((24,18),"TIDEWATCH TACTICS", font=font(34), fill=(255,217,122))
    d.text((760,24),title, font=font(24), fill=(232,240,233))
    ts, ox, oy = 78, 40, 110
    for y,row in enumerate(TERRAIN):
        for x,ch in enumerate(row):
            x0,y0 = ox+x*ts, oy+y*ts
            d.rounded_rectangle([x0+2,y0+2,x0+ts-2,y0+ts-2],8, fill=COLORS[ch])
            if (x,y) in highlights:
                d.rounded_rectangle([x0+2,y0+2,x0+ts-2,y0+ts-2],8, outline=(255,217,122), width=5)
            if ch=="l":
                d.text((x0+22,y0+18),"LH", font=font(26), fill=(60,50,10))
    for name,x,y in allies:
        cx,cy = ox+x*ts+ts//2, oy+y*ts+ts//2
        d.ellipse([cx-30,cy-30,cx+30,cy+30], fill=(31,111,139), outline=(255,217,122), width=3)
        d.text((cx-24,cy-12),name[:4], font=font(20), fill=(255,255,255))
    for name,x,y in foes:
        cx,cy = ox+x*ts+ts//2, oy+y*ts+ts//2
        d.ellipse([cx-30,cy-30,cx+30,cy+30], fill=(139,47,47), outline=(255,255,255), width=3)
        d.text((cx-24,cy-12),name[:4], font=font(20), fill=(255,255,255))
    d.rectangle([790,110,1070,660], fill=(13,36,54), outline=(43,106,122), width=2)
    lines = ["Hold the lighthouse","reef!","","Blue keepers move on","gold tiles, attack red","raiders in range.","","Water + rock block.","Reef = +2 defense.","",banner]
    yy=140
    for ln in lines:
        d.text((815,yy),ln, font=font(22), fill=(232,240,233)); yy+=36
    img.save(path, quality=90)

shot("screenshots/1-start.jpg","Round 1",ALLIES,FOES,banner="Your move")
shot("screenshots/2-play.jpg","Round 3",
     [("Mara",3,3),("Fenn",2,1),("Bram",2,5),("Sella",3,2)],
     [("Vex",5,3),("Rue",6,1),("Cobb",6,5)],
     highlights=((4,3),(3,2),(3,4)), banner="Mara selected")
shot("screenshots/3-end.jpg","Victory",
     [("Mara",5,3),("Fenn",4,1),("Bram",4,5),("Sella",5,2)],[],
     banner="VICTORY - reef holds!")
print("shots done")
