#!/usr/bin/env python3
"""The owner's own screenshots and QR posters (added to the v2.3 deck by hand, 3 Dec 2026), made ready for the deck.

    python3 build/prepare_user_shots.py <folder with s02_1.png … s11_1.png>

Writes assets/shots/user/ (only the processed copies are kept in the repo):
  - canvas shots: n8n's floating Execute / Open chat buttons and zoom controls are painted over with the canvas colour;
  - QR posters: every QR code is pixelated so it can't be scanned (one decoded to a third-party short link).
Not used, on purpose: s08_2 (a poster naming a real company's canteen) and s12_1 (a chatbot answer giving a real
company's address): the public deck shows fictitious companies only.
"""
import os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "shots", "user")

CANVAS = {   # file -> (output name, [boxes to paint with the canvas colour])
    "s02_1": ("lab-01-form-to-gmail.png", []),
    "s07_1": ("lab-02-first-ai-agent.png", [(40, 100, 300, 190)]),
    "s06_1": ("lab-03-website-chatbot-webhook.png", []),
    "s04_1": ("lab-05-rag-chatbot.png", [(0, 660, 150, 774), (850, 670, 1345, 760)]),
    "s05_1": ("lab-06-rag-chatbot-webhook.png", [(0, 660, 180, 768), (1000, 672, 1280, 762)]),
    "s03_1": ("lab-09-invoice-ocr.png", []),
    "s10_1": ("check-po-00005-chat.png", []),
    "s11_1": ("check-po-count-chat.png", []),
}
POSTERS = {  # file -> (output name, QR box)
    "s08_1": ("qr-poster-new-year.png", (805, 1125, 1010, 1330)),
    "s09_1": ("qr-poster-fun-walk.png", (100, 740, 565, 1190)),
    "s09_2": ("qr-poster-christmas.png", (440, 770, 880, 1225)),
}


def main(src):
    os.makedirs(OUT, exist_ok=True)
    for f, (name, boxes) in CANVAS.items():
        im = Image.open(os.path.join(src, f + ".png")).convert("RGB")
        bg = im.getpixel((5, im.height // 2)); d = ImageDraw.Draw(im)
        for b in boxes: d.rectangle(b, fill=bg)
        im.save(os.path.join(OUT, name)); print("saved", name)
    for f, (name, box) in POSTERS.items():
        im = Image.open(os.path.join(src, f + ".png")).convert("RGB")
        qr = im.crop(box); w, h = qr.size
        qr = qr.resize((max(1, w // 40), max(1, h // 40)), Image.BILINEAR).resize((w, h), Image.NEAREST)
        im.paste(qr, box[:2])
        im.thumbnail((900, 1300)); im.save(os.path.join(OUT, name)); print("saved", name, "(QR pixelated)")


if __name__ == "__main__":
    main(sys.argv[1])
