#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "data/visuals/production_assets_biosecurity"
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
        "tag": "GLOBAL BIO-DEFENSE",
        "title": "UK LAUNCHES £100M\nAI BIOSECURITY LAB",
        "sub": "STATE-BACKED AI DEFENSE INITIATIVE",
        "highlight": "PREVENTING PATHOGEN DESIGN AT THE SOURCE",
        "bg_color": (10, 24, 28),
        "accent": (0, 255, 210)
    },
    {
        "file": "card2_partners.png",
        "tag": "FRONTIER ALLIANCE",
        "title": "OPENAI & ANTHROPIC\nJOIN FORCES",
        "sub": "MODEL AUDITING AGAINST BIO-THREATS",
        "highlight": "REAL-TIME PATHOGEN SCREENING APIS",
        "bg_color": (12, 18, 38),
        "accent": (0, 210, 255)
    },
    {
        "file": "card3_dna_screening.png",
        "tag": "ENFORCEMENT PROTOCOL",
        "title": "MANDATORY DNA\nSYNTHESIS CHECK",
        "sub": "GENE PRINTERS REQUIRE CRYPTO CLEARANCE",
        "highlight": "ZERO UNAUTHORIZED SYNTHESIS ORDERS",
        "bg_color": (28, 14, 18),
        "accent": (255, 60, 90)
    },
    {
        "file": "card4_impact.png",
        "tag": "NATIONAL SECURITY",
        "title": "PHYSICAL DEFENSE\nFOR FRONTIER AI",
        "sub": "REGULATORY SOVEREIGNTY MEETS SILICON",
        "highlight": "CLOSING THE BIO-AGENT THREAT VECTOR",
        "bg_color": (16, 24, 18),
        "accent": (0, 255, 140)
    },
    {
        "file": "card5_subscribe.png",
        "tag": "FRONTIER AI INTELLIGENCE",
        "title": "SUBSCRIBE TO\nLIDO AI LAB",
        "sub": "@LIDOAILAB • DAILY BREAKTHROUGHS",
        "highlight": "FOLLOW GLOBAL AI DEFENSE STANDARDS",
        "bg_color": (10, 14, 28),
        "accent": (140, 90, 255)
    }
]

for c in cards:
    img = Image.new("RGB", (W, H), color=c["bg_color"])
    draw = ImageDraw.Draw(img)

    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(30, 45, 55, 40), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(30, 45, 55, 40), width=1)

    draw.rounded_rectangle([100, 250, W - 100, 340], radius=20, fill=(20, 35, 45), outline=c["accent"], width=3)
    font_tag = get_font(38)
    draw.text((W / 2, 295), c["tag"], font=font_tag, fill=c["accent"], anchor="mm")

    font_title = get_font(72)
    draw.multiline_text((W / 2, 850), c["title"], font=font_title, fill=(255, 255, 255), anchor="mm", align="center", spacing=25)

    font_sub = get_font(38)
    draw.text((W / 2, 1050), c["sub"], font=font_sub, fill=(190, 215, 235), anchor="mm")

    draw.rounded_rectangle([80, 1350, W - 80, 1500], radius=24, fill=(18, 28, 40), outline=c["accent"], width=4)
    font_hl = get_font(36)
    draw.text((W / 2, 1425), c["highlight"], font=font_hl, fill=(255, 255, 255), anchor="mm")

    out_p = os.path.join(OUT_DIR, c["file"])
    img.save(out_p, "PNG")
    print(f"Rendered: {out_p}")

print("All biosecurity graphics cards rendered successfully!")
