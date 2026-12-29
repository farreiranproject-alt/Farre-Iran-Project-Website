"""Run locally after adding mehr.jpeg: python -m pip install Pillow; python prepare-brand.py"""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
p=Path(__file__).resolve().parent
paper='#f8f5ee'; green='#244b40'; gold='#a77a3e'
def font(size):
    for f in ('DejaVuSerif.ttf','Georgia.ttf','Times New Roman.ttf'):
        try:return ImageFont.truetype(f,size)
        except OSError:pass
    return ImageFont.load_default(size=size)
def logo(size):
    out=Image.new('RGB',(size,size),paper)
    if (p/'mehr.jpeg').exists():
        src=ImageOps.exif_transpose(Image.open(p/'mehr.jpeg')).convert('RGB')
        src.thumbnail((size,size),Image.Resampling.LANCZOS);out.paste(src,((size-src.width)//2,(size-src.height)//2))
    else:
        d=ImageDraw.Draw(out);pad=round(size*.1);d.ellipse((pad,pad,size-pad,size-pad),outline=gold,width=max(1,size//100));d.text((size//2,size//2),'FI',font=font(round(size*.26)),fill=green,anchor='mm')
    return out
for name,size in [('favicon.png',96),('apple-touch-icon.png',180),('social-profile.png',512)]:logo(size).save(p/name)
im=Image.new('RGB',(1200,630),paper);d=ImageDraw.Draw(im);d.rectangle((25,25,1174,604),outline=gold,width=2);d.rectangle((36,36,1163,593),outline='#d9d5c8',width=1);im.paste(logo(210),(495,76));d.text((600,350),'FARRE IRAN',font=font(68),fill=green,anchor='mm');d.text((600,430),'A free future, rooted in Iran.',font=font(34),fill=green,anchor='mm');d.line((475,489,725,489),fill=gold,width=2);d.text((600,540),'farreiran.org',font=font(24),fill=green,anchor='mm');im.save(p/'social-preview.png')
