from PIL import Image, ImageDraw, ImageFont
import random, math
random.seed(41)
a=Image.new('RGB',(1000,1500),'#f7ebd8')
d=ImageDraw.Draw(a)
ink='#4a2b22'; red='#913b36'; wood='#a86439'; hi='#cc9861'
f=lambda n,k='Bold':ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-'+k+'.ttf',n) if k!='Regular' else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',n)
sans=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-Bold.ttf',n)
d.text((58,64),'THE DESSERT TABLE  /  MATERA DIGITAL',font=sans(25),fill=red)
d.text((51,124),'Cookies on',font=f(104),fill=ink)
d.text((50,240),'another level.',font=f(104),fill=ink)
d.ellipse((157,1024,854,1120),fill='#ead4ba')
# Pedestal and grain, intentionally illustrated.
d.ellipse((360,979,642,1082),fill='#824725',outline=ink,width=5)
d.polygon([(402,827),(598,827),(632,1013),(367,1013)],fill=wood)
d.arc((367,972,631,1056),6,169,fill=ink,width=6)
for xx in (390,417,447,479,522,558,597):
 d.line([(xx,945),(xx-5,974),(xx,1014)],fill='#784526',width=3)
d.ellipse((103,676,899,902),fill='#824725',outline=ink,width=6)
d.ellipse((103,645,899,864),fill=hi,outline=ink,width=6)
for i in range(10):
 y=731+i*7;d.arc((133+i*3,y-58,870-i*2,y+76),8,172,fill='#a87345',width=2)
def biscuit(cx,cy,rx,ry,shade,kind):
 d.ellipse((cx-rx,cy-ry+13,cx+rx,cy+ry+13),fill='#91512f',outline=ink,width=4)
 d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=shade,outline=ink,width=4)
 d.arc((cx-rx+8,cy-ry+7,cx+rx-7,cy+ry-7),185,337,fill='#f9d18f',width=4)
 for j in range(16):
  th=random.uniform(0,math.tau);r=random.random()**.5*.78;x=cx+math.cos(th)*rx*r;y=cy+math.sin(th)*ry*r
  if kind==0:
   z=random.randrange(4,10);d.polygon([(x-z,y),(x,y-z),(x+z,y-1),(x+4,y+z)],fill='#4a2b26')
  else:
   d.line((x-3,y+3,x+5,y-4),fill=random.choice(('#fff0b9','#913b36','#547165')),width=4)
biscuit(372,628,126,62,'#daa361',0);biscuit(568,614,140,60,'#dea95d',1)
biscuit(253,720,111,51,'#d59751',1);biscuit(488,721,136,61,'#e3b475',0);biscuit(716,706,106,58,'#e0a968',0)
for x,y in ((174,555),(790,562),(850,642),(113,651)):
 d.line((x-11,y,x+11,y),fill=red,width=4);d.line((x,y-11,x,y+11),fill=red,width=4)
d.text((60,1140),'10-inch acacia cake stand',font=f(55),fill=ink)
d.text((63,1226),'Natural base  •  Kalmar Home',font=sans(36),fill=red)
d.line((60,1351,940,1351),fill='#b69076',width=2)
d.text((63,1383),'Original illustration. Cookies not included.',font=sans(27),fill=ink)
a.save('dessert-pin.png',optimize=True)
a.resize((420,630)).save('preview.jpg',quality=91)
