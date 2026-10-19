#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "data/visuals/production_assets_recursive_ai"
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
        "tag": "FRONTIER AI REVOLUTION",
        "title": "SERGEY BRIN:\nAI BUILDS ITSELF",
        "sub": "GOOGLE GEMINI RECURSIVE ENGINE",
        "highlight": "MODELS NOW DESIGN THEIR OWN SUCCESSORS",
        "bg_color": (10, 18, 38),
        "accent": (0, 220, 255)
    },
    {
        "file": "card2_mechanisms.png",
        "tag": "AUTONOMOUS ENGINEERING",
        "title": "SYNTHETIC CURRICULA\n& KERNEL TUNING",
        "sub": "LOW-LEVEL TPU & GPU CODE REFACTORED",
        "highlight": "NEURAL EVALUATORS SCORE EVERY TOKEN",
        "bg_color": (14, 25, 45),
        "accent": (140, 90, 255)
    },
    {
        "file": "card3_acceleration.png",
        "tag": "EXPONENTIAL TAKEOFF",
        "title": "10X ACCELERATION\nIN RESEARCH",
        "sub": "HUMAN BOTTLENECKS REMOVED FROM LOOP",
        "highlight": "CONTINUOUS 24/7 SELF-IMPROVEMENT",
        "bg_color": (8, 28, 25),
        "accent": (0, 255, 180)
    },
    {
        "file": "card4_future.png",
        "tag": "THE NEXT FRONTIER",
        "title": "BEYOND HUMAN\nCODE CONSTRAINTS",
        "sub": "RECURSIVE INTELLIGENCE CYCLE UNLOCKED",
        "highlight": "FOUNDATIONAL MODELS SCALING FASTER",
        "bg_color": (28, 16, 12),
        "accent": (255, 160, 0)
    },
    {
        "file": "card5_subscribe.png",
        "tag": "DAILY AI BREAKTHROUGHS",
        "title": "SUBSCRIBE TO\nLIDO AI LAB",
        "sub": "@LIDOAILAB • AUTONOMOUS NEWS FACTORY",
        "highlight": "STAY AHEAD OF FRONTIER AI DISRUPTIONS",
        "bg_color": (12, 16, 30),
        "accent": (255, 60, 90)
    }
]

for c in cards:
    img = Image.new("RGB", (W, H), color=c["bg_color"])
    draw = ImageDraw.Draw(img)

    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(30, 45, 65, 40), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(30, 45, 65, 40), width=1)

    draw.rounded_rectangle([100, 250, W - 100, 340], radius=20, fill=(20, 35, 60), outline=c["accent"], width=3)
    font_tag = get_font(38)
    draw.text((W / 2, 295), c["tag"], font=font_tag, fill=c["accent"], anchor="mm")

    font_title = get_font(72)
    draw.multiline_text((W / 2, 850), c["title"], font=font_title, fill=(255, 255, 255), anchor="mm", align="center", spacing=25)

    font_sub = get_font(38)
    draw.text((W / 2, 1050), c["sub"], font=font_sub, fill=(190, 215, 245), anchor="mm")

    draw.rounded_rectangle([80, 1350, W - 80, 1500], radius=24, fill=(18, 28, 50), outline=c["accent"], width=4)
    font_hl = get_font(36)
    draw.text((W / 2, 1425), c["highlight"], font=font_hl, fill=(255, 255, 255), anchor="mm")

    out_p = os.path.join(OUT_DIR, c["file"])
    img.save(out_p, "PNG")
    print(f"Rendered: {out_p}")

print("All recursive AI graphics cards rendered successfully!")
