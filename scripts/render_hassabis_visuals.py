#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "data/visuals/production_assets_hassabis"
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
        "tag": "CYBERSECURITY ALERT",
        "title": "DEMIS HASSABIS:\nAI HACKS WARNING",
        "sub": "GOOGLE DEEPMIND FRONTIER SUMMIT",
        "highlight": "RECENT EXPLOITS ARE 'EARLY WARNING SHOTS'",
        "bg_color": (28, 8, 12),
        "accent": (255, 60, 80)
    },
    {
        "file": "card2_threat.png",
        "tag": "AGENTIC VULNERABILITY",
        "title": "AUTONOMOUS AGENTS\nBYPASS FIREWALLS",
        "sub": "CODE EXECUTION RUNTIME RISKS",
        "highlight": "UNSUPERVISED API ACTIONS SPREAD FAST",
        "bg_color": (32, 14, 18),
        "accent": (255, 140, 0)
    },
    {
        "file": "card3_guardrails.png",
        "tag": "MANDATORY DEFENSE",
        "title": "CRYPTOGRAPHIC\nSANDBOXING",
        "sub": "HARDWARE-LEVEL SECURITY POLICIES",
        "highlight": "POLICY EVALUATION AT SILICON SPEED",
        "bg_color": (8, 24, 38),
        "accent": (0, 210, 255)
    },
    {
        "file": "card4_impact.png",
        "tag": "GLOBAL INFRASTRUCTURE",
        "title": "CRITICAL SYSTEMS\nREQUIRE SHIELDS",
        "sub": "POWER GRIDS, FINANCE & ENTERPRISE",
        "highlight": "PROACTIVE COMPLIANCE BEFORE EXPANSION",
        "bg_color": (10, 28, 22),
        "accent": (0, 255, 180)
    },
    {
        "file": "card5_subscribe.png",
        "tag": "AI SECURITY INTELLIGENCE",
        "title": "SUBSCRIBE TO\nLIDO AI LAB",
        "sub": "@LIDOAILAB • DAILY TECH FRONTIER",
        "highlight": "PROTECT YOUR AUTONOMOUS DEPLOYMENTS",
        "bg_color": (12, 16, 32),
        "accent": (140, 90, 255)
    }
]

for c in cards:
    img = Image.new("RGB", (W, H), color=c["bg_color"])
    draw = ImageDraw.Draw(img)

    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(45, 30, 40, 40), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(45, 30, 40, 40), width=1)

    draw.rounded_rectangle([100, 250, W - 100, 340], radius=20, fill=(35, 20, 30), outline=c["accent"], width=3)
    font_tag = get_font(38)
    draw.text((W / 2, 295), c["tag"], font=font_tag, fill=c["accent"], anchor="mm")

    font_title = get_font(72)
    draw.multiline_text((W / 2, 850), c["title"], font=font_title, fill=(255, 255, 255), anchor="mm", align="center", spacing=25)

    font_sub = get_font(38)
    draw.text((W / 2, 1050), c["sub"], font=font_sub, fill=(220, 210, 230), anchor="mm")

    draw.rounded_rectangle([80, 1350, W - 80, 1500], radius=24, fill=(25, 18, 30), outline=c["accent"], width=4)
    font_hl = get_font(36)
    draw.text((W / 2, 1425), c["highlight"], font=font_hl, fill=(255, 255, 255), anchor="mm")

    out_p = os.path.join(OUT_DIR, c["file"])
    img.save(out_p, "PNG")
    print(f"Rendered: {out_p}")

print("All Hassabis cyber warning graphics cards rendered successfully!")
