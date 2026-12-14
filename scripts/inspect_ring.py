"""Deterministic inspection helper; not an automatic detector."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageEnhance, ImageFilter, ImageChops

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('image'); p.add_argument('output')
    p.add_argument('--mark',nargs=3,type=int,metavar=('X','Y','R'))
    a=p.parse_args(); out=Path(a.output); out.mkdir(parents=True,exist_ok=True)
    im=ImageOps.exif_transpose(Image.open(a.image)).convert('RGB'); w,h=im.size
    if a.mark:
        x,y,r=a.mark
        if not (0<=x<w and 0<=y<h and r>0): p.error('invalid coordinates/radius')
        marked=im.copy()
        ImageDraw.Draw(marked).ellipse((x-r,y-r,x+r,y+r),outline='#C832FF',width=max(3,min(12,w//180)))
        marked.save(out/'marked.png'); return
    gray=ImageOps.grayscale(im)
    views={'original':im,'gray':gray,'contrast':ImageOps.autocontrast(gray,cutoff=1),'bright':ImageEnhance.Brightness(im).enhance(1.35),'edges':gray.filter(ImageFilter.FIND_EDGES)}
    views.update(dict(zip(('red','green','blue'),im.split())))
    views.update(dict(zip(('hue','saturation','value'),im.convert('HSV').split())))
    for k in (3,7,15):
        views[f'bright_detail_{k}']=ImageOps.autocontrast(ImageChops.subtract(gray,gray.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))))
        views[f'dark_detail_{k}']=ImageOps.autocontrast(ImageChops.subtract(gray.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k)),gray))
    for name,v in views.items(): v.save(out/f'{name}.png')
    for i in range(4):
        for j in range(4):
            x0=max(0,int((j-.1)*w/4)); x1=min(w,int((j+1.1)*w/4))
            y0=max(0,int((i-.1)*h/4)); y1=min(h,int((i+1.1)*h/4))
            c=im.crop((x0,y0,x1,y1))
            for scale in (1,2,4):
                c.resize((c.width*scale,c.height*scale),Image.Resampling.BICUBIC).save(out/f'tile_{i}_{j}_x{x0}_y{y0}_{scale}x.png')
    print(f'{w}x{h}: 16 overlapping tiles; coordinates in filenames. Zoom is interpolation.')
if __name__=='__main__': main()
