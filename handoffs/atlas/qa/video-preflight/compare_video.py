#!/usr/bin/env python3
"""Offline side-by-side checks; a matching result is not approval or proof of publication."""
import argparse, hashlib, io, json, math, shutil, subprocess
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageStat

def call(*args):
    return subprocess.check_output(args, stderr=subprocess.PIPE, timeout=60)
def inspect(path):
    obj=json.loads(call('ffprobe','-v','error','-show_streams','-show_format','-of','json','-i',str(path)))
    v=next((s for s in obj.get('streams',[]) if s.get('codec_type')=='video'),None)
    if not v or int(v.get('disposition',{}).get('attached_pic',0)):
        raise ValueError('No usable moving video stream')
    duration=float(v.get('duration') or obj['format']['duration'])
    if not math.isfinite(duration) or duration<0.8: raise ValueError('Video is too short or duration unknown')
    h=hashlib.sha256()
    with path.open('rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return dict(seconds=round(duration,4),width=v['width'],height=v['height'],sha256=h.hexdigest(),
                audio=any(s.get('codec_type')=='audio' for s in obj['streams']))
def shot(path,s):
    scale='scale=216:288:force_original_aspect_ratio=decrease,pad=216:288:(ow-iw)/2:(oh-ih)/2'
    return Image.open(io.BytesIO(call('ffmpeg','-v','error','-ss',f'{s:.4f}','-i',str(path),
                           '-frames:v','1','-vf',scale,'-threads','1','-f','image2pipe','-c:v','png','pipe:1'))).convert('RGB')
def distance(a,b):
    return sum(ImageStat.Stat(ImageChops.difference(a,b)).mean)/3
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('master',type=Path);p.add_argument('observed',type=Path)
    p.add_argument('--sheet',required=True,type=Path)
    p.add_argument('--stage',choices=['platform-preview','public-asset','offline-test'],required=True)
    args=p.parse_args()
    if not all(shutil.which(x) for x in ('ffmpeg','ffprobe')):p.error('ffmpeg and ffprobe are required')
    if any(not x.is_file() for x in (args.master,args.observed)):p.error('Inputs must be existing local files')
    if args.sheet.suffix.lower()!='.png':p.error('--sheet must end .png')
    if args.sheet.resolve() in {args.master.resolve(),args.observed.resolve()}:p.error('Sheet must not match an input')
    try:
        a,b=(inspect(z.resolve()) for z in (args.master,args.observed))
        flags=[]
        if abs(a['seconds']-b['seconds'])>max(.18,.02*a['seconds']):flags.append('duration-difference')
        if abs(a['width']/a['height']-b['width']/b['height'])>.03:flags.append('aspect-ratio-difference')
        if a['audio']!=b['audio']:flags.append('audio-stream-presence-difference')
        sheet=Image.new('RGB',(216*5,2*315+31),'#faf2e8');d=ImageDraw.Draw(sheet)
        d.text((8,9),'MASTER (top) / OBSERVED (bottom) | '+args.stage+' | visual and audio review required',fill='black')
        delta=[]
        for i,frac in enumerate((.06,.24,.46,.69,.92)):
            x,y=[shot(path.resolve(),meta['seconds']*frac) for path,meta in [(args.master,a),(args.observed,b)]]
            delta.append(round(distance(x,y),2));sheet.paste(x,(216*i,31));sheet.paste(y,(216*i,346))
            d.text((216*i+8,326),f'{frac:.0%} of timeline',fill='black')
            d.text((216*i+8,641),f'mean pixel difference {delta[-1]:.2f}',fill='black')
        if max(delta)>22 or sum(delta)/len(delta)>11:flags.append('frame-content-difference')
        sheet.save(args.sheet)
        print(json.dumps(dict(stage=args.stage,master=a,observed=b,frame_differences=delta,flags=flags,
                              status='MISMATCH_REVIEW' if flags else 'VISUAL_AND_AUDIO_REVIEW_REQUIRED'),indent=2))
        return 2 if flags else 0
    except (ValueError,KeyError,StopIteration,subprocess.SubprocessError,OSError) as e:
        print(json.dumps(dict(status='INCOMPLETE_REVIEW',reason=type(e).__name__)))
        return 3
if __name__=='__main__': raise SystemExit(main())
