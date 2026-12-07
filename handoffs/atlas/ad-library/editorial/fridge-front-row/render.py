"""Original Matera 'Front Row' animation. Pillow draws 144 individual frames.
Run with Python 3, Pillow, NumPy, FFmpeg and DejaVu fonts."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, wave, math, subprocess
P=Path(__file__).resolve().parent
W,H,FPS,N=720,900,24,144
font=lambda n,m=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('Mono' if m else '-Bold')+'.ttf',n)
mono,sm,md,lg=font(19,True),font(23),font(30),font(55)
dark='#172f32'; cream='#fff3d7'; sep='#567f76'; yellow='#ffe48e'
def C(x):return min(1,max(0,x))
def E(t,a,b):
 z=C((t-a)/(b-a));return z*z*(3-2*z)
def text(d,x,y,s,f=sm,c=cream,anchor='mm'):d.text((x,y),s,font=f,fill=c,anchor=anchor)
def rr(d,b,r,c,o=None,w=1):d.rounded_rectangle(b,r,fill=c,outline=o,width=w)
Y,X=np.mgrid[0:H,0:W];rng=np.random.default_rng(11)
z=(np.exp(-(((X-365)/375)**2+((Y-407)/354)**2)))[:,:,None]
B=Image.fromarray(np.uint8(np.clip(np.array([19,45,47])+z*np.array([47,66,51])+rng.normal(0,0.75,(H,W,1)),0,255)))
def actor(d,x,y,color,color2,tag,t,s=1,express=False,raisehand=False):
 pts=lambda args:tuple(v*s+(x if i%2==0 else y) for i,v in enumerate(args))
 for i in [-1,1]:
  bob=math.sin(17*t+2*i)*4
  d.line([pts((i*24,38)),pts((i*32,63+bob)),pts((i*45,62+bob))],fill=dark,width=max(2,int(7*s)),joint='curve')
 d.line([pts((-41,4)),pts((-61,17)),pts((-70,4+math.sin(13*t)*9))],fill=dark,width=max(2,int(8*s)),joint='curve')
 d.line([pts((44,4)),pts((61,12 if not raisehand else -17)),pts((73,-5 if not raisehand else -32))],fill=dark,width=max(2,int(8*s)),joint='curve')
 rr(d,pts((-48,-49,49,49)),int(24*s),color,dark,4)
 rr(d,pts((-40,-24,41,30)),int(16*s),color2)
 rr(d,pts((-44,-64,43,-39)),int(7*s),'#a8b7a5',dark,4)
 for i in range(-32,33,12):d.line([pts((i,-59)),pts((i,-46))],fill='#607b73',width=3)
 blink=.15 if t%1.85>.03 and t%1.85<.13 else 1
 for dx in [-15,15]:
  d.ellipse(pts((dx-6,-13*blink,dx+7,6*blink)),fill=cream)
  if blink>.8:d.ellipse(pts((dx-1,-8,dx+4,3)),fill=dark)
 if express:d.ellipse(pts((-7,8,8,21)),fill=dark)
 else:d.arc(pts((-9,2,10,20)),10,164,fill=dark,width=3)
 text(d,x,y+101*s,tag,mono)
def frame(t):
 im=B.copy();d=ImageDraw.Draw(im)
 d.line((63,113,648,113),fill=sep,width=2)
 text(d,64,85,'MATERA FIELD NOTES',mono,'#c0dfd0','lm')
 text(d,647,85,'FRIDGE / 01',mono,'#c0dfd0','rm')
 text(d,36,177,'FRONT ROW.',lg,cream,'lm')
 text(d,37,229,'Everything has a seat.',sm,'#cae3d6','lm')
 rr(d,(62,285,660,634),35,'#113337','#80aaa1',5)
 rr(d,(87,305,633,590),28,'#658d84','#2f5757',5)
 d.polygon([(91,489),(632,489),(612,578),(111,578)],fill='#a8c3b7')
 for i in range(16):
  x=102+34*i;d.line((x,498,x-8,574),fill='#8aac9f',width=2)
 rr(d,(86,564,635,587),10,'#ded8b5','#41675d',3)
 # two jars give the small one a space after a mishap
 z=E(t,1.18,2.32)-E(t,5.66,5.99)
 front=E(t,2.36,3.67)-E(t,5.34,5.98)
 for x,y,s in [(320-98*z,463,.93),(462+73*z,459,.83),(398-40*front,402+94*front,.78)]:
  d.ellipse((x-54*s,y+62*s,x+55*s,y+77*s),fill='#517774')
 act=front>0.1
 if front<.18:actor(d,398-40*front,402+94*front,'#dfaa59','#ffe08c','',t+.31,.78,raisehand=True)
 actor(d,320-98*z,463-12*math.sin(z*math.pi),'#d68d67','#f5c49f','',t-.40,.93,express=1.1<t<2.42)
 actor(d,462+73*z,459-8*math.sin(z*math.pi),'#7694a9','#bdd2df','',t+.46,.83,express=1.1<t<2.42)
 if front>=.18:actor(d,398-40*front,402+94*front,'#dfaa59','#ffe08c','',t+.31,.78,raisehand=True)
 if 2.5<t<4.65:
  for i in range(3):
   ang=math.pi*(1.14+i*.20);q=8*math.sin(t*6+i)
   x=360+math.cos(ang)*(93+q); y=449+math.sin(ang)*(60+q)
   d.line((x,y,x+math.cos(ang)*13,y+math.sin(ang)*14),fill=yellow,width=5)
 rr(d,(86,682,634,760),20,'#192e30','#71998d',2)
 line='“Hi. I expire Tuesday.”' if 2.43<t<4.09 else 'Put the use-first jar up front.' if 4.09<=t<5.61 else '“Anyone seen the little jar?”'
 text(d,360,720,line,md)
 text(d,360,815,'MATERA DIGITAL BOUTIQUE',mono,'#bee0d5')
 return im
def mix():
 r=48000;v=np.zeros(r*6);rand=np.random.default_rng(98)
 for tm,h,lev,noise in [(.22,136,.19,.07),(.46,124,.17,.07),(1.18,173,.20,.08),(1.55,191,.19,.08),(1.92,205,.19,.07),(2.33,277,.25,.06),(2.67,380,.23,.045),(2.91,494,.21,.035),(3.37,589,.22,.035),(4.14,392,.21,.04),(4.34,492,.20,.035),(4.56,587,.17,.02),(5.59,210,.13,.04)]:
  tt=np.arange(13440)/r; i=int(r*tm);n=min(len(tt),len(v)-i);tt=tt[:n]
  v[i:i+n]+=(lev*np.sin(2*np.pi*(h*tt-40*tt*tt))+noise*rand.normal(0,1,n))*np.exp(-tt*20)*np.minimum(tt*100,1)
 with wave.open(str(P/'original-foley.wav'),'wb') as f:
  f.setparams((1,2,r,0,'NONE','not compressed'));f.writeframes(np.int16(np.clip(v,-.94,.94)*32767).tobytes())
if __name__=='__main__':
 mix()
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x900','-r','24','-i','-','-i',str(P/'original-foley.wav'),'-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-shortest','-movflags','+faststart',str(P/'front-row.mp4')]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(N):
  im=frame(i/FPS)
  if i in (5,78,108): im.save(P/f'qa-{i}.png')
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
