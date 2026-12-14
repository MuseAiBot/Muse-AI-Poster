#!/usr/bin/env python3
"""Muse AI Poster demo queue logic. No real posting, no tokens."""
import json

PLATFORMS = [
    {"name": "Bluesky", "capability": "can_post", "verified": True},
    {"name": "Discord", "capability": "can_post", "verified": True},
    {"name": "Telegram", "capability": "can_post", "verified": True},
    {"name": "Threads", "capability": "limited", "verified": False},
    {"name": "Instagram", "capability": "limited", "verified": False},
    {"name": "Facebook", "capability": "limited", "verified": False},
    {"name": "Fanvue", "capability": "limited", "verified": False},
    {"name": "DeviantArt", "capability": "limited", "verified": False},
]

def demo_queue():
    return [
        {"id": 1, "text": "DEMO next post out", "platforms": ["Bluesky", "Discord"], "status": "queued"},
        {"id": 2, "text": "DEMO draft in holding bay", "platforms": ["Threads"], "status": "draft"},
    ]

def move_to_top(queue, item_id):
    item = next(q for q in queue if q["id"] == item_id)
    return [item] + [q for q in queue if q["id"] != item_id]

if __name__ == "__main__":
    print(json.dumps({"platforms": PLATFORMS, "queue": demo_queue(), "demo": True}, indent=2))
