#!/usr/bin/env python3
"""Render 1080x1920 @ 30fps H.264 vertical Short via Playwright Chrome + FFmpeg."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
STORY_ID = "neel-nanda-resigns-deepmind-ai-chernobyl-warning-2026"
MANIFEST_PATH = ROOT / "data" / "rendered" / STORY_ID / "audio" / "voice" / "audio_manifest.json"
TEMPLATE_PATH = ROOT / "scripts" / "nanda_template.html"
VIDEO_DIR = ROOT / "data" / "rendered" / STORY_ID / "video"
FINAL_MP4 = VIDEO_DIR / "NEEL_SHORT.mp4"
FINAL_ALIAS = VIDEO_DIR / "final.mp4"
QA_FRAMES_DIR = ROOT / "data" / "rendered" / STORY_ID / "qa_frames"

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTH = 1080
HEIGHT = 1920
FPS = 30


def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    total_dur = float(manifest["total_duration"])
    total_frames = int(round(total_dur * FPS))
    master_wav = Path(manifest["master_wav"])

    VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    QA_FRAMES_DIR.mkdir(parents=True, exist_ok=True)

    html = TEMPLATE_PATH.read_text(encoding="utf-8")
    inject = f"<script>window.__MANIFEST__ = {json.dumps(manifest, ensure_ascii=False)};</script>"
    compiled_html = html.replace("<script>\nconst MANIFEST", inject + "\n<script>\nconst MANIFEST")
    compiled_path = VIDEO_DIR / "compiled_short.html"
    compiled_path.write_text(compiled_html, encoding="utf-8")

    qa_targets: dict[int, str] = {}
    for i, st in enumerate(manifest["shot_timings"], 1):
        mid_t = st["start"] + st["duration"] * 0.55
        qa_targets[int(round(mid_t * FPS))] = f"shot_{i:02d}_{st['shot_id']}.jpg"

    ffmpeg_cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "image2pipe",
        "-framerate", str(FPS),
        "-vcodec", "mjpeg",
        "-i", "-",
        "-i", str(master_wav),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-vf", "scale=in_range=full:out_range=tv,format=yuv420p",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-color_range", "tv",
        "-colorspace", "bt709",
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-r", str(FPS),
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(FINAL_MP4),
    ]

    print(f"[Render] Launching Chrome -> {total_frames} frames ({total_dur:.2f}s @ {FPS}fps)...")
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_BIN,
            headless=True,
            args=["--no-sandbox", "--disable-dev-shm-usage", "--font-render-hinting=none"],
        )
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=1)
        page.goto(compiled_path.as_uri(), wait_until="load")
        page.wait_for_timeout(300)

        for idx in range(total_frames):
            t = idx / FPS
            page.evaluate(f"window.renderAt({t:.4f})")
            jpg = page.screenshot(type="jpeg", quality=92, animations="disabled")
            proc.stdin.write(jpg)
            if idx in qa_targets:
                (QA_FRAMES_DIR / qa_targets[idx]).write_bytes(jpg)
            if idx % 150 == 0 or idx == total_frames - 1:
                print(f"[Render] Frame {idx+1}/{total_frames} ({(idx+1)/total_frames*100:.0f}%)")

        browser.close()

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"FFmpeg exited with code {rc}")

    shutil.copy2(FINAL_MP4, FINAL_ALIAS)
    print(f"[Render] Rendered: {FINAL_MP4} ({FINAL_MP4.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
