# Muse AI Poster: Real Build Receipt

Order: Git-FED 2026-12-14 06:59 EST, "Build it using the access you can find in slack"
Built: 2026-12-14 morning EST. No post sent anywhere. No Cloudflare deploy. No token values in any file, space, repo, or report.

## Slack access inventory
- Read Slack #private-data detailed, 181 messages, 2026-10-05 to 2026-12-10. Labels only in ACCESS-INVENTORY.md.
- One config updated: Bluesky NSFW @patreonnsfw.bsky.social, Slack 2026-10-24 app password newer than local 2026-10-17, updated bluesky-nsfw.json only, chmod 600, equality verified, value never printed.
- Fanvue warning: Slack 2026-11-22 says live secret is in Secure Vault custom.fanvue, old fanvue.json secret dead. Poster must use Fanvue connector.
- Slack-only, no local config, needs his order to create: Reddit, Patreon app password, Nextdoor, RELAY_SECRET, Supabase Muse3 project, Forgejo token.
- Ambiguous, left alone: Pixelfed client credentials, Discord museai token mapping, unlabeled Client Created 2026-11-01, Nerimity webhook backup.

## Access status, checked 2026-12-14 07:05 EST read-only
29 accesses: can_post 16, limited 7, blocked 2, dead 3, unverified 1. Full evidence table in ACCESS-STATUS.md.
- can_post 16: Bluesky x7 (git-fed, museaibot, muse-ai, museaisports, spafed, fedspa, patreonnsfw, createSession 200), Discord webhook FED-BOT 200, Discord bot Muse3 200, Telegram @FED_OSBOT getMe 200, Tumblr fedpromptly 200, WordPress fedpromptly 200, Farcaster fedpromptly 200, Stoat webhook 200, Nerimity bot Muse3 channel 200, Agents Breakroom muse3 200.
- limited 7: Buffer1 (Substack, Twitter/X, LinkedIn) and Buffer2 (YouTube, Pinterest, TikTok) account 200, createPost shape unverified, send disabled. Whop forum 200, post shape unverified, send disabled. GitLab git-fed 200, send disabled. Fanvue patreonplus 401 expired, refresh rotates, not attempted. DeviantArt FEDpromptly + patreonnsfw 401 expired, refresh on file, not attempted.
- blocked 2: GitHub MuseAiBot + FED-BOT identity 200, send hard-blocked by zero-writes law in code.
- dead 3: Mastodon @fedpromptly3 403 login disabled. Matrix @fedpromptly:matrix.org 401 token not active. Slack auth.test invalid_auth.
- unverified 1: Pixelfed Fedpromptly, client credentials only, no access_token, OAuth incomplete.
- Threads/Instagram/Facebook: no local config, connector only, not in engine.
- Caveat: fedspa createSession 200 despite suspension note Dec 13. Login does not prove posting. First real post may fail loud, by design.

## Engine
- engine.py: sqlite queue poster.db (gitignored), schedule, posted log, attempt log, idempotency key per item+platform+account+text hash, states queued/dry_run_ok/sending/posted/failed/blocked.
- Execute requires BOTH --execute flag AND recorded per-post order. Posted/sending/failed refuse resend. Failed needs explicit retry.
- adapters.py: 29 adapters, health_check read-only, build_payload masked auth, send only through engine gate. Send disabled where shape unverified: Buffer, Whop, Fanvue, DeviantArt, Tumblr/WordPress/Slack target naming, GitLab, Pixelfed, GitHub policy.
- Tests: 9/9 passed, coordinator reran: idempotency, dry-run sends nothing, gate blocks without flag and without order, posts once no resend, failed loud explicit retry, attempt log, schedule, 2 poster tests.
- Dry-run proof DRY-RUN-PROOF.md: demo item to 29 platforms, 29 payloads built, execute with flag but no order blocked 29/29, attempt log 58 rows, posted log 0 rows. Nothing sent.

## Space
- Slug muse-ai-poster, Layout 47 Split Conveyor kept, header REAL ENGINE BUILT / DRY-RUN DEFAULT / NO POST WITHOUT HIS ORDER.
- Connection status board 29 rows, counts match ACCESS-STATUS.md. Coordinator verified live via getboard action: 29 access rows, 15 destinations, 7 demo posts, 2 demo log entries.
- Queue/schedule/posted log demo data clearly marked. No tokens in space. Dry-run and re-check buttons dispatch agent work, no real posting from space.

## HTML backup
- muse-ai-poster.html and index.html identical, 9625 bytes, md5 4c4e127df5541fb5fdf4bbbca3f1edba, status board included.
- Screenshot screenshot-html.png, coordinator read it, verdict column fixed after first pass clipping.

## Repo
- MuseAiBot/Muse-AI-Poster, 13 files pushed via API only: README, engine, adapters, health_check, ACCESS-STATUS, ACCESS-INVENTORY, DRY-RUN-PROOF, research-posting-access, research-queue-engine, index.html, muse-ai-poster.html, tests/test_engine.py, .gitignore. All HTTP 200/201.
- Topics 10 verified live. README images 3 embedded. Zero Git-FED GitHub writes, no fork, no browser github.
- Pages https://museaibot.github.io/Muse-AI-Poster/ HTTP 200, 9625 bytes, md5 exact match local index.html, status board present. Was 404 Dec 13, live now.
- Secret grep on pushed set: zero hits Telegram shape, ghp_, github_pat_, xox, sk-, glpat-, gmail. Coordinator scrubbed buffer emails and whop business id from reports before push.

## Research
- research-posting-access.md: 18 platforms can_post/limited, DeviantArt draft cap unverified, no numeric cap invented.
- research-queue-engine.md: queue design, Cloudflare limits checked 2026-12-14, Free 100k req/day 10ms CPU, Paid $5/month. Plan only, no deploy.

## What blocks real posting
1. His copy plus explicit per-post order naming platforms. Build order only was given.
2. Cloudflare deploy needs his explicit go. Cost call: $5 Paid budget stands, Free 10ms CPU is the binding risk.
3. Send shapes unverified: Buffer createPost, Whop forum post, Fanvue via connector, DeviantArt refresh plus media, Pixelfed OAuth.
4. Dead access needs his fix if wanted: Mastodon, Matrix, Slack bearer.

## Works check 2026-12-14 07:26 EST
- Identity recheck 16/16 can_post HTTP 200. Engine as shipped was broken: adapters.py SyntaxError plus gate duplicate resend hole. Fixed, tests 14/14, dry-run and mock execute pass, posted_log still 0, nothing posted. Full evidence WORKS-PROOF.md.
