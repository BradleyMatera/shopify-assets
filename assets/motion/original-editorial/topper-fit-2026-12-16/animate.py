from PIL import Image, ImageDraw, ImageFont
import math, random, subprocess
W,H,FPS,N=720,1280,24,180
D='/usr/share/fonts/truetype/dejavu/'
S='/usr/share/fonts/truetype/artifacts/playfair-display/PlayfairDisplay_400Regular_Italic.ttf'
BG='#f5eee5'; INK='#29253b'; TEAL='#285b58'; AM='#a9442d'
fonts={}
def ft(n,p):
 if (n,p) not in fonts:fonts[n,p]=ImageFont.truetype(p,n)
 return fonts[n,p]
def ease(v):
 v=max(0,min(1,v))
 return v*v*(3-2*v)
def frame(i):
 t=i/FPS;im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 def tx(x,y,s,n,c=INK,p=D+'DejaVuSans.ttf'):
  d.text((x,y),s,font=ft(n,p),fill=c,anchor='lt')
 def poly(a,c):d.polygon(a,fill=c)
 d.line((52,113,667,113),fill='#baa99e',width=2)
 tx(52,66,'MATERA DIGITAL BOUTIQUE',20,TEAL,D+'DejaVuSansMono.ttf')
 tx(566,66,'FIT NOTE',20,TEAL,D+'DejaVuSansMono.ttf')
 tx(52,154,'The topper',72,INK,S)
 tx(52,238,'counts, too.',72,INK,S)
 tx(56,345,'A fitted-sheet depth check',26,TEAL)
 # Graphic: isometric mattress on a shallow base, not an actual product.
 d.ellipse((77,790,647,854),fill='#e5d9ce')
 poly([(100,738),(463,738),(604,669),(604,713),(463,784),(100,784)],'#555167')
 poly([(100,728),(463,728),(604,659),(604,678),(463,749),(100,749)],'#737085')
 # mattress at fixed vertical thickness
 poly([(103,630),(464,630),(598,561),(598,662),(464,732),(103,732)],'#9cbab1')
 poly([(464,630),(598,561),(598,662),(464,732)],'#749a91')
 poly([(103,630),(464,630),(598,561),(238,561)],'#d5e5df')
 d.line((103,645,463,645,597,575),fill='#537a73',width=2)
 d.line((103,723,463,723,598,652),fill='#6f988f',width=2)
 for x in range(135,456,38):
  d.arc((x,663,x+29,711),180,340,fill='#789f94',width=2)
 tx(141,674,'MATTRESS',22,'#244448',D+'DejaVuSans-Bold.ttf')
 # separate pillow-top layer slides down and settles into position.
 e=ease((t-1.08)/1.5)
 shift=round((1-e)*108)
 if t>=0.85:
  y=603-shift
  poly([(103,y),(463,y),(598,y-69),(598,y-42),(463,y+27),(103,y+27)],'#e1ad92')
  poly([(463,y),(598,y-69),(598,y-42),(463,y+27)],'#c68871')
  poly([(103,y),(463,y),(598,y-69),(238,y-69)],'#f9dac4')
  for j in (0,1,2,3,4,5):
   x=233+j*42
   d.line((x,y-3,x+120,y-64),fill='#e7c0ab',width=1)
  tx(139,y+4,'TOPPER',14,'#5e342c',D+'DejaVuSans-Bold.ttf')
 # tape grows beside the near mattress face. Measures the full stack, not the bed frame.
 if t>2.55:
  m=ease((t-2.55)/1.18)
  ytop=603;ybot=732;x=633
  d.line((477,ytop,x-4,ytop),fill=AM,width=2)
  d.line((477,ybot,x-4,ybot),fill=AM,width=2)
  y=round(ytop+(ybot-ytop)*m)
  d.line((x,ytop,x,y),fill=AM,width=5)
  poly([(x,ytop),(x-9,ytop+14),(x+9,ytop+14)],AM)
  if m>.96:
   poly([(x,ybot),(x-9,ybot-14),(x+9,ybot-14)],AM)
   for f in range(ytop+22,ybot-13,16):d.line((x-10,f,x-2,f),fill=AM,width=2)
 # caption and motion progress, safe head/bottom margins
 d.line((56,909,664,909),fill='#baa99e',width=1)
 if t<2.57:
  tx(56,952,'Add the topper first.',37,TEAL,D+'DejaVuSans-Bold.ttf')
 elif t<5.22:
  tx(56,952,'Measure the full stack.',37,TEAL,D+'DejaVuSans-Bold.ttf')
  tx(56,1016,'Top of topper to bottom of mattress.',24,INK)
 else:
  tx(56,952,'Now check the pocket depth.',35,TEAL,D+'DejaVuSans-Bold.ttf')
  tx(56,1014,'Compare that number with the sheet’s',24,INK)
  tx(56,1049,'stated mattress-depth range.',24,INK)
 d.line((56,1132,664,1132),fill='#cdbfba',width=3)
 d.line((56,1132,56+int(608*i/(N-1)),1132),fill=TEAL,width=3)
 tx(57,1163,'ILLUSTRATION  /  NOT TO SCALE',19,TEAL,D+'DejaVuSansMono.ttf')
 return im
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart','topper-fit-note.mp4'],stdin=subprocess.PIPE)
for i in range(N):
 z=frame(i)
 if i in (29,96,149):z.resize((252,448),Image.Resampling.LANCZOS).save(f'proof-{i}.jpg',quality=94)
 p.stdin.write(z.tobytes())
p.stdin.close()
assert p.wait()==0
