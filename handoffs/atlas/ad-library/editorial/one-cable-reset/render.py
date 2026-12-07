from PIL import Image, ImageDraw, ImageFont
import math, subprocess
W,H,F=540,960,24
PALE='#eee5cb'
INK='#111e25'
CORAL='#ff896a'
TEAL='#84e0ce'
def font(n,b=True): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
fonts={n:font(n) for n in (18,20,22,25,32,51,63)}
def label(d,p,s,n=22,fill=PALE): d.text(p,s,font=fonts[n],fill=fill)
def center(d,y,s,n=22,fill=PALE): d.text((270,y),s,font=fonts[n],fill=fill,anchor='mt')
def lerp(a,b,u):return a+(b-a)*u
def ease(a): return (1-math.cos(math.pi*max(0,min(1,a))))/2
def spline(a,b,c,e):return [tuple(round((1-u)**3*a[k]+3*(1-u)**2*u*b[k]+3*(1-u)*u*u*c[k]+u**3*e[k]) for k in (0,1)) for u in (i/72 for i in range(73))]
base=Image.new('RGB',(W,H),'#111e25'); g=ImageDraw.Draw(base)
for y in range(H):
    v=y/H; g.line((0,y,W,y),fill=(int(17+7*v),int(30+6*v),int(37+14*v)))
for y in range(35,960,22):
    for x in range(25,540,22): g.point((x,y),fill='#3a4950')
def frame(t):
    im=base.copy();d=ImageDraw.Draw(im)
    d.rounded_rectangle((36,50,504,106),28,outline='#526165',width=1)
    d.ellipse((56,74,67,85),fill=CORAL);label(d,(79,67),'MATERA   /   DESK NOTES',20)
    label(d,(414,68),'NO. 01',18,TEAL)
    stage=0 if t<2.35 else 1 if t<6.85 else 2
    top=['Your cable','Leave a little','Keep the plug'][stage];bottom=['vanished. Again.','slack.','within reach.'][stage]
    center(d,148,top,51);center(d,211,bottom,51,CORAL if stage==0 else TEAL)
    d.rounded_rectangle((39,327,501,686),27,fill='#28444b',outline='#5b807e',width=2)
    for x in range(52,491,24):d.line((x,354,x,656),fill='#335258')
    for y in range(354,658,24):d.line((53,y,487,y),fill='#335258')
    d.rounded_rectangle((76,401,219,528),13,fill='#213339',outline='#759094',width=2)
    d.rounded_rectangle((89,415,206,503),7,fill='#43696e')
    d.line((106,475,138,452,167,467,187,449),fill=TEAL,width=3)
    d.rounded_rectangle((127,514,168,519),2,fill='#759094')
    d.line((58,614,478,614),fill='#abc4b5',width=3)
    label(d,(60,635),'DESK EDGE',18,'#a8babb')
    f=ease((t-.50)/1.25); back=ease((t-2.75)/2.8)
    ex=lerp(349,455,f);ey=lerp(536,678,f)
    ex=lerp(ex,352,back);ey=lerp(ey,551,back)
    if t>6.85: ey+=4*math.sin((t-6.85)*6)*max(0,1-(t-6.85))
    p=spline((214,497),(lerp(284,205,back),lerp(524,651,back)),(lerp(370,343,back),lerp(472,646,back)),(ex,ey))
    d.line([(x+1,y+4) for x,y in p],fill='#192d31',width=13)
    d.line(p,fill=CORAL,width=8)
    x,y=round(ex),round(ey);d.rounded_rectangle((x-8,y-20,x+10,y+8),4,fill=PALE);d.rounded_rectangle((x-5,y-29,x+7,y-18),2,fill='#a5b9a8')
    if t>4.65:
        a=ease((t-4.65)/.55); cx=round(lerp(410,345,a));cy=round(lerp(614,595,a))
        d.rounded_rectangle((cx-21,cy-8,cx+22,cy+9),7,fill='#22343a',outline=TEAL,width=2)
    if stage==2:
        d.ellipse((397,532,440,574),outline=TEAL,width=2)
        d.line((407,553,416,561,431,544),fill=TEAL,width=3)
    d.rounded_rectangle((39,733,501,838),16,fill='#22353e')
    step=['01    /    THE PROBLEM','02    /    GUIDE, DON’T PULL','03    /    THE REACH TEST'][stage]
    hint=['Unplug. Watch where it drops.','Leave room for the cable to move.','Can you grab it with one hand?'][stage]
    label(d,(59,748),step,18,TEAL);label(d,(59,788),hint,20)
    d.rounded_rectangle((40,872,500,878),3,fill='#435459')
    for j in range(3):
        if stage>=j:d.rounded_rectangle((40+156*j,872,182+156*j,878),3,fill=CORAL if j==stage else TEAL)
    center(d,903,'SMALL RESET  /  SAVE FOR LATER',18,'#a8babb')
    return im
if __name__=='__main__':
    proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-preset','slow','-crf','25','-pix_fmt','yuv420p','-movflags','faststart','one-cable-reset.mp4'],stdin=subprocess.PIPE)
    for i in range(252): proc.stdin.write(frame(i/F).tobytes())
    proc.stdin.close()
    assert proc.wait()==0
    frame(8.1).save('poster.jpg',quality=89)
