from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,subprocess
F=Path('/usr/share/fonts/truetype/artifacts')
def font(n,s):return ImageFont.truetype(str(next(F.glob('*/'+n+'.ttf'))),s)
serif=font('PlayfairDisplay_700Bold',66); sub=font('Inter_700Bold',23); copy=font('Inter_400Regular',27)
bg='#f7efe4'; ink='#202c2b'; rust='#a53d27'; sage='#60796b'
def smooth(x):x=max(0,min(1,x));return x*x*(3-2*x)
def frame(t):
 a=Image.new('RGB',(576,1024),bg);d=ImageDraw.Draw(a)
 def txt(x,y,v,f,c=ink):d.text((x,y),v,font=f,fill=c,anchor='lt')
 txt(48,40,'MATERA DIGITAL BOUTIQUE',sub)
 d.line((48,84,528,84),fill=ink,width=2)
 txt(47,117,'Mind the',serif);txt(47,195,'hanger.',serif,rust)
 d.rounded_rectangle((56,328,520,791),radius=11,fill='#ece1d2',outline=ink,width=2)
 # A side-view closet. The top shelf and front rail stay fixed while the hanger lifts.
 d.rounded_rectangle((68,389,508,414),radius=4,fill=ink)
 d.line((83,484,493,484),fill=sage,width=6)
 dx=-90*(1-smooth(t/.9))*math.sin(t*1.1+1)
 lift=30*smooth((t-.85)/.54)-30*smooth((t-1.63)/.54)
 if t>2.85: lift+=31*smooth((t-2.85)/.78)-31*smooth((t-4.1)/.58)
 if t>2.85: dx+=70*smooth((t-3.42)/.84)-70*smooth((t-4.32)/.65)
 x=289+dx;y=482-lift
 d.arc((x-24,y-23,x+24,y+27),190,513,fill=rust,width=8)
 d.line((x+3,y+21,x+3,y+55),fill=rust,width=8)
 d.line([(x+3,y+55),(x-140,y+133),(x+142,y+133),(x+3,y+55)],fill=rust,width=8,joint='curve')
 if 1.1<t<2.82:
  x0=430
  d.line((x0,422,x0,476),fill=rust,width=3)
  for z,s in [(422,1),(476,-1)]:
   d.line((x0-8,z+9*s,x0,z,x0+8,z+9*s),fill=rust,width=3)
  d.text((425,441),'LIFT ROOM',font=font('Inter_700Bold',15),fill=rust,anchor='rt')
 if 3.25<t<5.4:
  d.line((361,681,438,681),fill=sage,width=4);d.line((424,669,438,681,424,693),fill=sage,width=4)
 txt(48,826,'Can the hook lift off the rail?',copy)
 txt(48,870,'Test with your tallest hanger first.',copy)
 d.line((48,933,528,933),fill=ink,width=2);txt(48,956,'CLOSET FIT CHECK',sub)
 return a
cmd=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','576x1024','-r','24','-i','-','-an','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','closet-clearance.mp4']
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
 for i in range(144):p.stdin.write(frame(i/24).tobytes())
 p.stdin.close()
 if p.wait():raise SystemExit('ffmpeg failed')
frame(1.45).resize((345,613)).save('proof.png')
