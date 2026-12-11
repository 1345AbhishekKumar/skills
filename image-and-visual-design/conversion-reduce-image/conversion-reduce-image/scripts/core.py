
# core.py - tight implementation for the skill's Step 3 Execute
# deps: Pillow, pillow-heif, cairosvg, pillow -> ImageCms
from PIL import Image, ImageCms
import io, os

# register HEIC once
try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except:
    pass

def load_image(path):
    return Image.open(path)

def save_with_background(img, dest, format, quality=85, bg_color=(255,255,255)):
    # convert branch: handle alpha -> JPG
    if img.mode in ('RGBA','LA') and format in ('JPEG','JPG'):
        bg = Image.new('RGB', img.size, bg_color)
        if img.mode == 'RGBA':
            bg.paste(img, mask=img.split()[3])
        else:
            bg.paste(img, mask=img.split()[1])
        img = bg
    elif img.mode == 'P':
        img = img.convert('RGBA' if format == 'PNG' else 'RGB')

    params = {}
    if format in ('JPEG','JPG','WEBP'):
        params['quality'] = quality
        params['optimize'] = True
    if format == 'PNG':
        params['optimize'] = True

    img.save(dest, format=format, **params)
    return dest

def convert_format(src, dest, target_format, bg=(255,255,255)):
    # Branch: convert - change type e.g. PNG->JPG, HEIC->PNG, WEBP->JPG, SVG->PNG
    ext = target_format.upper()
    if src.lower().endswith('.svg'):
        # SVG needs cairosvg
        import cairosvg
        png_bytes = cairosvg.svg2png(url=src)
        img = Image.open(io.BytesIO(png_bytes))
    else:
        img = load_image(src)

    # normalize format names
    if ext == 'JPG': ext = 'JPEG'
    return save_with_background(img, dest, ext, quality=90, bg_color=bg)

def compress_image(src, dest, budget_kb=None, lossless=False):
    # Branch: compress - shrink MB/KB
    img = load_image(src)
    fmt = img.format or os.path.splitext(dest)[1][1:].upper()
    if fmt == 'JPG': fmt = 'JPEG'

    if lossless and fmt == 'PNG':
        img.save(dest, format='PNG', optimize=True)
        return dest

    # tight loop that goes red
    quality = 85 if fmt in ('JPEG','WEBP') else None
    floor = 40 if fmt == 'JPEG' else 30

    while True:
        if fmt in ('JPEG','WEBP'):
            save_with_background(img, dest, fmt, quality=quality)
        else:
            # PNG lossy via quantization
            q_img = img.convert('P', palette=Image.ADAPTIVE, colors=max(128, quality*3)) if quality else img
            q_img.save(dest, format='PNG', optimize=True)

        size_kb = os.path.getsize(dest) / 1024
        red = budget_kb is None or size_kb <= budget_kb or (quality is not None and quality <= floor)

        if red:
            return dest, size_kb, quality

        if quality is not None:
            quality -= 5
            if quality < floor:
                quality = floor
        else:
            # no quality param, shrink dimensions 10%
            w,h = img.size
            img = img.resize((int(w*0.9), int(h*0.9)), Image.LANCZOS)

def switch_profile(src, dest, target_profile='RGB'):
    # Branch: profile - RGB for screens, CMYK for printing
    img = load_image(src)

    if target_profile == 'RGB':
        if img.mode == 'CMYK':
            img = img.convert('RGB')
        else:
            img = img.convert('RGB')
        img.save(dest, format='JPEG', quality=90)

    elif target_profile == 'CMYK':
        # PNG cannot hold CMYK, force JPG/TIFF
        if dest.lower().endswith('.png'):
            dest = os.path.splitext(dest)[0] + '.jpg'
        if img.mode != 'CMYK':
            # simple mode convert, use ImageCms if ICC available for better intent
            img = img.convert('CMYK')
        img.save(dest, format='JPEG', quality=95)

    return dest
