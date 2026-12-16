from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math, subprocess, wave, array, random
P=Path(__file__).parent
W,H=432,768
frames=sorted((P/'frames').glob('still-*.png'))
assert len(frames)==144,len(frames)
output=P/'composite';output.mkdir(exist_ok=True)
base=Path('/usr/share/fonts/truetype/artifacts')
font=ImageFont.truetype(str(base/'barlow-condensed/BarlowCondensed_700Bold.ttf'),43)
cap=ImageFont.truetype(str(base/'inter/Inter_700Bold.ttf'),12)
sub=ImageFont.truetype(str(base/'inter/Inter_400Regular.ttf'),18)
def sc(s,w):return max(0,min(1,s/w))
for n,p in enumerate(frames,1):
    fr=Image.open(p).convert('RGBA')
    lay=Image.new('RGBA',(W,H));d=ImageDraw.Draw(lay)
    for y in range(180):
        d.line((0,y,W,y),fill=(22,24,24,round(150*(1-y/180)**1.3)))
    for y in range(620,H):
        d.line((0,y,W,y),fill=(22,27,28,round(153*((y-620)/(H-620))**1.0)))
    d.text((26,25),'STORAGE NOTES  /  MATERA DIGITAL BOUTIQUE',font=cap,fill=(252,241,218,255),anchor='lt')
    d.line((25,46,406,46),fill=(254,235,201,132),width=1)
    if n<52: headlines=['The basket fits.']; bottom=None
    elif n<83: headlines=['The handle doesn’t.']; bottom=None
    else: headlines=['Measure to the top','of the handle.']; bottom='Then check the shelf opening.'
    for i,line in enumerate(headlines):
        d.text((25,59+i*45),line,font=font,fill=(255,244,222,255),stroke_width=1,stroke_fill=(40,34,27,160),anchor='lt')
    if bottom:
        d.text((27,705),bottom,font=sub,fill=(255,243,221,255),anchor='lt')
        d.line((26,739,99,739),fill=(240,139,86,255),width=3)
    Image.alpha_composite(fr,lay).convert('RGB').save(output/f'{n:04d}.jpg',quality=95,subsampling=0)
# Short original tactile cues only; no samples, music, voices, or ambient rights.
rate=48000
rng=random.Random(728)
notes=[(2.20,.14,.22,114),(2.285,.09,.09,167),(3.60,.10,.08,1080),(3.72,.10,.06,1320)]
pcm=array.array('h', [0])*(rate*6)
for start,dur,amp,freq in notes:
    for i in range(int(dur*rate)):
        t=i/rate
        sample=amp*(1-math.exp(-t*680))*math.exp(-t*45)*(.61*math.sin(freq*math.tau*t)+.23*math.sin(freq*2.14*math.tau*t)+.16*(rng.random()*2-1))
        k=int(start*rate)+i;pcm[k]+=round(sample*32767)
with wave.open(str(P/'foley.wav'),'wb') as q:
    q.setnchannels(1);q.setsampwidth(2);q.setframerate(rate);q.writeframes(pcm.tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',str(output/'%04d.jpg'),'-i',str(P/'foley.wav'),'-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart','-shortest',str(P/'handle-clearance-3d.mp4')],check=True)
