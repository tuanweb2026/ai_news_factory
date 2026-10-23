#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "data/visuals/production_assets_claude_duet"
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
        "tag": "CONSUMER AGENT LAUNCH",
        "title": "ANTHROPIC LAUNCHES\nCLAUDE DUET",
        "sub": "ALWAYS-ON PERSONAL AI ASSISTANT",
        "highlight": "PRIVACY-FIRST ZERO-KNOWLEDGE RUNTIME",
        "bg_color": (28, 14, 10),
        "accent": (255, 140, 70)
    },
    {
        "file": "card2_rivals.png",
        "tag": "AGENT PLATFORM WAR",
        "title": "CLAUDE DUET VS\nMETA MUSE & DOTS",
        "sub": "THE THREE-WAY BATTLE FOR DEVICES",
        "highlight": "DESKTOP, MOBILE & AMBIENT AI SYNC",
        "bg_color": (14, 20, 38),
        "accent": (0, 210, 255)
    },
    {
        "file": "card3_privacy.png",
        "tag": "SECURITY & ISOLATION",
        "title": "ZERO-KNOWLEDGE\nPRIVACY SANDBOX",
        "sub": "NO AD TRACKING • LOCAL VERIFICATION",
        "highlight": "CRYPTOGRAPHIC PERMISSION PROOFS",
        "bg_color": (8, 28, 22),
        "accent": (0, 255, 170)
    },
    {
        "file": "card4_future.png",
        "tag": "AGENTIC REVOLUTION",
        "title": "THE OPERATING SYSTEM\nOF EVERYDAY LIFE",
        "sub": "AUTONOMOUS CALENDARS & WORKFLOWS",
        "highlight": "EXPANDING ANTHROPIC TO BILLIONS",
        "bg_color": (22, 12, 32),
        "accent": (160, 90, 255)
    },
    {
        "file": "card5_subscribe.png",
        "tag": "FRONTIER AI INTELLIGENCE",
        "title": "SUBSCRIBE TO\nLIDO AI LAB",
        "sub": "@LIDOAILAB • DAILY TECH FRONTIER",
        "highlight": "MASTER PERSONAL AI ASSISTANTS",
        "bg_color": (10, 14, 28),
        "accent": (255, 60, 90)
    }
]

for c in cards:
    img = Image.new("RGB", (W, H), color=c["bg_color"])
    draw = ImageDraw.Draw(img)

    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(35, 45, 60, 40), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(35, 45, 60, 40), width=1)

    draw.rounded_rectangle([100, 250, W - 100, 340], radius=20, fill=(25, 30, 45), outline=c["accent"], width=3)
    font_tag = get_font(38)
    draw.text((W / 2, 295), c["tag"], font=font_tag, fill=c["accent"], anchor="mm")

    font_title = get_font(72)
    draw.multiline_text((W / 2, 850), c["title"], font=font_title, fill=(255, 255, 255), anchor="mm", align="center", spacing=25)

    font_sub = get_font(38)
    draw.text((W / 2, 1050), c["sub"], font=font_sub, fill=(210, 220, 240), anchor="mm")

    draw.rounded_rectangle([80, 1350, W - 80, 1500], radius=24, fill=(20, 25, 40), outline=c["accent"], width=4)
    font_hl = get_font(36)
    draw.text((W / 2, 1425), c["highlight"], font=font_hl, fill=(255, 255, 255), anchor="mm")

    out_p = os.path.join(OUT_DIR, c["file"])
    img.save(out_p, "PNG")
    print(f"Rendered: {out_p}")

print("All Claude Duet graphics cards rendered successfully!")
