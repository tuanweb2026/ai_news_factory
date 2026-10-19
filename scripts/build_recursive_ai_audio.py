#!/usr/bin/env python3
import asyncio
import os
import edge_tts

VOICE = "en-US-AndrewNeural"
RATE = "+4%"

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
MP3_FILE = os.path.join(OUT_DIR, "voice_master.mp3")
OUT_FILE = os.path.join(OUT_DIR, "voice_master.wav")
SRT_FILE = os.path.join(OUT_DIR, "en.srt")

async def main():
    print(f"Synthesizing voice using {VOICE} ({RATE} rate, Natural American Tech Voice)...")
    communicate = edge_tts.Communicate(TEXT, VOICE, rate=RATE)
    submaker = edge_tts.SubMaker()
    
    with open(MP3_FILE, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                submaker.feed(chunk)
                
    # Convert to 48kHz 16-bit stereo WAV broadcast standard
    os.system(f"ffmpeg -y -i {MP3_FILE} -acodec pcm_s16le -ar 48000 -ac 2 {OUT_FILE} >/dev/null 2>&1")
    with open(SRT_FILE, "w", encoding="utf-8") as f:
        f.write(submaker.get_srt())
        
    print(f"Master voice generated at {OUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())
