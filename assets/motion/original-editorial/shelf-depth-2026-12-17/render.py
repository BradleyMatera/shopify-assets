from PIL import Image, ImageDraw, ImageFont
import subprocess,random
from pathlib import Path
P=Path(__file__).parent
W,H=576,1024
def font(n,bold=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',n)
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
ink='#233c39'; paper='#f4eddc';accent='#5c3539'
rng=random.Random(4488)
base=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(base)
for _ in range(6800):
 x,y=rng.randrange(W),rng.randrange(H)
 d.point((x,y),fill=rng.choice(('#eee5d1','#f9f2e4','#f2e9d9')))
d.text((40,109),'MATERA DIGITAL BOUTIQUE  /  SMALL SPACE NOTES',font=font(15,True),fill=ink)
d.line((40,140,535,140),fill='#b2a68e',width=1)
d.rounded_rectangle((63,338,510,641),radius=9,fill='#d9b184',outline='#74523a',width=2)
d.rectangle((64,338,509,368),fill='#825d43')
d.rectangle((64,627,509,641),fill='#9b7256')
for n in range(22):
 y=372+n*11
 d.line((65,y,508,y),fill=('#cfa476' if n%2 else '#deba93'),width=1)
d.line((64,640,510,640),fill='#5e4234',width=3)
d.text((76,344),'BACK OF SHELF',font=font(12,True),fill='#fff3dc')
d.text((74,657),'FRONT EDGE',font=font(12,True),fill='#634940')
d.line((40,862,535,862),fill='#b2a68e',width=1)
d.text((40,882),'A SIX-SECOND FIT CHECK',font=font(16,True),fill=ink)
def book(d,x,y,w,h,cover,title):
 d.rounded_rectangle((x+6,y+8,x+w+6,y+h+8),7,fill='#866854')
 d.rounded_rectangle((x,y,x+w,y+h),7,fill=cover)
 d.rectangle((x+9,y+8,x+w-6,y+h-8),fill='#e9ddbe')
 for j in range(6):
  d.line((x+16,y+18+j*4,x+w-13,y+18+j*4),fill='#c7b692',width=1)
 d.rounded_rectangle((x,y,x+15,y+h),5,fill=cover)
 d.text((x+34,y+h//2-14),title,font=font(17,True),fill=cover)
def arrow(d,x,y1,y2,color):
 d.line((x,y1,x,y2),fill=color,width=3)
 for y,s in [(y1,1),(y2,-1)]:
  d.polygon([(x,y),(x-7,y+s*12),(x+7,y+s*12)],fill=color)
def frame(i):
 t=i/24
 im=base.copy();d=ImageDraw.Draw(im)
 d.text((40,163),'Shelf depth',font=font(59,True),fill=ink)
 d.text((42,235),'Measure the deepest book.',font=font(24),fill=ink)
 # Smaller paperback holds, then the large format book slides to the same back stop.
 book(d,110,385,127,190,'#3c6f68','NOVEL')
 if t>=1.05:
  y=round(763-379*ease((t-1.05)/1.38))
  book(d,263,y,151,310,'#873f48','ATLAS')
 if t>=2.6:
  arrow(d,441,385,694,accent)
  d.line((423,694,476,694),fill=accent,width=2)
  d.line((423,640,476,640),fill=accent,width=2)
  d.text((245,721),'This book sticks out.',font=font(24,True),fill=accent)
 if t>=4.1:
  d.text((42,800),'Compare book depth to usable shelf depth.',font=font(19,True),fill=ink)
 return im
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'shelf-depth.mp4')],stdin=subprocess.PIPE)
for i in range(144):proc.stdin.write(frame(i).tobytes())
proc.stdin.close()
assert proc.wait()==0
frame(128).save(P/'poster.jpg',quality=90)
