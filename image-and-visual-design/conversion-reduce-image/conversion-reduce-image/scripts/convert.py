"""
scripts/convert.py - entry point for conversion-reduce-image skill
Tight wrappers around core.py
"""
from .core import convert_format, compress_image, switch_profile

__all__ = ["convert_format", "compress_image", "switch_profile"]
