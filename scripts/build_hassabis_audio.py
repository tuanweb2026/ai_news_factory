#!/usr/bin/env python3
import asyncio
import os
import edge_tts

# GIỌNG CHUẨN AMERICAN STUDIO: en-US-AndrewNeural
VOICE = "en-US-AndrewNeural"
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
OUT_FILE = os.path.join(OUT_DIR, "voice_master.wav")
SRT_FILE = os.path.join(OUT_DIR, "en.srt")

async def main():
    print(f"Synthesizing voice using {VOICE} (+4% rate - natural American accent)...")
    communicate = edge_tts.Communicate(TEXT, VOICE, rate="+4%")
    submaker = edge_tts.SubMaker()
    
    mp3_path = OUT_FILE.replace(".wav", ".mp3")
    with open(mp3_path, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                submaker.feed(chunk)
                
    # convert to studio standard 48kHz 16-bit stereo WAV
    os.system(f"ffmpeg -y -i {mp3_path} -acodec pcm_s16le -ar 48000 -ac 2 {OUT_FILE} >/dev/null 2>&1")
    with open(SRT_FILE, "w", encoding="utf-8") as f:
        f.write(submaker.get_srt())
        
    print(f"Master voice generated at {OUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())
