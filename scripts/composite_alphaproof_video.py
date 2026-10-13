#!/usr/bin/env python3
import os
import subprocess

story_id = "deepmind-alphaproof-nexus-peer-reviewed-math-2026"
video_dir = f"data/rendered/{story_id}/video"
os.makedirs(video_dir, exist_ok=True)
final_mp4 = f"{video_dir}/DEEPMIND_SHORT.mp4"
audio_wav = f"data/rendered/{story_id}/audio/voice/voice_master.wav"

# Visual cards
c1 = "data/visuals/production_assets_alphaproof/card1_hook.png"
c2 = "data/visuals/production_assets_alphaproof/card2_lean.png"
c3 = "data/visuals/production_assets_alphaproof/card3_breakthrough.png"
c4 = "data/visuals/production_assets_alphaproof/card4_impact.png"
c5 = "data/visuals/production_assets_alphaproof/card5_subscribe.png"

# Filter complex for 30s video with 5 segments (each 6s)
filter_complex = (
    "[0:v]loop=loop=180:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v0];"
    "[1:v]loop=loop=180:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v1];"
    "[2:v]loop=loop=180:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v2];"
    "[3:v]loop=loop=180:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v3];"
    "[4:v]loop=loop=180:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v4];"
    "[v0][v1][v2][v3][v4]concat=n=5:v=1:a=0[outv]"
)

cmd = [
    "ffmpeg", "-y",
    "-r", "30", "-i", c1,
    "-r", "30", "-i", c2,
    "-r", "30", "-i", c3,
    "-r", "30", "-i", c4,
    "-r", "30", "-i", c5,
    "-i", audio_wav,
    "-filter_complex", filter_complex,
    "-map", "[outv]",
    "-map", "5:a",
    "-c:v", "libx264",
    "-preset", "fast",
    "-pix_fmt", "yuv420p",
    "-r", "30",
    "-c:a", "aac",
    "-b:a", "192k",
    "-t", "30.0",
    final_mp4
]

print("Compositing 30.0s 1080x1920 vertical video...")
subprocess.run(cmd, check=True)
print(f"Video created successfully at {final_mp4}!")
