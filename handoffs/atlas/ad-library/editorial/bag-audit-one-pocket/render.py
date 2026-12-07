from PIL import Image, ImageDraw, ImageFont
import math, subprocess, struct, wave, random, functools
from pathlib import Path
P=Path(__file__).parent; W,H=720,1280; FPS=24; T=11
ink='#172d26'; cream='#fff2d7'; moss='#497362'; peach='#e19165'
@functools.lru_cache(None)
def font(size,bold=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
def words(d,xy,t,size,c,b=False,anchor='mm'):
    d.text(xy,t,font=font(size,b),fill=c,anchor=anchor)
def item(d,kind,x,y,s):
    def B(a,b,c,e):return (x+a*s,y+b*s,x+c*s,y+e*s)
    if kind==0:
        d.ellipse(B(-35,-25,15,25),fill='#ebb862',outline=ink,width=max(1,round(5*s)))
        d.ellipse(B(-23,-13,3,13),fill=cream)
        d.rounded_rectangle(B(12,-7,45,7),radius=3,fill='#ebb862')
        d.rectangle(B(32,0,40,16),fill='#ebb862')
    elif kind==1:
        d.rounded_rectangle(B(-31,-29,31,29),radius=12,fill='#b5b0dc',outline=ink,width=max(1,round(5*s)))
        d.line([(x-27*s,y-7*s),(x+27*s,y-7*s)],fill=ink,width=max(1,round(4*s)))
        d.ellipse(B(-5,5,5,15),fill=ink)
    else:
        d.line([(x-25*s,y-17*s),(x-25*s,y+16*s),(x+16*s,y+16*s),(x+19*s,y-12*s)],fill='#b85c4a',width=max(1,round(9*s)),joint='curve')
        d.rounded_rectangle(B(8,-29,32,-7),radius=4,fill='#e19165',outline=ink,width=max(1,round(4*s)))
        d.line([(x+14*s,y-29*s),(x+14*s,y-38*s),(x+24*s,y-38*s),(x+24*s,y-29*s)],fill=ink,width=max(1,round(4*s)))
def frame(t):
    end=t>=9.7
    pic=Image.new('RGB',(W,H),ink if end else '#f0dcb6')
    d=ImageDraw.Draw(pic)
    if end:
        d.rounded_rectangle((55,260,665,930),radius=72,fill='#244438',outline='#81a087',width=2)
        words(d,(360,416),'BAG AUDIT',61,cream,True)
        words(d,(360,513),'CASE CLOSED',31,'#e8a671',True)
        words(d,(360,698),'Check the little pocket.',34,cream)
        words(d,(360,850),'MATERA DIGITAL BOUTIQUE',24,'#b2c5aa',True)
        return pic
    d.rectangle((0,0,720,235),fill=ink)
    words(d,(360,91),'BAG AUDIT / 01',33,'#e4b07c',True)
    words(d,(360,162),'The One-Pocket Rule',44,cream,True)
    for y in range(290,967,82):
        for x in range(54,668,68):
            d.ellipse((x,y,x+4,y+4),fill='#c9b48e')
    d.ellipse((104,821,616,911),fill='#ceb797')
    floor=813
    z=6*math.sin(2*math.pi*t*.85)
    bounce=0
    for k in (2.65,4.25,5.85):
        dt=t-k
        if 0<dt<.46:bounce+=26*math.sin(math.pi*dt/.46)**2
    x=360+int(8*math.sin(t*1.1)); y=610+z-bounce; squeeze=20 if 6.9<t<7.35 else 0
    # articulated limbs and handle trail the body.
    swing=math.sin(3*t)*19
    d.line((x-85,y+112,x-113,floor+7),fill=ink,width=18)
    d.line((x+88,y+113,x+110,floor+6),fill=ink,width=18)
    d.ellipse((x-133,floor-6,x-86,floor+15),fill=ink)
    d.ellipse((x+92,floor-6,x+142,floor+15),fill=ink)
    d.arc((x-68,y-222,x+68,y-84),180,360,fill=ink,width=18)
    d.line((x-160,y+21,x-216,y+47+swing,x-236,y-6+swing),fill=ink,width=16,joint='curve')
    d.line((x+160,y+21,x+211,y+37-swing,x+226,y-13-swing),fill=ink,width=16,joint='curve')
    d.ellipse((x-253,y-26+swing,x-219,y+9+swing),fill=peach,outline=ink,width=5)
    d.ellipse((x+211,y-31-swing,x+246,y+3-swing),fill=peach,outline=ink,width=5)
    d.rounded_rectangle((x-179-squeeze,y-167,x+179+squeeze,y+156),radius=61,fill=moss,outline=ink,width=11)
    d.rounded_rectangle((x-148,y-135,x+147,y+127),radius=45,outline='#82a68b',width=4)
    blink=abs(t-1.67)<.08 or abs(t-7.12)<.13
    for h in (-53,53):
        if blink:d.line((x+h-25,y-63,x+h+25,y-63),fill=ink,width=8)
        else:
            d.ellipse((x+h-25,y-92,x+h+25,y-42),fill=cream)
            gaze=int(8*math.sin(t*2)); d.ellipse((x+h+gaze-10,y-78,x+h+gaze+10,y-54),fill=ink)
    shape=10+min(30,round(bounce))
    d.ellipse((x-30,y-21,x+30,y-21+shape),fill='#1a3029')
    d.rounded_rectangle((x-116,y+54,x+116,y+111),radius=18,fill='#284b3f',outline='#648a71',width=4)
    for i in range(-88,90,14):
        d.line((x+i,y+79,x+i+5,y+88),fill='#ecd4a3',width=3)
    zipx=x+int(73-145*min(1,max(0,(t-7.1)/.40)))
    d.rounded_rectangle((zipx-8,y+78,zipx+8,y+109),radius=6,fill=peach)
    for i,k in enumerate((2.65,4.25,5.85)):
        dt=t-k
        if -.45<dt<.64:
            u=(dt+.45)/1.09; xx=115+i*243+(360-(115+i*243))*u; yy=352-117*math.sin(math.pi*u)+303*u
            item(d,i,xx,yy,.92-.22*u)
        if dt>=.64:
            d.rounded_rectangle((191+i*116,900,297+i*116,978),radius=18,fill=cream,outline='#b8aa8b',width=2)
            item(d,i,244+i*116,939,.58)
    d.rounded_rectangle((47,997,673,1093),radius=21,fill=ink)
    cap=('‘I only used ONE pocket.’' if t<2.6 else 'Keys.' if t<4.2 else 'Earbuds.' if t<5.8 else 'The backup cable.' if t<7.1 else 'The pocket requests counsel.')
    words(d,(360,1045),cap,34,cream,True)
    return pic
out=P/'bag-audit-video.mp4'
p=subprocess.Popen(['ffmpeg','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-y',str(out)],stdin=subprocess.PIPE)
for n in range(FPS*T): p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close()
if p.wait():raise RuntimeError('encode failed')
R=48000;rng=random.Random(871);sound=[]
for j in range(R*T):
    t=j/R; a=0.
    for due,f,g in [(2.65,530,.21),(4.25,640,.22),(5.85,745,.23),(7.12,131,.17),(9.70,392,.21),(9.83,523,.17)]:
        xx=t-due
        if 0<=xx<.36:a+=g*min(1,xx*430)*math.exp(-xx*24)*(math.sin(2*math.pi*f*xx)+.20*math.sin(2*math.pi*f*2.25*xx))
    if 7.09<t<7.53:
        q=(t-7.09)/.44; a+=.13*math.sin(math.pi*q)*(rng.random()-.5)*(math.sin(q*90)**2)
    sound.append(round(32767*max(-.8,min(.8,a))))
with wave.open(str(P/'foley.wav'),'wb') as w:
    w.setparams((1,2,R,0,'NONE','not compressed')); w.writeframes(struct.pack('<%dh'%len(sound),*sound))
subprocess.run(['ffmpeg','-loglevel','error','-i',str(out),'-i',str(P/'foley.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','96k','-movflags','+faststart','-shortest','-y',str(P/'bag-audit-one-pocket.mp4')],check=True)
