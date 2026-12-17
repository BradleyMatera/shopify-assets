from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import random,subprocess,math
P=Path(__file__).parent; W,H,FPS,N=576,1024,24,180
ink='#23333d'; sea='#75ab97'; paper='#ede7d8'; rust='#9f4337'
def f(n,b=False,s=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVu'+('Serif' if s else 'Sans')+('-Bold' if b else '')+'.ttf',n)
def t(d,x,y,txt,n,color=ink,b=False,s=False,a=None):d.text((x,y),txt,font=f(n,b,s),fill=color,anchor=a)
def e(x): x=max(0,min(1,x));return x*x*(3-2*x)
base=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(base);r=random.Random(176)
for i in range(8000):d.point((r.randrange(W),r.randrange(H)),r.choice(('#e5decd','#f5eedf','#e8dfd0')))
d.line((44,110,532,110),fill=ink,width=2)
t(d,44,125,'MATERA DIGITAL BOUTIQUE  /  BED NOTES',16,ink,True)
t(d,42,171,'Which way',62,ink,True,True)
t(d,44,244,'is up?',64,rust,True,True)
d.line((44,815,532,815),fill=ink,width=2)
t(d,44,843,'MARK ONE FOOT CORNER',20,rust,True)
t(d,44,875,'Use a laundry-safe fabric marker.',21,ink)
# Mattress elevation viewed straight down, centered at (288,548).
d.rounded_rectangle((174,360,402,731),radius=25,fill='#93634d')
d.rounded_rectangle((181,375,395,721),radius=23,fill='#f7ede2',outline='#553c36',width=3)
d.rounded_rectangle((194,384,279,460),radius=12,fill='#dedad0',outline='#b1a496',width=2)
d.rounded_rectangle((296,384,381,460),radius=12,fill='#dedad0',outline='#b1a496',width=2)
for y in range(469,714,24): d.line((187,y,388,y),fill='#dfd4c6',width=1)
def sheet(tag):
 p=Image.new('RGBA',(372,372));q=ImageDraw.Draw(p)
 q.rounded_rectangle((76,10,296,362),radius=28,fill=sea,outline='#365e50',width=3)
 q.rounded_rectangle((87,21,285,351),radius=22,outline='#b1d6c4',width=2)
 for row in range(38,347,12):
  for x in range(96,281,11):q.point((x,row),fill='#a8c8b7')
 for x,y,dx,dy in [(96,31,1,1),(276,31,-1,1),(96,341,1,-1),(276,341,-1,-1)]:
  q.line((x,y+dy*20,x,y,x+dx*20,y),fill='#345c4e',width=3)
 if tag:
  q.rounded_rectangle((222,305,284,341),radius=5,fill='#f3ead4',outline='#465043',width=2)
  t(q,253,323,'FOOT',16,rust,True,a='mm')
 return p
plain,marked=sheet(False),sheet(True)
def frame(i):
 t0=i/FPS; im=base.copy();d=ImageDraw.Draw(im)
 ang=90*(1-e((t0-1.25)/1.15))
 y=548+round(8*math.sin((t0-1.25)*math.pi/1.15)) if 1.25<t0<2.4 else 548
 q=(marked if t0>=3.65 else plain).rotate(ang,resample=Image.Resampling.BICUBIC,expand=True)
 im.paste(q,(288-q.width//2,y-q.height//2),q)
 if t0<1.24:
  t(d,288,767,'Sideways. Again.',27,rust,True,a='mm')
 elif t0>=3.65:
  d.line((355,685,427,738,480,738),fill=rust,width=3)
  t(d,481,761,'FOOT END',19,rust,True,a='ra')
  if t0<4.35:
   v=int(14+12*e((t0-3.65)/.7));d.ellipse((355-v,685-v,355+v,685+v),outline=rust,width=2)
 else:
  t(d,288,767,'Find a bottom corner.',25,ink,a='mm')
 return im
def main():
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'sheet-corner.mp4')]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(N):p.stdin.write(frame(i).tobytes())
 p.stdin.close();assert p.wait()==0
 frame(132).save(P/'poster.jpg',quality=87)
if __name__=='__main__':main()
