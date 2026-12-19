#!/usr/bin/env python3
"""Publish verified Neel Nanda Short to YouTube @lidoailab (UCcegmQUbGsoFqRlQa_ULy7g) after 14-gate QA pass."""

from __future__ import annotations

import json
import ssl
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.publisher import AutonomousPublisher

STORY_ID = "neel-nanda-resigns-deepmind-ai-chernobyl-warning-2026"
EXPECTED_CHANNEL_ID = "UCcegmQUbGsoFqRlQa_ULy7g"


def verify_target_channel(pub: AutonomousPublisher) -> str:
    token = pub.refresh_access_token()
    ctx = ssl._create_unverified_context()
    req = urllib.request.Request(
        "https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true",
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req, context=ctx, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    ch = data["items"][0]
    if ch["id"] != EXPECTED_CHANNEL_ID:
        raise RuntimeError(f"Channel guard blocked: expected {EXPECTED_CHANNEL_ID}, got {ch['id']}")
    return ch["snippet"]["title"]


def main() -> None:
    video_path = ROOT / "data" / "rendered" / STORY_ID / "video" / "NEEL_SHORT.mp4"
    metadata_path = ROOT / "data" / "publishing" / STORY_ID / f"METADATA_{STORY_ID}.json"
    qa_report_path = ROOT / "data" / "qa" / f"QA_REPORT_{STORY_ID}.json"
    job_id = f"job-{datetime.now().strftime('%Y%m%d-%H%M')}-nanda"

    pub = AutonomousPublisher(root_dir=ROOT)
    ch_title = verify_target_channel(pub)
    print(f"Channel Guard verified: {ch_title} ({EXPECTED_CHANNEL_ID})")

    report = pub.publish_scheduled_job(
        story_id=STORY_ID,
        job_id=job_id,
        video_path=video_path,
        metadata_path=metadata_path,
        qa_report_path=qa_report_path,
    )

    out_report = ROOT / "data" / "publishing" / STORY_ID / "PUBLISHED_REPORT.json"
    out_report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if report.get("result") != "PUBLISHED":
        sys.exit(2)


if __name__ == "__main__":
    main()
