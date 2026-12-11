#!/usr/bin/env python3
"""Cut a subject out onto a transparent (alpha) background, two ways.

Bundled with the `transparent-background-image` skill; at runtime it is staged
into the code-interpreter sandbox at
`~/skills/transparent-background-image/scripts/cutout.py` and invoked from the
skill's steps. See the skill's SKILL.md for the flow.

Subcommands (an `image_gen` call happens before each one: generate the subject
on a flat key color before `chroma`, generate a silhouette mask before `mask`):

  chroma  - remove a flat key color (chroma key), despill + feather the edge.
  mask    - cut the source pixels with a black/white silhouette mask.

Both save an RGBA PNG and print a `status` line that the skill reads to decide
the next step. Pillow / OpenCV / NumPy are imported lazily inside each
subcommand so `--help` works anywhere.
"""

import argparse


def _threshold(v):
    """Parse the mask threshold: an int, or 'none' for soft (gradient) alpha."""
    if v.strip().lower() == "none":
        return None
    return int(v)


def cmd_chroma(a):
    import cv2
    import numpy as np
    from PIL import Image

    h = a.bg_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    bg = np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)

    rgb = np.asarray(Image.open(a.input).convert("RGB"), dtype=np.float32)
    dist = np.sqrt(((rgb - bg) ** 2).sum(axis=2))
    alpha = np.clip((dist - a.tolerance) / max(1.0, a.soft), 0.0, 1.0).astype(
        np.float32
    )

    # Despill: neutralize the key tint in the contaminated ring just inside the matte edge.
    bright = bg > bg.mean()
    solid = (alpha >= 0.5).astype(np.uint8)
    d = 2 * a.despill + 1
    inner = cv2.erode(solid, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d)))
    ring = ((solid > 0) & (inner == 0))[..., None] & bright
    cap = rgb[..., ~bright].max(axis=2, keepdims=True)
    rgb = np.where(ring, np.minimum(rgb, cap), rgb)

    # Choke the matte inward so the outermost contaminated pixels go transparent,
    # then feather the edge.
    c = 2 * a.choke + 1
    alpha = cv2.erode(alpha, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (c, c)))
    a8 = np.clip(cv2.GaussianBlur(alpha, (0, 0), a.feather) * 255, 0, 255).astype(
        np.uint8
    )
    Image.fromarray(
        np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a8]), "RGBA"
    ).save(a.out, "PNG")

    kept = float((a8 > 16).mean())

    # Inspect the result for a residual color edge: when many semi-transparent edge
    # pixels keep a despilled color still close to the key color, the key color is
    # clinging to soft/fuzzy edges (hair, fur, feathers) that chroma keying can't
    # clear without eating the subject. A binary mask handles those. (edge_frac is
    # reported for diagnostics only; it doesn't separate flat vs fuzzy subjects,
    # e.g. anti-aliased text logos have a large edge_frac yet key out cleanly.)
    subj = a8 > 16
    edge = (a8 > 20) & (a8 < 235)
    edge_frac = float(int(edge.sum()) / max(1, int(subj.sum())))
    if bool(edge.any()):
        edge_dist = np.sqrt(((rgb[edge] - bg) ** 2).sum(axis=1))
        edge_spill = float((edge_dist < a.tolerance + a.soft).mean())
    else:
        edge_spill = 0.0
    color_edge = edge_spill > 0.20

    if kept > 0.97:
        status = "suspect_nothing_removed"
    elif kept < 0.03:
        status = "suspect_all_removed"
    elif color_edge:
        status = "color_edge"
    else:
        status = "ok"
    print(
        f"bg_color={tuple(int(v) for v in bg)} kept_fraction={kept:.3f} "
        f"edge_frac={edge_frac:.3f} edge_spill={edge_spill:.3f} "
        f"status={status} output={a.out}"
    )


def cmd_mask(a):
    import numpy as np
    from PIL import Image, ImageFilter

    src = Image.open(a.source).convert("RGBA")
    mask = Image.open(a.mask).convert("L")

    # image_gen returns its OWN resolution; force the mask back onto the source pixel grid.
    if mask.size != src.size:
        mask = mask.resize(src.size, Image.BILINEAR)

    arr = np.asarray(mask, dtype=np.float32)
    if a.invert:
        arr = 255.0 - arr
    if a.threshold is not None:
        arr = np.where(arr >= a.threshold, 255.0, 0.0)

    # Trust the mask as-is: the generated mask is already fully filled (no interior
    # holes), so every black region (including genuine see-through gaps between legs,
    # a handle, or a donut hole) stays transparent. No hole filling.

    # Choke the matte inward so any contaminated edge pixels from the old background
    # go transparent.
    if a.choke > 0:
        arr = np.asarray(
            Image.fromarray(arr.astype(np.uint8), "L").filter(
                ImageFilter.MinFilter(2 * a.choke + 1)
            ),
            dtype=np.float32,
        )

    rgba = np.dstack([np.asarray(src)[..., :3], np.clip(arr, 0, 255).astype(np.uint8)])
    Image.fromarray(rgba, "RGBA").save(a.out, "PNG")

    kept = float((arr > 16).mean())
    if 0.03 <= kept <= 0.97:
        status = "ok"
    elif kept > 0.97:
        status = "suspect_nothing_removed"
    else:
        status = "suspect_all_removed"
    print(
        f"src={src.size} mask={mask.size} kept_fraction={kept:.3f} "
        f"status={status} output={a.out}"
    )


def main():
    p = argparse.ArgumentParser(
        description="Cut a subject out onto a transparent (alpha) background."
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    ck = sub.add_parser("chroma", help="chroma-key a flat key color to alpha")
    ck.add_argument(
        "--input", required=True, help="image_gen output on the flat key color"
    )
    ck.add_argument(
        "--bg-color",
        required=True,
        dest="bg_color",
        help="key color hex you generated on, e.g. #FF00FF",
    )
    ck.add_argument(
        "--out",
        required=True,
        help="output RGBA PNG, e.g. /mnt/data/<subject>_cutout.png",
    )
    ck.add_argument(
        "--tolerance",
        type=float,
        default=70.0,
        help="color distance <= this is fully transparent",
    )
    ck.add_argument(
        "--soft", type=float, default=40.0, help="soft falloff width past tolerance"
    )
    ck.add_argument(
        "--choke",
        type=int,
        default=1,
        help="px to contract the matte; raise to 2 if a faint colored rim survives",
    )
    ck.add_argument("--despill", type=int, default=3, help="despill ring width (px)")
    ck.add_argument("--feather", type=float, default=0.8, help="edge softness (px)")
    ck.set_defaults(func=cmd_chroma)

    mk = sub.add_parser("mask", help="cut with a black/white silhouette mask")
    mk.add_argument(
        "--source",
        required=True,
        help="pixels to keep: generated subject, or the user's upload for image-to-image",
    )
    mk.add_argument(
        "--mask",
        required=True,
        help="white=keep / black=drop silhouette mask image_gen returned",
    )
    mk.add_argument(
        "--out",
        required=True,
        help="output RGBA PNG, e.g. /mnt/data/<subject>_cutout.png",
    )
    mk.add_argument(
        "--invert",
        action="store_true",
        help="flip if the SUBJECT got removed instead of the background",
    )
    mk.add_argument(
        "--threshold",
        type=_threshold,
        default=128,
        help="gray >= threshold keeps the pixel; pass 'none' for soft (gradient) alpha",
    )
    mk.add_argument(
        "--choke",
        type=int,
        default=1,
        help="px pulled inward to trim any rim from the old background; 0 = off",
    )
    mk.set_defaults(func=cmd_mask)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
