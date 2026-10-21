#!/usr/bin/env python3
import asyncio
import os
import edge_tts

VOICE = "en-US-AndrewNeural"
RATE = "+4%"

TEXT = (
    "Can a team of AI agents beat an open world video game on their own? "
    "Google DeepMind just proved it! "
    "A swarm of four autonomous agents defeated Minecraft from scratch in twenty-seven hours. "
    "Instead of simple keyboard inputs, the agents wrote two thousand seven hundred eighty-three custom Python programs to automate crafting, combat, and exploration! "
    "Multi-agent autonomous coding is officially rewriting capability. "
    "Subscribe to Lido AI Lab for daily frontier AI breakthroughs!"
)

OUT_DIR = "data/rendered/deepmind-four-agents-beat-minecraft-2783-programs-2026/audio/voice"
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
                
    os.system(f"ffmpeg -y -i {MP3_FILE} -acodec pcm_s16le -ar 48000 -ac 2 {OUT_FILE} >/dev/null 2>&1")
    with open(SRT_FILE, "w", encoding="utf-8") as f:
        f.write(submaker.get_srt())
        
    print(f"Master voice generated at {OUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())
