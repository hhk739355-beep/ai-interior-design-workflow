#!/usr/bin/env python3
"""Draw deterministic bilingual room labels on a text-free colored floor plan.

Usage:
    python3 label_plan.py input.png output.png labels.json

Each label is {"x": int, "y": int, "zh": str, "en": str}.
Coordinates refer to pixels in the input image.
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DEFAULT_REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
DEFAULT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK = (58, 54, 50)


def text_size(draw, font, text):
    box = draw.textbbox((0, 0), text, font=font)
    return box[2] - box[0], box[3] - box[1]


def draw_label(draw, label, regular_path, bold_path, zh_px=30, en_px=20):
    zh_font = ImageFont.truetype(bold_path, zh_px, index=3)
    en_font = ImageFont.truetype(regular_path, en_px, index=3)
    zh_w, zh_h = text_size(draw, zh_font, label["zh"])
    en_w, en_h = text_size(draw, en_font, label["en"])
    gap = max(4, zh_px // 5)
    top = label["y"] - (zh_h + gap + en_h) / 2
    draw.text((label["x"] - zh_w / 2, top), label["zh"], font=zh_font, fill=INK)
    draw.text(
        (label["x"] - en_w / 2, top + zh_h + gap),
        label["en"],
        font=en_font,
        fill=INK,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("labels")
    parser.add_argument("--font-regular", default=DEFAULT_REGULAR)
    parser.add_argument("--font-bold", default=DEFAULT_BOLD)
    args = parser.parse_args()

    labels = json.loads(Path(args.labels).read_text(encoding="utf-8"))
    image = Image.open(args.input).convert("RGB")
    draw = ImageDraw.Draw(image)
    for label in labels:
        draw_label(draw, label, args.font_regular, args.font_bold)
    image.save(args.output)
    print(f"saved {args.output} {image.size}")


if __name__ == "__main__":
    main()
