#!/usr/bin/env python3
"""Backfill mandatory FlowBench description footer onto published YouTube Shorts (idempotent)."""

from __future__ import annotations

import json
import ssl
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.publisher import AutonomousPublisher, MANDATORY_FLOWBENCH_FOOTER


def backfill(video_ids: list[str]) -> int:
    pub = AutonomousPublisher(root_dir=ROOT)
    token = pub.refresh_access_token()
    ctx = ssl._create_unverified_context()
    failures = 0

    for vid in video_ids:
        try:
            get_req = urllib.request.Request(
                f"https://www.googleapis.com/youtube/v3/videos?part=snippet&id={vid}",
                headers={"Authorization": f"Bearer {token}"},
            )
            with urllib.request.urlopen(get_req, context=ctx, timeout=15) as r:
                items = json.loads(r.read().decode("utf-8")).get("items", [])
            if not items:
                print(f"[SKIP] {vid}: not found")
                continue
            snip = items[0]["snippet"]
            desc = snip.get("description", "").strip()
            if "https://flowbench-ai-lab.vercel.app/calculator/" in desc:
                print(f"[OK] {vid}: already has FlowBench footer")
                continue
            body = {
                "id": vid,
                "snippet": {
                    "title": snip["title"],
                    "description": f"{desc}\n\n{MANDATORY_FLOWBENCH_FOOTER}",
                    "tags": snip.get("tags", []),
                    "categoryId": snip.get("categoryId", "28"),
                },
            }
            put_req = urllib.request.Request(
                "https://www.googleapis.com/youtube/v3/videos?part=snippet",
                data=json.dumps(body).encode("utf-8"),
                headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
                method="PUT",
            )
            with urllib.request.urlopen(put_req, context=ctx, timeout=15) as r:
                res = json.loads(r.read().decode("utf-8"))
            print(f"[UPDATED] {vid}: description len={len(res['snippet']['description'])}")
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore")
            print(f"[FAIL] {vid}: HTTP {e.code} — {err_body[:240]}")
            failures += 1
    return failures


def main() -> None:
    targets = sys.argv[1:] or ["NQrDd_pYfEk", "c17YX76DFEY"]
    rc = backfill(targets)
    sys.exit(0 if rc == 0 else 1)


if __name__ == "__main__":
    main()
