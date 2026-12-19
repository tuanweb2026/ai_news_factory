#!/usr/bin/env python3
"""Synthesize en-US-AndrewNeural (+4%) studio voice with WordBoundary timestamps & -16 LUFS mastering."""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import subprocess
from pathlib import Path
from typing import Any

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STORY_ID = "neel-nanda-resigns-deepmind-ai-chernobyl-warning-2026"

VOICE = "en-US-AndrewNeural"
RATE = "+4%"
PITCH = "+0Hz"
SAMPLE_RATE = 48000
TARGET_LUFS = -16.0
TRUE_PEAK = -1.5
PAUSE_BETWEEN_SHOTS_S = 0.28


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synth_shot(text: str, mp3_path: Path) -> list[dict[str, Any]]:
    for attempt in range(1, 6):
        try:
            words: list[dict[str, Any]] = []
            comm = edge_tts.Communicate(
                text=text,
                voice=VOICE,
                rate=RATE,
                pitch=PITCH,
                boundary="WordBoundary",
            )
            with open(mp3_path, "wb") as f:
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        f.write(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        start_s = chunk["offset"] / 10_000_000.0
                        dur_s = chunk["duration"] / 10_000_000.0
                        words.append({
                            "text": chunk["text"],
                            "start": round(start_s, 4),
                            "end": round(start_s + dur_s, 4),
                        })
            if mp3_path.exists() and mp3_path.stat().st_size > 1000 and words:
                return words
            raise RuntimeError("Missing audio or WordBoundary events")
        except Exception as exc:
            if attempt == 5:
                raise
            print(f"[Audio] Retry {attempt}/5: {exc}")
            await asyncio.sleep(2.0 * attempt)
    return []


def trim_and_pad_wav(mp3_path: Path, wav_path: Path, pad_after_s: float) -> float:
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(mp3_path),
        "-af", (
            "silenceremove=start_periods=1:start_duration=0:start_threshold=-55dB,"
            f"apad=pad_dur={pad_after_s:.3f}"
        ),
        "-ar", str(SAMPLE_RATE),
        "-ac", "2",
        "-c:a", "pcm_s16le",
        str(wav_path),
    ]
    subprocess.run(cmd, check=True)
    return ffprobe_duration(wav_path)


def generate_ambient_bed(duration_s: float, out_wav: Path) -> None:
    dur = f"{duration_s:.3f}"
    fade_out = max(0.0, duration_s - 1.2)
    expr = (
        "0.08*sin(2*PI*55*t)*(0.75+0.25*sin(2*PI*0.25*t))"
        "+0.045*sin(2*PI*82.41*t)"
        "+0.02*sin(2*PI*164.81*t)*(0.5+0.5*sin(2*PI*1.0*t))"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", f"aevalsrc='{expr}':s={SAMPLE_RATE}:d={dur}:c=stereo",
        "-af", f"lowpass=f=320,afade=t=in:st=0:d=0.6,afade=t=out:st={fade_out:.3f}:d=1.2,volume=0.14",
        "-ar", str(SAMPLE_RATE),
        "-ac", "2",
        "-c:a", "pcm_s16le",
        str(out_wav),
    ]
    subprocess.run(cmd, check=True)


def build_caption_chunks(words: list[dict[str, Any]], max_words: int = 4) -> list[dict[str, Any]]:
    chunks: list[dict[str, Any]] = []
    cur: list[dict[str, Any]] = []
    for w in words:
        if cur:
            gap = w["start"] - cur[-1]["end"]
            scene_changed = w["shot_id"] != cur[-1]["shot_id"]
            if scene_changed or gap > 0.22 or len(cur) >= max_words:
                chunks.append({
                    "start": cur[0]["start"],
                    "end": cur[-1]["end"],
                    "shot_id": cur[0]["shot_id"],
                    "words": cur,
                })
                cur = []
        cur.append(w)
    if cur:
        chunks.append({
            "start": cur[0]["start"],
            "end": cur[-1]["end"],
            "shot_id": cur[0]["shot_id"],
            "words": cur,
        })
    return chunks


def format_srt_ts(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h = ms // 3_600_000
    m = (ms % 3_600_000) // 60_000
    s = (ms % 60_000) // 1000
    r = ms % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{r:03d}"


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--story-id", default=DEFAULT_STORY_ID)
    args = ap.parse_args()
    story_id = args.story_id
    script_path = ROOT / "data" / "scripts" / f"SCRIPT_{story_id}.json"
    out_dir = ROOT / "data" / "rendered" / story_id / "audio" / "voice"

    out_dir.mkdir(parents=True, exist_ok=True)
    script = json.loads(script_path.read_text(encoding="utf-8"))
    shots = script["shots"]

    shot_timings: list[dict[str, Any]] = []
    all_words: list[dict[str, Any]] = []
    concat_wavs: list[Path] = []
    cursor = 0.0
    total_script_words = 0

    for idx, shot in enumerate(shots):
        sid = shot["shot_id"]
        text = shot["voice"].strip()
        total_script_words += len(re.findall(r"[A-Za-z0-9'-]+", text))

        raw_mp3 = out_dir / f"{idx:02d}_{sid}.mp3"
        pad_wav = out_dir / f"{idx:02d}_{sid}.wav"
        words = await synth_shot(text, raw_mp3)
        pad_s = 0.75 if idx == len(shots) - 1 else PAUSE_BETWEEN_SHOTS_S
        dur = trim_and_pad_wav(raw_mp3, pad_wav, pad_s)
        concat_wavs.append(pad_wav)

        for w in words:
            all_words.append({
                "text": w["text"],
                "start": round(cursor + w["start"], 4),
                "end": round(cursor + w["end"], 4),
                "shot_id": sid,
            })

        shot_timings.append({
            "shot_id": sid,
            "purpose": shot["purpose"],
            "on_screen_text": shot["on_screen_text"],
            "source_cue": shot.get("source_cue", ""),
            "voice_text": text,
            "start": round(cursor, 4),
            "end": round(cursor + dur, 4),
            "duration": round(dur, 4),
        })
        cursor += dur
        print(f"[Audio] {sid}: {dur:.2f}s ({len(words)} words synced)")

    concat_list = out_dir / "concat.txt"
    concat_list.write_text("".join(f"file '{p}'\n" for p in concat_wavs), encoding="utf-8")
    voice_raw_wav = out_dir / "voice_raw.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le",
            str(voice_raw_wav),
        ],
        check=True,
    )

    total_dur = ffprobe_duration(voice_raw_wav)
    bed_wav = out_dir / "ambient_bed.wav"
    generate_ambient_bed(total_dur, bed_wav)

    mixed_wav = out_dir / "voice_mixed.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(voice_raw_wav),
            "-i", str(bed_wav),
            "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:weights=1 0.30[m]",
            "-map", "[m]",
            "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le",
            str(mixed_wav),
        ],
        check=True,
    )

    master_wav = out_dir / "voice_master.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(mixed_wav),
            "-af", f"loudnorm=I={TARGET_LUFS}:TP={TRUE_PEAK}:LRA=7",
            "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le",
            str(master_wav),
        ],
        check=True,
    )

    lufs_probe = subprocess.run(
        ["ffmpeg", "-i", str(master_wav), "-af", "ebur128=framelog=verbose", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    lufs_matches = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", lufs_probe.stderr)
    measured_lufs = float(lufs_matches[-1]) if lufs_matches else -16.0

    chunks = build_caption_chunks(all_words, max_words=4)
    srt_lines = []
    for i, ch in enumerate(chunks, 1):
        txt = " ".join(w["text"] for w in ch["words"])
        srt_lines.append(f"{i}\n{format_srt_ts(ch['start'])} --> {format_srt_ts(ch['end'])}\n{txt}\n")
    srt_path = out_dir / "en.srt"
    srt_path.write_text("\n".join(srt_lines), encoding="utf-8")

    manifest = {
        "story_id": story_id,
        "voice": VOICE,
        "rate": RATE,
        "pitch": PITCH,
        "sample_rate": SAMPLE_RATE,
        "channels": 2,
        "measured_lufs": measured_lufs,
        "total_duration": round(ffprobe_duration(master_wav), 4),
        "total_words_script": total_script_words,
        "total_words_synced": len(all_words),
        "sync_ratio": round(len(all_words) / max(1, total_script_words), 4),
        "master_wav": str(master_wav),
        "srt_path": str(srt_path),
        "shot_timings": shot_timings,
        "caption_chunks": chunks,
    }
    manifest_path = out_dir / "audio_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[Audio] Master WAV ready: {master_wav} ({manifest['total_duration']:.2f}s, {measured_lufs:.1f} LUFS, sync={manifest['sync_ratio']*100:.1f}%)")


if __name__ == "__main__":
    asyncio.run(main())
