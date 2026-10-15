#!/usr/bin/env python3
import os
import subprocess

TEXT = (
    "Are autonomous AI agents becoming too dangerous to deploy? "
    "Google DeepMind CEO Demis Hassabis just issued a major warning: recent AI cyber incidents are early warning shots! "
    "As agents gain direct terminal and API access, unverified actions pose catastrophic risks. "
    "DeepMind urges developers to enforce cryptographic sandboxing and hardware guardrails immediately! "
    "Autonomous AI requires impenetrable security. "
    "Subscribe to Lido AI Lab for daily frontier AI intelligence!"
)

OUT_DIR = "data/rendered/deepmind-demis-hassabis-ai-hacks-early-warning-2026/audio/voice"
os.makedirs(OUT_DIR, exist_ok=True)
AIFF_FILE = os.path.join(OUT_DIR, "temp_voice.aiff")
OUT_FILE = os.path.join(OUT_DIR, "voice_master.wav")

print("Synthesizing voice using macOS Ava (Enhanced Voice)...")
# rate: 195 words per minute for punchy news pacing
subprocess.run(["say", "-v", "Ava", "-r", "195", TEXT, "-o", AIFF_FILE], check=True)

# convert to studio standard 48kHz 16-bit stereo WAV
subprocess.run([
    "ffmpeg", "-y", "-i", AIFF_FILE,
    "-acodec", "pcm_s16le", "-ar", "48000", "-ac", "2",
    OUT_FILE
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

if os.path.exists(AIFF_FILE):
    os.remove(AIFF_FILE)

print(f"Master voice generated at {OUT_FILE}")
