from PIL import Image,ImageDraw,ImageFont
import math,subprocess
from pathlib import Path
W,H=720,900; fps=24; n=192; P=Path(__file__).resolve().parent
font='/usr/share/fonts/truetype/lato/Lato-{}.ttf'
title='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
brown='#d19455'; cream='#f9edd7'; ink='#102c27'; dull='#aab9a4'; orange='#ffad70'
F={}
def txt(d,s,x,y,sz=24,c=cream,style='Bold',anchor='la'):
 key=(sz,style)
 if key not in F:F[key]=ImageFont.truetype(title if style=='Serif' else font.format(style),sz)
 d.text((x,y),s,font=F[key],fill=c,anchor=anchor)
def bg():
 m=Image.new('RGB',(W,H),ink); d=ImageDraw.Draw(m)
 for k in range(18):d.rounded_rectangle((k*12,k*9,W-k*12-1,H-k*9-1),radius=72,outline=(16+k//2,44+k,39+k//2),width=1)
 return m
def rr(d,box,r,fill,outline=None,w=2): d.rounded_rectangle(tuple(round(x) for x in box),radius=r,fill=fill,outline=outline,width=w)
def towel(d,x,y,sc,col,glance,tilt):
 w=90*sc; h=106*sc; x+=tilt
 rr(d,(x-w/2,y-h/2+6,x+w/2,y+h/2+6),16,'#0d251f')
 rr(d,(x-w/2,y-h/2,x+w/2,y+h/2),14,col,'#ebc695',2)
 d.line((x-w*.32,y+h*.28,x+w*.32,y+h*.28),fill='#8c6c48',width=max(1,int(2*sc)))
 for ex in [-.13,.13]:
  r=6*sc; xx=x+ex*w+glance*2
  d.ellipse((xx-r,y-r,xx+r,y+r),fill=ink)
 d.arc((x-13*sc,y+7*sc,x+13*sc,y+25*sc),0,180,fill=ink,width=max(1,int(3*sc)))
def smooth(t):
 t=max(0,min(1,t))
 return t*t*(3-2*t)
dst=P/'clean-towel-draft.mp4'
ff=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','720x900','-framerate','24','-i','-','-an','-c:v','libx264','-preset','fast','-crf','23','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],stdin=subprocess.PIPE)
for f in range(n):
 t=f/fps; im=bg(); d=ImageDraw.Draw(im)
 txt(d,'MATERA DIGITAL BOUTIQUE',43,42,20,dull); d.line((43,84,677,84),fill='#56776a',width=1)
 txt(d,'KITCHEN RESET FILES',43,818,20,dull); txt(d,'01 / TOWEL ROTATION',677,818,19,dull,anchor='ra')
 rr(d,(43,315,677,771),26,'#1b3a31','#5a7a6d',2)
 if t<2.45:
  txt(d,'LIVE FROM THE LAUNDRY ROOM',43,110,19,orange)
  txt(d,'The clean towel',43,154,52,cream,'Serif')
  txt(d,'draft is open.',43,218,52,cream,'Serif')
  rr(d,(83,372,637,493),18,'#122e27')
  txt(d,'ON THE CLOCK',360,394,31,orange,anchor='ma')
  txt(d,'PICK 01',360,446,30,dull,anchor='ma')
  x=362+8*math.sin(t*7); y=665-113*smooth(t/.85)+4*math.sin(t*8)
  towel(d,x,y+73,1.58,'#c49763',1,0)
  txt(d,'A very serious kitchen event.',360,720,28,cream,anchor='ma')
 elif t<5.55:
  txt(d,'ROUND ONE',43,110,19,orange)
  txt(d,'Three jobs.',43,154,52,cream,'Serif')
  txt(d,'Separate picks.',43,218,52,cream,'Serif')
  for i,(x,job,col) in enumerate([(160,'DISHES','#dbc186'),(360,'HANDS','#ce9363'),(560,'COUNTERS','#b6bd85')]):
   tq=t-2.45-i*.45; g=smooth(tq/.58); y=707-182*g
   rr(d,(x-83,405,x+83,652),15,'#16352d','#789686',2)
   txt(d,job,x,611,22,cream,anchor='ma')
   if tq>0: towel(d,x,y,1.04,col,1,4*math.sin(tq*10)*max(0,1-tq))
  txt(d,'Give each towel one job.',360,711,28,cream,anchor='ma')
 else:
  txt(d,'THE TRADE DEADLINE',43,110,19,orange)
  txt(d,'First pick',43,154,52,cream,'Serif')
  txt(d,'goes to laundry.',43,218,52,cream,'Serif')
  dd=t-5.55; d.ellipse((200,620,520,671),fill='#122b25')
  rr(d,(195,480,525,638),28,'#638577','#b2c4a5',3)
  rr(d,(181,465,539,511),18,'#91a38c')
  for xx in (242,300,360,420,478): rr(d,(xx-11,531,xx+11,601),11,'#244e42')
  y=411-75*math.sin(math.pi*min(1,dd/.85))+107*smooth(dd/.90)
  if dd<.85:towel(d,117+242*smooth(dd/.84),y,.85,'#dbc186',1,0)
  if dd>.87:
   txt(d,'TRADE ACCEPTED',360,690,28,orange,anchor='ma')
   txt(d,'Save this for laundry day.',360,730,25,cream,anchor='ma')
 ff.stdin.write(im.tobytes())
 if f in (23,98,172):im.resize((240,300)).save(P/f'frame-{f}.jpg')
ff.stdin.close()
assert ff.wait()==0
