# FORMATS.md — disclosed reference

Single source of truth for format support. SKILL.md must not duplicate this.

## Conversion Matrix

| From | To | Library | Notes |
| --- | --- | --- | --- |
| PNG | JPG | Pillow | Composite alpha onto white or user bg, mode RGB |
| PNG | WEBP | Pillow | Preserve alpha if RGBA |
| JPG | PNG | Pillow | Mode RGB or RGBA |
| JPG | WEBP | Pillow | Quality 85 default |
| WEBP | JPG | Pillow | Composite alpha |
| WEBP | PNG | Pillow | Preserve alpha |
| HEIC | PNG | pillow-heif + Pillow | Register HEIF opener |
| HEIC | JPG | pillow-heif + Pillow | Register HEIF opener, composite alpha |
| SVG | PNG | cairosvg + Pillow | Render SVG to PNG bytes then open |
| SVG | JPG | cairosvg + Pillow | Render then composite |

Add rows here, not in SKILL.md.

## Compress Presets

- lossless PNG: Pillow optimize=True
- lossy PNG: quantize to 256 colors if needed
- JPG: quality 85 default, step down 5 per loop, floor 40
- WEBP: quality 80 default, floor 30, method 4
- Budget loop: encode, check size, adjust, repeat. Stop when red.

## Color Profile

- RGB: sRGB, mode RGB or RGBA
- CMYK: mode CMYK, intent perceptual, black point compensation on
- PNG cannot hold CMYK — if target CMYK and PNG requested, output JPG or TIFF and explain
- Pillow: use ImageCms for profile transforms when ICC available, else mode convert
- For screen: convert to RGB, for print: convert to CMYK

## Alpha Handling

When target JPG (no alpha):
- composite: Image.new RGB bg, paste with alpha mask
- default bg white #FFFFFF, user can specify hex

## Quality Floors

- JPG floor 40
- WEBP floor 30
- PNG quantize floor 128 colors

These floors are the red gate for compress.
