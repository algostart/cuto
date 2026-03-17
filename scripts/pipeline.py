"""Pipeline runner — generates handoff records between pipelines.

Usage:
  python scripts/pipeline.py list
  python scripts/pipeline.py create-p1 <slug> <title> <keyword> <programs> <path>
  python scripts/pipeline.py create-p2 <source_slug> <platform> <count> <utm> <dates>
  python scripts/pipeline.py create-p4 <action> <target> <reason> <priority> <pipeline>
  python scripts/pipeline.py pending <p1|p2|p4>
  python scripts/pipeline.py complete <filename>
"""
import json
import sys
from datetime import date
from pathlib import Path

HANDOFFS = Path(__file__).parent.parent / "output" / "handoffs"


def create_p1_handoff(slug, title, keyword, programs, path):
    """P1->P2: Content published, ready for distribution."""
    record = {
        "pipeline": "P1->P2",
        "slug": slug,
        "title": title,
        "target_keyword": keyword,
        "programs": programs if isinstance(programs, list) else programs.split(","),
        "path": path,
        "published": str(date.today()),
        "status": "ready_for_distribution"
    }
    dest = HANDOFFS / f"p1-{slug}.json"
    dest.write_text(json.dumps(record, indent=2))
    return dest


def create_p2_handoff(source_slug, platform, posts_count, utm_campaign, dates):
    """P2->P4: Social posts scheduled, ready for tracking."""
    record = {
        "pipeline": "P2->P4",
        "source_slug": source_slug,
        "platform": platform,
        "posts_count": posts_count,
        "utm_campaign": utm_campaign,
        "scheduled_dates": dates if isinstance(dates, list) else dates.split(","),
        "status": "scheduled"
    }
    dest = HANDOFFS / f"p2-{source_slug}-{platform}.json"
    dest.write_text(json.dumps(record, indent=2))
    return dest


def create_p4_action(action, target, reason, priority, pipeline):
    """P4->P1/P3/P5: Analytics insight, action required."""
    record = {
        "pipeline": f"P4->{pipeline}",
        "action": action,
        "target": target,
        "reason": reason,
        "priority": priority,
        "assigned_pipeline": pipeline,
        "created": str(date.today()),
        "status": "pending"
    }
    dest = HANDOFFS / f"p4-{action}-{target}.json"
    dest.write_text(json.dumps(record, indent=2))
    return dest


def get_pending_handoffs(pipeline_prefix):
    results = []
    for f in sorted(HANDOFFS.glob(f"{pipeline_prefix}-*.json")):
        data = json.loads(f.read_text())
        if data.get("status") not in ("completed", "done"):
            results.append((f, data))
    return results


def mark_complete(filename):
    f = HANDOFFS / filename
    if not f.exists():
        print(f"Not found: {filename}")
        return
    data = json.loads(f.read_text())
    data["status"] = "completed"
    f.write_text(json.dumps(data, indent=2))
    print(f"Marked complete: {filename}")


def main():
    HANDOFFS.mkdir(parents=True, exist_ok=True)

    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "list":
        files = sorted(HANDOFFS.glob("*.json"))
        if not files:
            print("No handoffs yet.")
        for f in files:
            data = json.loads(f.read_text())
            print(f"  {f.name}: {data.get('pipeline')} | {data.get('status')} | {data.get('slug', data.get('target', ''))}")

    elif cmd == "create-p1" and len(sys.argv) >= 7:
        dest = create_p1_handoff(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
        print(f"Created: {dest.name}")

    elif cmd == "create-p2" and len(sys.argv) >= 7:
        dest = create_p2_handoff(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6])
        print(f"Created: {dest.name}")

    elif cmd == "create-p4" and len(sys.argv) >= 7:
        dest = create_p4_action(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
        print(f"Created: {dest.name}")

    elif cmd == "pending" and len(sys.argv) >= 3:
        results = get_pending_handoffs(sys.argv[2])
        if not results:
            print(f"No pending {sys.argv[2]} handoffs.")
        for f, data in results:
            print(f"  {f.name}: {data.get('slug', data.get('target', ''))}")

    elif cmd == "complete" and len(sys.argv) >= 3:
        mark_complete(sys.argv[2])

    else:
        print(f"Unknown command or missing args: {cmd}")
        print(__doc__)


if __name__ == "__main__":
    main()
