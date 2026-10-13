#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "data/visuals/production_assets_alphaproof"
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
        "tag": "DEEPMIND FRONTIER AI",
        "title": "ALPHAPROOF\nNEXUS",
        "sub": "SOLVING OPEN MATHEMATICAL THEOREMS",
        "highlight": "0% HALLUCINATION • FORMAL REASONING",
        "bg_color": (10, 18, 38),
        "accent": (0, 212, 255)
    },
    {
        "file": "card2_lean.png",
        "tag": "NEURAL + FORMAL VERIFIER",
        "title": "GEMINI LLM +\nLEAN 4 KERNEL",
        "sub": "DETERMINISTIC COMPILER VALIDATION",
        "highlight": "NEURAL INTUITION WITH PROOF CERTAINTY",
        "bg_color": (12, 22, 45),
        "accent": (140, 80, 255)
    },
    {
        "file": "card3_breakthrough.png",
        "tag": "PEER-REVIEWED BREAKTHROUGH",
        "title": "DOZENS OF OPEN\nPROBLEMS SOLVED",
        "sub": "VERIFIED BY LEAN MATHEMATICAL PROVER",
        "highlight": "FULL COMPILER PASSED • NATURE AUDIT",
        "bg_color": (8, 25, 35),
        "accent": (0, 255, 170)
    },
    {
        "file": "card4_impact.png",
        "tag": "MATHEMATICAL REVOLUTION",
        "title": "END OF AI\nHALLUCINATIONS",
        "sub": "GUARANTEED CORRECTNESS IN REASONING",
        "highlight": "FRONTIER AI TRANSFORMS PURE SCIENCE",
        "bg_color": (15, 18, 32),
        "accent": (255, 180, 0)
    },
    {
        "file": "card5_subscribe.png",
        "tag": "DAILY AI BREAKTHROUGHS",
        "title": "SUBSCRIBE TO\nLIDO AI LAB",
        "sub": "@LIDOAILAB • AUTONOMOUS AI FACTORY",
        "highlight": "STAY AHEAD OF FRONTIER INTELLIGENCE",
        "bg_color": (8, 14, 28),
        "accent": (255, 60, 90)
    }
]

for c in cards:
    img = Image.new("RGB", (W, H), color=c["bg_color"])
    draw = ImageDraw.Draw(img)

    # Grid background lines
    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(30, 45, 75, 40), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(30, 45, 75, 40), width=1)

    # Header Badge
    draw.rounded_rectangle([100, 250, W - 100, 340], radius=20, fill=(20, 35, 70), outline=c["accent"], width=3)
    font_tag = get_font(38)
    draw.text((W / 2, 295), c["tag"], font=font_tag, fill=c["accent"], anchor="mm")

    # Center Title
    font_title = get_font(72)
    draw.multiline_text((W / 2, 850), c["title"], font=font_title, fill=(255, 255, 255), anchor="mm", align="center", spacing=25)

    # Subtitle
    font_sub = get_font(38)
    draw.text((W / 2, 1050), c["sub"], font=font_sub, fill=(180, 205, 240), anchor="mm")

    # Highlight Card
    draw.rounded_rectangle([80, 1350, W - 80, 1500], radius=24, fill=(15, 25, 50), outline=c["accent"], width=4)
    font_hl = get_font(36)
    draw.text((W / 2, 1425), c["highlight"], font=font_hl, fill=(255, 255, 255), anchor="mm")

    out_p = os.path.join(OUT_DIR, c["file"])
    img.save(out_p, "PNG")
    print(f"Rendered: {out_p}")

print("All 5 graphics cards rendered successfully!")
