#!/usr/bin/env python3
"""Render finished, editable app-store screenshots from a JSON brief."""
import argparse
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont

PRESETS = {
    # Apple App Store Connect iPhone with Dynamic Island (medium display).
    # This is the safest default required iPhone family as of 2026-12.
    "iphone_dynamic_island_medium": (1179, 2556),
    "iphone_dynamic_island_medium_1206": (1206, 2622),
    # Apple accepts these Dynamic Island large-display sizes as well.
    "iphone_dynamic_island_large_1320": (1320, 2868),
    "iphone_dynamic_island_large_1290": (1290, 2796),
    "iphone_dynamic_island_large_1260": (1260, 2736),
    # Compatibility aliases for existing briefs. Prefer the explicit names above.
    "iphone_6_9": (1320, 2868),
    "iphone_6_7": (1290, 2796),
    "android_phone": (1080, 1920),
    # Apple iPad 13-inch accepted screenshot sizes.
    "ipad_13": (2064, 2752),
    "ipad_13_legacy": (2048, 2732),
    # Compatibility alias; it intentionally maps to a valid 2048x2732 size.
    "ipad_12_9": (2048, 2732),
    "mac_1280_800": (1280, 800),
}


def font(name, size, bold=False):
    candidates = [
        name,
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size=size)
        except OSError:
            pass
    return ImageFont.load_default()


def rounded_mask(size, radius):
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *size), radius=radius, fill=255)
    return mask


def fit_cover(image, size):
    scale = max(size[0] / image.width, size[1] / image.height)
    image = image.resize((round(image.width * scale), round(image.height * scale)), Image.Resampling.LANCZOS)
    x, y = (image.width - size[0]) // 2, (image.height - size[1]) // 2
    return image.crop((x, y, x + size[0], y + size[1]))


def draw_text(draw, xy, text, font_obj, color, width, spacing=10):
    words = text.split()
    lines, current = [], ""
    for word in words:
        proposal = f"{current} {word}".strip()
        if current and draw.textbbox((0, 0), proposal, font=font_obj)[2] > width:
            lines.append(current)
            current = word
        else:
            current = proposal
    if current:
        lines.append(current)
    rendered = "\n".join(lines)
    draw.multiline_text(xy, rendered, font=font_obj, fill=color, spacing=spacing)
    return draw.multiline_textbbox(xy, rendered, font=font_obj, spacing=spacing)


def render(brief_path):
    brief_path = Path(brief_path).resolve()
    brief = json.loads(brief_path.read_text())
    width, height = PRESETS.get(brief.get("preset"), (0, 0))
    if not width:
        raise SystemExit(f"Unknown preset: {brief.get('preset')}. Use one of: {', '.join(PRESETS)}")
    root = brief_path.parent
    output = root / brief.get("output_dir", "output")
    output.mkdir(parents=True, exist_ok=True)
    brand = brief.get("brand", {})
    typeface = brand.get("font", "DejaVuSans.ttf")
    margin = round(width * .09)
    for index, slide in enumerate(brief["slides"], 1):
        background = slide.get("background", brand.get("primary", "#24233A"))
        canvas = Image.new("RGB", (width, height), background)
        accent = ImageColor.getrgb(slide.get("accent", "#FFFFFF"))
        glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.ellipse((width * .22, height * .40, width * 1.15, height * 1.25), fill=(*accent, 72))
        glow = glow.filter(ImageFilter.GaussianBlur(width // 7))
        canvas = Image.alpha_composite(canvas.convert("RGBA"), glow)
        draw = ImageDraw.Draw(canvas)
        color = brand.get("text", "#FFFFFF")
        eyebrow_font = font(typeface, round(width * .040), True)
        headline_font = font(typeface, round(width * .105), True)
        body_font = font(typeface, round(width * .043))
        top = round(height * .10)
        draw.text((margin, top), slide.get("eyebrow", "").upper(), font=eyebrow_font, fill=(*accent, 255))
        headline_top = top + round(height * .06)
        draw.multiline_text((margin, headline_top), slide["headline"], font=headline_font, fill=color, spacing=round(width * .015))
        body_top = headline_top + round(height * .29)
        draw_text(draw, (margin, body_top), slide.get("body", ""), body_font, color, width - 2 * margin, round(width * .01))
        source = root / slide["screen"]
        if not source.exists():
            raise SystemExit(f"Missing screen image: {source}")
        screenshot = Image.open(source).convert("RGB")
        frame_w = round(width * .76)
        frame_h = round(frame_w * screenshot.height / screenshot.width)
        max_h = round(height * .50)
        if frame_h > max_h:
            frame_h, frame_w = max_h, round(max_h * screenshot.width / screenshot.height)
        framed = fit_cover(screenshot, (frame_w, frame_h))
        radius = round(frame_w * .06)
        shadow = Image.new("RGBA", (frame_w + 80, frame_h + 100), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((40, 35, frame_w + 40, frame_h + 35), radius=radius, fill=(0, 0, 0, 125))
        shadow = shadow.filter(ImageFilter.GaussianBlur(28))
        x = (width - frame_w) // 2
        y = round(height * (.51 if slide.get("layout", "bottom") == "bottom" else .30))
        canvas.alpha_composite(shadow, (x - 40, y - 35))
        frame = Image.new("RGBA", (frame_w + 18, frame_h + 18), (255, 255, 255, 230))
        frame.paste(framed, (9, 9), rounded_mask((frame_w, frame_h), radius))
        canvas.alpha_composite(frame, (x - 9, y - 9))
        filename = f"{index:02d}-{slide.get('slug', 'slide')}.png"
        canvas.convert("RGB").save(output / filename, "PNG", optimize=True)
        print(output / filename)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render app-store screenshots from a JSON brief")
    parser.add_argument("brief", help="Path to brief.json")
    args = parser.parse_args()
    render(args.brief)
