#!/usr/bin/env python3
import os
import subprocess

TEXT = (
    "Has artificial intelligence finally started building itself? "
    "Google co-founder Sergey Brin just revealed that Gemini models are now actively designing their own successors! "
    "From generating verified synthetic datasets to debugging low-level TPU kernels, AI is writing the code for next-generation intelligence. "
    "This recursive acceleration eliminates human engineering bottlenecks from the scaling curve! "
    "The recursive takeoff era is here. "
    "Subscribe to Lido AI Lab for daily frontier AI breakthroughs!"
)

OUT_DIR = "data/rendered/sergey-brin-google-ai-builds-next-gen-models-2026/audio/voice"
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
