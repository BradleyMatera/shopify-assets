"""One continuous illustrated bath mat placement and door swing."""
import numpy as np, wave, subprocess, math
from PIL import Image,ImageDraw,ImageFont
W,H,F=720,1280,24
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def s(t,a,b):
 q=min(1,max(0,(t-a)/(b-a)));return q*q*(3-2*q)
iv='#dbf0ef'; mild='#b3cccd'; aqua='#6cddc9'; rust='#ffb773'
def tx(d,y,v,n=31,col=iv,b=False,x=360):d.text((x,y),v,anchor='mt',font=f(n,b),fill=col)
def frame(t):
 im=Image.new('RGB',(W,H),'#13252c');d=ImageDraw.Draw(im)
 tx(d,130,'BATHROOM FIT CHECK',23,aqua,True)
 tx(d,185,'Mark the mat first',53,iv,True)
 tx(d,261,'21 × 35.5 in footprint',31,mild)
 # Scale: 10px/in along both axes; abstract room geometry, not a construction diagram.
 board=(63,319,656,922);d.rounded_rectangle(board,18,fill='#1a343e',outline='#5b8189',width=2)
 for y in range(347,920,40):d.line((66,y,652,y),fill='#22444f',width=1)
 for x in range(85,650,40):d.line((x,323,x,920),fill='#22444f',width=1)
 hx,hy,r=105,868,270
 d.line((67,868,105,868),fill=iv,width=5)
 d.line((375,868,653,868),fill=iv,width=5)
 d.line((105,868,105,592),fill='#3b636a',width=3)
 d.arc((hx-r,hy-r,hx+r,hy+r),270,359,fill=rust,width=5)
 a=s(t,1.6,4.2)
 angle=-1.57*a if t<5.0 else -1.57*(1-s(t,5.0,6.1)) if t<6.1 else -1.57*s(t,7.45,9.6)
 progress=s(t,5.9,7.4)
 x=round(185+46*progress);y=round(608-204*progress)
 d.rectangle((x,y,x+355,y+210),fill='#2d5360')
 for dx in range(x+7,x+352,22):
  for dy in range(y+8,y+209,20):d.ellipse((dx,dy,dx+2,dy+2),fill='#6b8c91')
 d.rectangle((x,y,x+355,y+210),outline=aqua,width=7)
 d.text((x+177,y+105),'TAPED FOOTPRINT',anchor='mm',font=f(21,True),fill=iv)
 # Repaint the sweep over the tape, showing the shared area.
 d.arc((hx-r,hy-r,hx+r,hy+r),270,359,fill=rust,width=4)
 dx,dy=hx+round(r*math.cos(angle)),hy+round(r*math.sin(angle))
 d.line((hx,hy,dx,dy),fill=iv,width=9)
 d.ellipse((hx-7,hy-7,hx+7,hy+7),fill=aqua)
 label=('Tape the size on the floor.' if t<1.6 else 'Open the door all the way.' if t<4.35 else 'The sweep crosses the tape.' if t<5.9 else 'Try a different spot.' if t<8.5 else 'Measure under the door, too.')
 tx(d,965,label,36,iv,True)
 tx(d,1034,'The tape shows the path, not the gap.',24,rust)
 tx(d,1110,'ILLUSTRATED EXAMPLE  /  NOT TO ROOM SCALE',17,mild,True)
 return im
def soundtrack():
 N=44100;t=np.arange(11*N)/N;out=np.zeros(len(t));rg=np.random.default_rng(65)
 for start,hz in [(0.18,220),(1.55,261.6),(4.2,174.6),(6.03,220),(7.45,293.7),(9.6,329.6)]:
  dt=t-start;m=(dt>=0)&(dt<.6);u=dt[m];out[m]+=.12*(1-np.exp(-u*110))*np.exp(-u*10)*(np.sin(2*np.pi*hz*u)+.18*np.sin(2*np.pi*hz*2*u))
 dt=t-5.92;m=(dt>=0)&(dt<1.4);u=dt[m]
 out[m]+=.14*np.sin(np.pi*u/1.4)**2*np.convolve(rg.normal(size=len(u)),np.ones(21)/21,mode='same')
 with wave.open('foley.wav','wb') as a:a.setparams((1,2,N,0,'NONE','not compressed'));a.writeframes((out*32767).astype('<i2').tobytes())
if __name__=='__main__':
 soundtrack()
 p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size','720x1280','-r','24','-i','-','-i','foley.wav','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-movflags','faststart','Door_Sweep_YT-062.mp4'],stdin=subprocess.PIPE)
 for i in range(264):p.stdin.write(frame(i/F).tobytes())
 p.stdin.close();assert p.wait()==0
 for sec in (1,4.7,7,9.7):frame(sec).resize((360,640)).save(f'proof-{sec}.png')
