# Muse AI Poster: Cloudflare Worker Plan

Status: plan only. No worker deployed. Deploy needs Git-FED explicit go.

## Why
Space first to play. HTML backup in his hands. Permanent Cloudflare worker last, because Cloudflare is the account he trusts with absolute certainty. VM reset kills running work and terminal scripts start square one. Space data survives VM reset. Worker queue survives VM reset, Muse account loss, and GitHub bricking.

## Architecture
- One Worker, one Cron Trigger checking queue every 5 or 15 minutes.
- D1 tables: platforms, drafts, queue_items, posted_log, attempts. Indexed due-time query.
- KV only for small state and locks, not queue truth. D1 is truth.
- Secrets in Worker secrets only, never in space, repo, HTML, or D1 rows.
- Poster adapters per platform, each behind capability flag: can_post, limited, draft_only, manual.
- Idempotency key per queue item plus platform, attempt log before and after send, retry with backoff, failed state loud, never silent resend.
- Admin UI is the same Split Conveyor HTML served by Worker, auth gate before any real posting control.

## Cost estimate (researched 2026-12-13, official Cloudflare pages)
- Free: $0. 5 cron triggers, 10 ms CPU per run, 50 subrequests, KV 100k reads and 1k writes per day, D1 5M rows read and 100k written per day.
- Paid: $5 per month minimum. 1,000 cron triggers, 10M requests and 30M CPU ms included.
- Every 5 min = 8,640 runs per month. Every 15 min = 2,880. Both $0 on Free if each run stays under 10 ms CPU and 50 subrequests. Both $5.00 flat on Paid, zero overage at poster volume.
- Risk is not volume. Multi-platform posting runs with container polling can pass Free CPU and subrequest caps. Budget $5 per month. Interval choice does not change bill.

## Migration space to Cloudflare
1. Export space records: platforms, drafts, schedule, posted log as JSON.
2. Create D1, run schema, import JSON, verify counts match space.
3. Deploy Worker with cron disabled, demo mode on, no secrets.
4. Verify queue check in demo, compare posted log.
5. Add secrets one platform at a time, test one demo destination per platform only on his order.
6. Enable cron. Space becomes mirror, Worker becomes truth. HTML backup stays offline copy.

## What survives VM reset
- Space and its data: survives. Running work dies.
- HTML backup file in his hands: survives everything except losing the file.
- Cloudflare Worker plus D1 plus cron: survives VM reset, runs with no Muse session open.
- Terminal script alone: dies, starts square one. That is why it is not the product.

## API wall per platform
- Bluesky: can post, verified. App password or OAuth.
- Discord: can post, verified. Bot token or webhook.
- Telegram: can post, verified. Bot token, channel admin.
- Threads: limited, unverified. Meta app, App Review, no native scheduling, poster holds queue.
- Instagram: limited, unverified. Professional account only, container then publish, quota conflict 100 vs 50, read live quota.
- Facebook: limited, unverified. Pages only, no personal profiles.
- Fanvue: limited, unverified. OAuth PKCE only, no API keys.
- DeviantArt: limited. Stash submit then publish. No official numeric draft cap found. Sta.sh 2 GB free, up to 100 GB Core. Draft cap unverified.

Core truth: every route is limited to what the website API allows. Muse is the terminal program. Poster value is automation that survives VM reset, inside the API wall.
