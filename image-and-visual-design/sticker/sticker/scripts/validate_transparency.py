#!/usr/bin/env python3
"""
validate_transparency.py - Hard check that sticker PNG has true alpha transparency.
Usage: python scripts/validate_transparency.py /path/to/sticker.png
Exit 0 if transparent, 1 if opaque or no alpha.
"""
import sys
from PIL import Image
import os

def is_transparent(png_path):
    try:
        img = Image.open(png_path)
        # Must have alpha channel
        if img.mode not in ('RGBA', 'LA', 'PA'):
            if 'transparency' not in img.info and img.mode != 'P':
                return False, f"Mode {img.mode} has no alpha"
        
        # Convert to RGBA for check
        rgba = img.convert('RGBA')
        # Check if any pixel has alpha < 255 (truly transparent background)
        # For sticker, corners should be transparent
        width, height = rgba.size
        # Sample border pixels
        transparent_pixels = 0
        for x in [0, width-1]:
            for y in range(height):
                if rgba.getpixel((x, y))[3] == 0:
                    transparent_pixels += 1
        for y in [0, height-1]:
            for x in range(width):
                if rgba.getpixel((x, y))[3] == 0:
                    transparent_pixels += 1
        
        # Also count total transparent pixels
        alpha = rgba.split()[-1]
        transparent_count = sum(1 for p in alpha.getdata() if p == 0)
        
        if transparent_count == 0:
            return False, "No fully transparent pixels found - background is opaque"
        
        # If border has some transparency, likely valid sticker
        if transparent_pixels == 0 and transparent_count < (width*height*0.05):
            return False, f"Only {transparent_count} transparent pixels, expected border transparency for die-cut"
        
        return True, f"Valid transparent sticker: {transparent_count} transparent pixels, mode {img.mode}"
    except Exception as e:
        return False, f"Error checking {png_path}: {e}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_transparency.py <image.png>")
        sys.exit(1)
    
    path = sys.argv[1]
    if not os.path.exists(path):
        print(f"File not found: {path}")
        sys.exit(1)
    
    ok, msg = is_transparent(path)
    print(msg)
    sys.exit(0 if ok else 1)
