#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "data/visuals/production_assets_nuclear"
os.makedirs(OUT_DIR, exist_ok=True)
W, H = 1080, 1920

def get_font(size):
    for path in [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"
    ]:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

cards = [
    {
        "file": "card1_hook.png",
        "tag": "FRONTIER INFRASTRUCTURE",
        "title": "GOOGLE DEEPMIND\nHIRES NUCLEAR PROS",
        "sub": "NEXT-GEN AI SUPERCOMPUTERS",
        "highlight": "AI COMPUTE OUTGROWS POWER GRIDS",
        "bg_color": (10, 20, 35),
        "accent": (0, 220, 255)
    },
    {
        "file": "card2_power_ceiling.png",
        "tag": "ENERGY BOTTLENECK",
        "title": "GIGAWATTS OF\n24/7 BASELOAD",
        "sub": "MUNICIPAL ELECTRICAL GRIDS REACH LIMIT",
        "highlight": "SCALING LAWS REQUIRE UNINTERRUPTED POWER",
        "bg_color": (28, 18, 10),
        "accent": (255, 160, 0)
    },
    {
        "file": "card3_smr.png",
        "tag": "ATOMIC AI MICROGRIDS",
        "title": "SMALL MODULAR\nREACTORS (SMR)",
        "sub": "DEDICATED NUCLEAR CORES ON CAMPUS",
        "highlight": "ZERO-CARBON CONTINUOUS COMPUTE ENERGY",
        "bg_color": (12, 28, 22),
        "accent": (0, 255, 170)
    },
    {
        "file": "card4_future.png",
        "tag": "SCALING REVOLUTION",
        "title": "ATOMIC ERA OF\nARTIFICIAL INTEL",
        "sub": "THE RACE FOR EXAWATT SCALE",
        "highlight": "SILICON BOUND TO NUCLEAR CAPACITY",
        "bg_color": (18, 12, 32),
        "accent": (160, 100, 255)
    },
    {
        "file": "card5_subscribe.png",
        "tag": "FRONTIER AI INTELLIGENCE",
        "title": "SUBSCRIBE TO\nLIDO AI LAB",
        "sub": "@LIDOAILAB • DAILY BREAKTHROUGHS",
        "highlight": "FOLLOW THE PHYSICAL AI REVOLUTION",
        "bg_color": (8, 14, 28),
        "accent": (255, 70, 100)
    }
]

for c in cards:
    img = Image.new("RGB", (W, H), color=c["bg_color"])
    draw = ImageDraw.Draw(img)

    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(30, 45, 65, 40), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(30, 45, 65, 40), width=1)

    draw.rounded_rectangle([100, 250, W - 100, 340], radius=20, fill=(20, 35, 55), outline=c["accent"], width=3)
    font_tag = get_font(38)
    draw.text((W / 2, 295), c["tag"], font=font_tag, fill=c["accent"], anchor="mm")

    font_title = get_font(72)
    draw.multiline_text((W / 2, 850), c["title"], font=font_title, fill=(255, 255, 255), anchor="mm", align="center", spacing=25)

    font_sub = get_font(38)
    draw.text((W / 2, 1050), c["sub"], font=font_sub, fill=(190, 215, 245), anchor="mm")

    draw.rounded_rectangle([80, 1350, W - 80, 1500], radius=24, fill=(18, 28, 48), outline=c["accent"], width=4)
    font_hl = get_font(36)
    draw.text((W / 2, 1425), c["highlight"], font=font_hl, fill=(255, 255, 255), anchor="mm")

    out_p = os.path.join(OUT_DIR, c["file"])
    img.save(out_p, "PNG")
    print(f"Rendered: {out_p}")

print("All nuclear power graphics cards rendered successfully!")
