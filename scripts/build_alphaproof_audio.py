#!/usr/bin/env python3
import asyncio
import os
import edge_tts

VOICE = "en-US-AriaNeural"
TEXT = (
    "Can AI prove mathematical theorems with zero errors? "
    "Google DeepMind just unveiled AlphaProof Nexus! "
    "Unlike standard LLMs that generate guesses, Nexus bridges neural intuition with formal Lean kernel logic. "
    "Every step is compiled and peer-reviewed, solving dozens of previously unproven conjectures. "
    "Frontier AI has conquered rigorous mathematics. "
    "Subscribe to Lido AI Lab for daily frontier AI breakthroughs!"
)

OUT_DIR = "data/rendered/deepmind-alphaproof-nexus-peer-reviewed-math-2026/audio/voice"
os.makedirs(OUT_DIR, exist_ok=True)
OUT_FILE = os.path.join(OUT_DIR, "voice_master.wav")
SRT_FILE = os.path.join(OUT_DIR, "en.srt")

async def main():
    print(f"Synthesizing voice using {VOICE} (+25% rate)...")
    communicate = edge_tts.Communicate(TEXT, VOICE, rate="+25%")
    submaker = edge_tts.SubMaker()
    
    mp3_path = OUT_FILE.replace(".wav", ".mp3")
    with open(mp3_path, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                submaker.feed(chunk)
                
    # convert to wav
    os.system(f"ffmpeg -y -i {mp3_path} -acodec pcm_s16le -ar 48000 -ac 2 {OUT_FILE} >/dev/null 2>&1")
    with open(SRT_FILE, "w", encoding="utf-8") as f:
        f.write(submaker.get_srt())
        
    print(f"Master voice generated at {OUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())
