#!/usr/bin/env python3
"""Read-only health check of every adapter. Writes ACCESS-STATUS.md.
Labels and HTTP evidence only, never secret values. 429 stops that provider
(each adapter is one provider account, checked once)."""
import json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adapters import build_registry, redact

def main():
    reg = build_registry()
    rows = []
    for name in sorted(reg):
        try:
            r = reg[name].health_check()
        except Exception as e:
            r = {"platform": name, "account": reg[name].account, "status": None,
                 "verdict": "unverified", "evidence": f"health check raised {type(e).__name__}"}
        r["evidence"] = redact(r["evidence"])
        rows.append(r)
        print(f"{r['platform']:32} {str(r['status']):>5} {r['verdict']:11} {r['account']}")
    checked = datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M %Z")
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    lines = ["# Muse AI Poster: Access Status", "",
             f"Last checked: {checked}. Read-only identity checks only. Nothing was posted.",
             "Labels and HTTP evidence only, no secret values. One 403 is not proof of a dead token.",
             "", f"Counts: {json.dumps(counts, sort_keys=True)} of {len(rows)} accesses.", "",
             "| Platform | Account label | HTTP | Verdict | Evidence |",
             "|---|---|---|---|---|"]
    for r in rows:
        ev = r["evidence"].replace("|", "/")
        lines.append(f"| {r['platform']} | {r['account']} | {r['status']} | {r['verdict']} | {ev} |")
    lines += ["", "Not poster platforms, excluded: cloudflare-cli, supabase, whop-oauth (deploy auth),",
              "fed-xiv-wiki (password only), gitgoon (Anubis-gated for scripts, browser only),",
              "muse-approval, museai-social-worker-secret, git-fed-permanent-worker (infra secrets).",
              "Threads/Instagram/Facebook: no local config, connector-only, not in engine yet."]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ACCESS-STATUS.md")
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", out, counts)

if __name__ == "__main__":
    main()
