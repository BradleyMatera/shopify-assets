"""Tape Witness: 3-scene original cutout animation, 100% procedural assets and sound.
Run with Pillow, NumPy, and FFmpeg. Supports --stills for art/QA."""
import math, sys, wave, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
P=Path(__file__).resolve().parent
W,H,FPS=720,1280,24
D=10.5
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def font(n,mono=False):return ImageFont.truetype(R if mono else B,n)
f15,f20,f26,f34,f45,f62,f78=[font(n,n<30) for n in (15,20,26,34,45,62,78)]
cream='#fff3d5';gold='#ffcf61';aqua='#bde5da'; deep='#142024'; teal='#254c45'
def clamp(x):return max(0,min(1,x))
def smooth(x):
 x=clamp(x);return x*x*(3-2*x)
def ease(t,a,b):return smooth((t-a)/(b-a))
def text(d,xy,s,f,c=cream,anchor='mm',stroke=0):d.text(xy,s,font=f,fill=c,anchor=anchor,stroke_width=stroke,stroke_fill=deep)
def rr(d,box,r,c,edge=None,n=1):d.rounded_rectangle(box,r,fill=c,outline=edge,width=n)
Y,X=np.mgrid[0:H,0:W]
def bg(cx,cy,hue):
 rnd=np.random.default_rng(14)
 g=np.exp(-(((X-cx)/340)**2+((Y-cy)/500)**2))[:,:,None];noise=rnd.normal(0,.75,(H,W,1))
 return Image.fromarray(np.uint8(np.clip(np.array([10,20,24])+g*np.array(hue)+noise,0,255)))
BGS=[bg(335,540,[37,64,50]),bg(215,620,[49,70,50]),bg(460,590,[32,61,57])]
def floor(d,y,off):
 d.polygon([(0,y+90),(W,y-24),(W,H),(0,H)],fill='#20322f')
 for i in range(18):
  yy=y+i*26;d.line((0,yy+115,W,yy-30),fill='#2e4440',width=2)
 for i in range(11):d.line((i*108-180+off,y+80,i*179-940+off,H),fill='#2b413a',width=2)
def tape(d,cx,cy,s,t,look=1,mood=0):
 def box(a):return tuple(v*s+(cx if k%2==0 else cy) for k,v in enumerate(a))
 def line(pts,c,n):d.line([box(p) for p in pts],fill=c,width=max(1,int(n*s)),joint='curve')
 for j in (-1,1):
  v=math.sin(t*16+j)*8
  line([(j*43,41),(j*58,75+v),(j*67,82+v)],deep,9)
  d.ellipse(box((j*61-13,74+v,j*61+13,88+v)),fill=gold,outline=deep,width=3)
 line([(-52,3),(-82,19),(-90,-7+15*math.sin(t*9))],deep,9)
 line([(54,5),(76,23),(94,-12-12*mood)],deep,9)
 d.ellipse(box((85,-24-12*mood,103,-6-12*mood)),fill=gold,outline=deep,width=3)
 rr(d,box((-60,-62,68,59)),int(33*s),'#94743c',deep,max(2,int(4*s)))
 rr(d,box((-67,-67,60,53)),int(33*s),gold,deep,max(2,int(4*s)))
 rr(d,box((-58,-54,42,-37)),int(9*s),'#ffe29c')
 rr(d,box((-53,-33,49,29)),int(20*s),'#293839')
 blink=0.16 if (t%2.35>.0 and t%2.35<.085) else 1
 for dx in (-26,17):
  d.ellipse(box((dx-11,-17*blink,dx+10,12*blink)),fill=cream)
  if blink>.5:d.ellipse(box((dx-3+look*3,-9,dx+5+look*3,5)),fill=deep)
  line([(dx-9,-24+3*mood),(dx+7,-27-2*mood)],gold,3)
 if mood:d.ellipse(box((-9,13,8,25)),fill='#ed8f63')
 else:line([(-8,17),(-2,21),(6,19)],gold,2)
def mark(d,x,y,x2,y2,q):
 z=x+(x2-x)*q;w=y+(y2-y)*q
 d.line((x,y,z,w),fill=deep,width=38)
 d.line((x,y,z,w),fill=gold,width=28)
 total=math.hypot(x2-x,y2-y);vx=(x2-x)/total;vy=(y2-y)/total
 for i in range(1,int(total*q/13)):
  h=8 if i%5==0 else 4
  xx=x+vx*i*13;yy=y+vy*i*13
  d.line((xx+vy*10,yy-vx*10,xx+vy*(10-h),yy-vx*(10-h)),fill='#584521',width=2)
 d.line((z-vy*18,w+vx*18,z+vy*18,w-vx*18),fill='#e5efea',width=6)
def pad(d,x,y,w,h):
 d.polygon([(x-5,y+10),(x+w+13,y-20),(x+w+37,y+h),(x+8,y+h+25)],fill='#102425')
 d.polygon([(x,y),(x+w,y-30),(x+w+25,y+h-6),(x+15,y+h+17)],fill='#45716c',outline='#8bb9aa',width=4)
 for i in range(0,max(1,w-20),16):
  j=(i/w);a=x+12+i;b=y+13-30*j
  d.line((a,b,a+3,b+6),fill='#69958a',width=2)
def frame(t):
 sc=0 if t<2.52 else 1 if t<6.83 else 2
 im=BGS[sc].copy();d=ImageDraw.Draw(im)
 f=128;d.line((66,f,653,f),fill='#4f7768',width=2)
 text(d,(66,f-28),'MATERA FIELD NOTES',f20,aqua,'lm')
 text(d,(651,f-28),f'0{sc+1} / 03',f20,aqua,'rm')
 if sc==0:
  floor(d,651,0);pad(d,440,575,252,167)
  x=208+47*ease(t,.13,1.7);y=647-32*math.sin(math.pi*ease(t,.05,1.5))
  d.ellipse((x-92,723,x+95,749),fill='#132622')
  tape(d,x,y,1.46,t)
  for k in range(3):
   a=ease(t,.5,1.2);xx=359+14*k+14*a; yy=571-29*k
   d.line((xx,yy,xx+13,yy-7),fill=gold,width=4)
  text(d,(360,228),'WILL IT FIT?',f62)
  text(d,(360,1001),'“Looks wide enough.”',f34)
 elif sc==1:
  floor(d,710,-56);cx=145+8*math.sin(t*4); cy=659
  pad(d,187,683,484,149)
  quantity=ease(t,2.7,4.28)-.24*(ease(t,4.64,4.83)-ease(t,4.9,5.24))
  mark(d,cx+57,cy+19,608,625,quantity)
  xx=566+53*ease(t,3.93,4.35); yy=525+56*(ease(t,4.18,4.35)-ease(t,4.45,4.75))
  rr(d,(xx-32,yy-28,xx+24,yy+45),17,'#8cc2b4','#182f2b',4)
  d.line((xx-3,yy-21,xx-3,yy+2),fill=deep,width=4)
  tape(d,cx,cy,1.26,t,mood=t>4.31)
  if 4.18<t<4.57:
   for i in range(8):
    a=i*math.pi/4;v=ease(t,4.18,4.57)
    d.line((594+math.cos(a)*(18+36*v),627+math.sin(a)*(18+36*v),594+math.cos(a)*(35+36*v),627+math.sin(a)*(35+36*v)),fill=gold,width=3)
  text(d,(360,223),'CHECK THE DEPTH.',f45)
  text(d,(360,998),'Leave room for the mouse.',f34)
 else:
  floor(d,743,12);pad(d,121,603,460,176)
  h=ease(t,6.83,7.42);mark(d,192,633,569,610,.65+.31*h)
  tape(d,158+38*h,568-26*math.sin(h*math.pi),1.26,t,look=0)
  rr(d,(420,458,624,517),14,'#162c29','#568475',2)
  text(d,(522,487),'CLEARANCE',f20,aqua)
  d.line((431,554,445,567,468,537),fill=gold,width=9,joint='curve')
  text(d,(360,212),'MEASURE FIRST.',f62)
  text(d,(360,280),'WIDTH  •  DEPTH  •  CLEARANCE',f20,aqua)
  rr(d,(110,920,611,1010),15,'#182b2b','#538172',2)
  text(d,(360,965),'Desk setup field notes',f26,cream)
 text(d,(360,1081),'MATERA DIGITAL BOUTIQUE',f20,aqua)
 d.line((286,1110,434,1110),fill='#57786d',width=2)
 return im
def score():
 rate=48000
 mix=np.zeros(int(D*rate));rng=np.random.default_rng(437)
 def hit(at,dur,fn):
  n=int(dur*rate);tt=np.arange(n)/rate;i=int(at*rate)
  mix[i:i+n]+=fn(tt)[:len(mix[i:i+n])]
 for at in [.18,.67,1.22,2.49,2.67,2.92,3.16,3.45,3.68,3.98,4.21,4.48,5.17,6.8,7.12,7.44]:
  hit(at,.11,lambda t:(.16*rng.normal(0,1,len(t))+.23*np.sin(2*np.pi*t*(240-930*t)))*np.exp(-t*47))
 for at in np.arange(.38,9.6,.54):
  hit(float(at),.25,lambda t:.115*np.sin(2*np.pi*(110*t-39*t*t))*np.exp(-t*15))
 for at,f in [(1.87,294),(2.49,196),(4.38,156),(5.54,349),(7.12,392),(7.32,493),(7.57,587),(8.47,392),(8.71,523)]:
  hit(at,.43,lambda t,f=f:(.18*np.sin(2*np.pi*f*t)+.045*np.sin(4*np.pi*f*t))*np.exp(-t*10)*np.minimum(t/.012,1))
 mix*=np.minimum(np.arange(len(mix))/1200,1)*np.minimum(np.arange(len(mix))[::-1]/5000,1)
 with wave.open(str(P/'sound.wav'),'wb') as f:
  f.setparams((1,2,rate,0,'NONE','not compressed'));f.writeframes(np.int16(np.clip(mix,-.94,.94)*32767).tobytes())
if __name__=='__main__':
 for i,t in enumerate((1.4,4.4,8.6),1):frame(t).save(P/f'qa-{i}.png')
 if '--stills' not in sys.argv:
  score()
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(P/'sound.wav'),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','112k','-movflags','+faststart','-shortest',str(P/'tape-witness-vertical.mp4')],stdin=subprocess.PIPE)
  for i in range(round(D*FPS)):p.stdin.write(frame(i/FPS).tobytes())
  p.stdin.close();assert p.wait()==0
