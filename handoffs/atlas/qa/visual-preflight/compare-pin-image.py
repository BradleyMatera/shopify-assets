#!/usr/bin/env python3
"""Strict visual tripwire for two local image files: expected master and served Pin.
Never approves a release automatically. Pillow is the only dependency."""
import argparse, json, math, sys, warnings
from pathlib import Path
from PIL import Image, ImageChops, ImageOps, ImageStat, UnidentifiedImageError
MAX_BYTES = 20_000_000
MAX_PIXELS = 25_000_000
Image.MAX_IMAGE_PIXELS = MAX_PIXELS
warnings.simplefilter("error", Image.DecompressionBombWarning)

def read(path):
    p = Path(path)
    if not p.is_file() or p.stat().st_size > MAX_BYTES:
        raise ValueError("image is missing or too large")
    with Image.open(p) as im:
        im = ImageOps.exif_transpose(im)
        if im.width * im.height > MAX_PIXELS:
            raise ValueError("image has too many pixels")
        if getattr(im, "n_frames", 1) != 1:
            raise ValueError("animated assets need frame-by-frame playback checks")
        canvas = Image.new("RGBA", im.size, "white")
        canvas.alpha_composite(im.convert("RGBA"))
        return canvas.convert("RGB")

def quant(a,b):
    aa=a.resize((128,160),Image.Resampling.LANCZOS)
    bb=b.resize((128,160),Image.Resampling.LANCZOS)
    diff=ImageChops.difference(aa,bb)
    global_rms=math.sqrt(sum(x*x for x in ImageStat.Stat(diff).rms)/3)/255
    tiled=[]
    for y in range(0,160,20):
        for x in range(0,128,16):
            curr=diff.crop((x,y,x+16,y+20))
            tiled.append(math.sqrt(sum(x*x for x in ImageStat.Stat(curr).rms)/3)/255)
    return global_rms,max(tiled)

def verify(expected,served):
    a,b=read(expected),read(served)
    ratio_gap=abs(math.log((a.width/a.height)/(b.width/b.height)))
    rms,worst=quant(a,b)
    flags=[]
    if ratio_gap>.025: flags.append("aspect_ratio_changed")
    if rms>.065: flags.append("global_pixels_differ")
    if worst>.22: flags.append("local_pixels_differ")
    return {"result":"mismatch_or_crop" if flags else "compare_visually_before_approval",
            "flags":flags,"expected_size":a.size,"served_size":b.size,
            "normalized_rms":round(rms,4),"worst_tile_rms":round(worst,4)}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("expected");p.add_argument("served");a=p.parse_args()
    try:
        r=verify(a.expected,a.served)
    except (OSError,ValueError,UnidentifiedImageError,Image.DecompressionBombWarning,Image.DecompressionBombError) as e:
        print(json.dumps({"result":"verify_manually","error":str(e)}));sys.exit(2)
    print(json.dumps(r))
    sys.exit(1 if r["flags"] else 0)
