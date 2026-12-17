from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,random,subprocess
P=Path(__file__).parent; W,H=576,1024; FPS=24; N=168
paper='#f1e8d3'; ink='#282c24'; olive='#4d5538'; red='#a2432d'; wood='#886249'
def f(n,serif=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVu'+('Serif-Bold' if serif else 'Sans')+'.ttf',n)
def e(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
def txt(d,xy,s,n,c=ink,sr=False,a=None):d.text(xy,s,fill=c,font=f(n,sr),anchor=a)
def point(d,x,y,dx,col):
 d.polygon([(x,y),(x+dx*10,y-5),(x+dx*10,y+5)],fill=col)
def measure(d,x1,x2,y,s,col):
 d.line((x1,y,x2,y),fill=col,width=2);point(d,x1,y,1,col);point(d,x2,y,-1,col)
 txt(d,((x1+x2)//2,y-10),s,19,col,a='ms')
rng=random.Random(991);bg=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(bg)
for _ in range(11000):d.point((rng.randrange(W),rng.randrange(H)),rng.choice(['#e9dec5','#f8efdc','#eee2ca']))
d.line((44,110,532,110),fill=olive,width=2)
txt(d,(44,124),'MATERA DIGITAL BOUTIQUE   /   TABLE NOTES',14,olive)
txt(d,(43,171),'Tablecloth',66,ink,True);txt(d,(44,251),'math.',66,red,True)
d.line((44,824,532,824),fill=olive,width=2)
txt(d,(44,845),'EXAMPLE   /   WIDTH ONLY',15,olive)
txt(d,(44,874),'Use the same math for length.',23,ink)
def render(i):
 t=i/FPS; im=bg.copy(); d=ImageDraw.Draw(im)
 txt(d,(44,337),'How much fabric hangs off each side?',24,ink)
 # Table elevation. The linen unfolds symmetrically to each edge, then drops.
 for x in (148,405):
  d.rounded_rectangle((x,529,x+23,695),radius=4,fill='#76543d')
 d.rounded_rectangle((120,506,456,543),radius=6,fill=wood)
 for j in range(3):d.line((128,515+j*7,448,515+j*7),fill='#a8815d')
 b=e((t-.3)/1.35); h=e((t-1.65)/.9)
 xl=round(288-170*b); xr=round(288+170*b)
 if h>0:
  yy=round(503+83*h)
  for x in (xl,xr):
   d.polygon([(x-9,493),(x+9,493),(x+7,yy),(x-8,yy)],fill=red)
   for dx in (-4,2,5):d.line((x+dx,501,x+dx,yy-2),fill='#c4694d')
 d.rounded_rectangle((xl-9,487,xr+9,507),radius=4,fill=red)
 for q in range(xl,xr,10):d.line((q,488,q,505),fill='#b75b3e')
 if t>=1.4:measure(d,120,456,448,'36 in table',ink)
 if t>=2.65:
  for x,sign in [(118,-1),(458,1)]:
   px=x+28*sign
   d.line((px,506,px,585),fill=red,width=2)
   d.polygon([(px,506),(px-4,516),(px+4,516)],fill=red)
   d.polygon([(px,585),(px-4,575),(px+4,575)],fill=red)
   txt(d,(px,605),'8 in',19,red,a='mt')
  d.line((53,735,523,735),fill=olive,width=1)
  txt(d,(288,755),'36 + 8 + 8 = 52 in',34,ink,True,a='mt')
 if t<2.65:txt(d,(288,757),'Measure the tabletop first.',22,olive,a='mt')
 return im
def main():
 video=P/'tablecloth-drop.mp4'
 cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(video)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(N):p.stdin.write(render(i).tobytes())
 p.stdin.close();assert p.wait()==0
 render(120).save(P/'poster.jpg',quality=88)
if __name__=='__main__':main()
