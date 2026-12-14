# Muse AI Poster

Queue once. Post everywhere the API allows. Real engine built 2026-12-14 from Slack access. Dry-run default. No post without Git-FED copy plus explicit post order.

![Queue conveyor](images/queue-conveyor.png)

![API wall](images/api-wall.png)

![Survival path](images/survival.png)

## What it is
FedPoster brought back simple. Space first to play, HTML backup copy in hand, permanent Cloudflare worker later on his explicit go. Not a terminal app. VM reset kills terminal work and starts square one. Space data survives VM reset. Worker queue survives everything.

## Layout 47: Split Conveyor
Left conveyor is the queue in publish order. Right rail is time slots, empty slots loud. Compose expands inside the conveyor. References: Buffer slots and move to top, Hootsuite gap and processing states, Later media first and feed preview. Mechanics stolen, look is night dispatch board.

## Real engine
engine.py is a sqlite queue with schedule, posted log, attempt log, and an idempotency key per item plus platform plus account plus text hash. adapters.py holds 29 access adapters. Execute requires BOTH the --execute flag AND a recorded per-post order. Posted, sending, and failed targets refuse resend. Failed needs explicit retry. Dry-run proof in DRY-RUN-PROOF.md: 29 payloads built, execute without order blocked 29 of 29, posted log 0 rows, nothing sent.

## Access status
Checked 2026-12-14 07:05 EST, read-only identity checks, labels only in ACCESS-STATUS.md. 29 accesses: can post 16, limited 7, blocked 2 (GitHub zero-writes law in code), dead 3 (Mastodon login disabled, Matrix token inactive, Slack invalid_auth), unverified 1 (Pixelfed OAuth incomplete). Fanvue local secret dead per Slack, use connector. Threads, Instagram, Facebook connector only, no local config.

## Cost
Cloudflare Free $0 if runs stay under 10 ms CPU and 50 subrequests. Paid $5 per month flat at poster volume. Plan in WORKER-PLAN.md. No worker deployed.

## Run demo
Open index.html, or run: python3 engine.py --help and python3 health_check.py

No real posting. No tokens in this repo, space, or HTML, ever.
