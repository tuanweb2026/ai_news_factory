#!/usr/bin/env python3
import os
import subprocess

TEXT = (
    "Why is Google DeepMind hiring nuclear engineers? "
    "Because frontier AI has officially outgrown the global power grid! "
    "Next generation AI supercomputers require gigawatts of continuous, zero-carbon electricity 24 hours a day. "
    "DeepMind is pairing small modular reactors directly with TPU campuses, unlocking unconstrained scaling laws! "
    "The future of artificial intelligence belongs to clean atomic energy. "
    "Subscribe to Lido AI Lab for daily frontier AI breakthroughs!"
)

OUT_DIR = "data/rendered/deepmind-nuclear-powered-ai-datacenters-2026/audio/voice"
os.makedirs(OUT_DIR, exist_ok=True)
AIFF_FILE = os.path.join(OUT_DIR, "temp_voice.aiff")
OUT_FILE = os.path.join(OUT_DIR, "voice_master.wav")

print("Synthesizing voice using macOS Ava (Enhanced Voice)...")
subprocess.run(["say", "-v", "Ava", "-r", "195", TEXT, "-o", AIFF_FILE], check=True)

subprocess.run([
    "ffmpeg", "-y", "-i", AIFF_FILE,
    "-acodec", "pcm_s16le", "-ar", "48000", "-ac", "2",
    OUT_FILE
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

if os.path.exists(AIFF_FILE):
    os.remove(AIFF_FILE)

print(f"Master voice generated at {OUT_FILE}")
