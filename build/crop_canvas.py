"""Crop an n8n canvas screenshot (capture_n8n_workflow_shots.py, 1600x900 @2x) to the workflow itself.

The fit-to-view shot keeps n8n's chrome (sidebar, tabs, toolbars) and wide empty margins, so on a slide the nodes
and sticky notes were too small to read (C978 v2.2 QA). This finds the bounding box of everything that is not
canvas background inside the canvas area, masks n8n's floating controls, pads it, and saves a copy."""
import os
from PIL import Image, ImageChops, ImageFilter

S = 1.6   # screenshot px per CSS px of the 2000-wide reference frame (3200 px / 2000)
CANVAS = (95, 108, 1915, 1079)                                   # x0, y0, x1, y1 in 2000x1125 frame
MASKS = [(60, 995, 280, 1072), (1040, 990, 1150, 1072)]           # zoom controls, logs toggle


def crop(src, dst, pad=28, min_aspect=1.25):
    im = Image.open(src).convert("RGB")
    sx = im.width / 2000
    box = tuple(int(v * sx) for v in CANVAS)
    masks = MASKS
    if im.width != 3200:          # a canvas-element shot (capture v3.0): no chrome, the whole image is canvas
        box = (0, 0, im.width, im.height)        # mask the editor tabs (top), the toolbar (right) and the logs toggle (bottom)
        W, H = im.width, im.height; sx = 1
        masks = [(0, 0, W, int(H * .045)), (int(W * .93), 0, W, H), (0, int(H * .9), W, H)]
    area = im.crop(box)
    bg = area.getpixel((10, area.height // 2))
    work = area.copy()
    for m in masks:
        x0, y0, x1, y1 = (int(v * sx) for v in m)
        work.paste(bg, (max(0, x0 - box[0]), max(0, y0 - box[1]), max(0, x1 - box[0]), max(0, y1 - box[1])))
    # n8n's dot grid is a 1-2 px dot every ~21 px: a 12 px box blur averages it to ~0, while text, borders and
    # node cards (many dark pixels close together) stay well above the threshold. (A min filter erased thin text.)
    diff = ImageChops.difference(work, Image.new("RGB", work.size, bg)).convert("L").filter(ImageFilter.BoxBlur(12))
    diff = diff.point(lambda v: 255 if v > 3 else 0)
    bb = diff.getbbox()
    if not bb:
        im.save(dst); return dst
    p = int(pad * sx)
    l, t, r, b = max(0, bb[0] - p), max(0, bb[1] - p), min(area.width, bb[2] + p), min(area.height, bb[3] + p)
    w, h = r - l, b - t
    if w / h < min_aspect:                                      # widen very tall crops a little (slide is landscape)
        extra = int(h * min_aspect - w) // 2
        l, r = max(0, l - extra), min(area.width, r + extra)
    for m in masks:                                              # hide n8n's floating controls in the output too
        x0, y0, x1, y1 = (int(v * sx) for v in m)
        area.paste(bg, (max(0, x0 - box[0]), max(0, y0 - box[1]), max(0, x1 - box[0]), max(0, y1 - box[1])))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    area.crop((l, t, r, b)).save(dst)
    return dst


if __name__ == "__main__":
    import sys
    print(crop(sys.argv[1], sys.argv[2]))


def crop_modal(src, dst, pad=3):
    """Crop a screenshot to its open dialog: n8n blurs and greys the page behind a modal, so the dialog is the
    only large pure-white area (C978 v2.2 QA: the Lab 10 upload shot was 'mostly a blurred modal')."""
    im = Image.open(src).convert("RGB")
    white = im.convert("L").point(lambda v: 255 if v >= 250 else 0).filter(ImageFilter.MinFilter(9))
    bb = white.getbbox()
    if not bb:
        im.save(dst); return dst
    p = int(pad * im.width / 2000)
    box = (max(0, bb[0] - p), max(0, bb[1] - p), min(im.width, bb[2] + p), min(im.height, bb[3] + p))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.crop(box).save(dst)
    return dst
