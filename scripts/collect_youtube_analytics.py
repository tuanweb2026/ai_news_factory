#!/usr/bin/env python3
"""Collect YouTube channel & recent Shorts analytics for @LidoAILab ($1,000/mo revenue tracker)."""

from __future__ import annotations

import json
import ssl
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.publisher import AutonomousPublisher, EXPECTED_CHANNEL_ID


def api_get(url: str, token: str) -> dict[str, Any]:
    ctx = ssl._create_unverified_context()
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, context=ctx, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))


def main() -> None:
    pub = AutonomousPublisher(root_dir=ROOT)
    token = pub.refresh_access_token()

    out_dir = ROOT / "data" / "analytics"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "channel_snapshot.json"

    try:
        ch_data = api_get(
            f"https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&id={EXPECTED_CHANNEL_ID}",
            token,
        )
        ch = ch_data["items"][0]
        stats = ch.get("statistics", {})

        # Collect published video IDs from both factory & v2 ledgers
        vids: list[str] = []
        for p in sorted((ROOT / "data" / "publishing").glob("**/YOUTUBE_PUBLISHED_RECORD.json")):
            try:
                vid = json.loads(p.read_text(encoding="utf-8")).get("video_id")
                if vid and vid not in vids:
                    vids.append(vid)
            except Exception:
                continue
        v2_ledger = Path("/Users/abc/.gemini/antigravity/scratch/lido_ai_lab_v2/published_v2.json")
        if v2_ledger.exists():
            for item in json.loads(v2_ledger.read_text(encoding="utf-8")):
                vid = item.get("video_id")
                if vid and vid not in vids:
                    vids.append(vid)

        videos_report: list[dict[str, Any]] = []
        for i in range(0, len(vids), 45):
            chunk = ",".join(vids[i : i + 45])
            vdata = api_get(
                f"https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,status&id={chunk}",
                token,
            )
            for item in vdata.get("items", []):
                vst = item.get("statistics", {})
                videos_report.append({
                    "video_id": item["id"],
                    "title": item["snippet"]["title"],
                    "published_at": item["snippet"]["publishedAt"],
                    "privacy": item["status"].get("privacyStatus"),
                    "views": int(vst.get("viewCount", 0)),
                    "likes": int(vst.get("likeCount", 0)),
                    "comments": int(vst.get("commentCount", 0)),
                    "has_flowbench_footer": "flowbench-ai-lab.vercel.app" in item["snippet"].get("description", ""),
                })

        videos_report.sort(key=lambda x: x["views"], reverse=True)
        snapshot = {
            "collected_at": datetime.now(timezone.utc).isoformat(),
            "channel_id": EXPECTED_CHANNEL_ID,
            "channel_title": ch["snippet"]["title"],
            "subscribers": int(stats.get("subscriberCount", 0)),
            "total_views": int(stats.get("viewCount", 0)),
            "video_count": int(stats.get("videoCount", 0)),
            "tracked_videos_count": len(videos_report),
            "top_videos": videos_report[:15],
            "missing_flowbench_footer": [v["video_id"] for v in videos_report if not v["has_flowbench_footer"]],
        }
        out_path.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
        print(f"Analytics snapshot saved -> {out_path}")
        print(f"Channel: {snapshot['channel_title']} | Subs: {snapshot['subscribers']} | Total Views: {snapshot['total_views']} | Tracked: {snapshot['tracked_videos_count']}")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        print(f"[Analytics] YouTube API HTTP {e.code}: {body[:240]}")
        sys.exit(1)


if __name__ == "__main__":
    main()
