#!/usr/bin/env python3
import os
import subprocess

story_id = "uk-100m-ai-biosecurity-lab-openai-anthropic-2026"
video_dir = f"data/rendered/{story_id}/video"
os.makedirs(video_dir, exist_ok=True)
final_mp4 = f"{video_dir}/BIOSECURITY_SHORT.mp4"
audio_wav = f"data/rendered/{story_id}/audio/voice/voice_master.wav"

c1 = "data/visuals/production_assets_biosecurity/card1_hook.png"
c2 = "data/visuals/production_assets_biosecurity/card2_partners.png"
c3 = "data/visuals/production_assets_biosecurity/card3_dna_screening.png"
c4 = "data/visuals/production_assets_biosecurity/card4_impact.png"
c5 = "data/visuals/production_assets_biosecurity/card5_subscribe.png"

# Audio is 28.10s. 5 cards -> 5.7s each (171 frames at 30fps = 5.7s * 5 = 28.5s)
filter_complex = (
    "[0:v]loop=loop=171:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v0];"
    "[1:v]loop=loop=171:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v1];"
    "[2:v]loop=loop=171:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v2];"
    "[3:v]loop=loop=171:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v3];"
    "[4:v]loop=loop=171:size=1:start=0,setpts=PTS-STARTPTS,scale=1080:1920[v4];"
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
    "-t", "28.5",
    final_mp4
]

print("Compositing 28.5s 1080x1920 vertical video with Andrew Neural voice...")
subprocess.run(cmd, check=True)
print(f"Video created successfully at {final_mp4}!")
