# Muse AI Poster: Works Proof

Order: Git-FED 2026-12-14 07:26 EST, "Make sure it works"
Run: 2026-12-14 07:28 to 07:31 EST, 5 workers, 2 independent verifiers, coordinator live recheck.
Nothing posted anywhere. Real poster.db posted_log 0 rows before and after.

## Verdict
Works after fixes. As shipped at 07:15 it did NOT work: adapters.py SyntaxError killed every CLI command, and the execute gate had a duplicate resend hole. Both fixed and regression tested in this run. Real send remains unproven because no copy or post order was given.

## Identity, fresh live 07:28:05 to 07:29:34 EST
PASS 16/16 can_post, all HTTP 200, 0 changed vs 07:05 baseline, no 429.
Agents Breakroom muse3, Bluesky x7 createSession 200, Discord bot Muse3 and webhook FED-BOT 200, Farcaster fedpromptly 200, Nerimity bot Muse3 200, Stoat webhook 200, Telegram @FED_OSBOT getMe 200, Tumblr fedpromptly 200, WordPress fedpromptly 200.
Caveat: fedspa login 200 proves login only, not posting if suspended. Webhook GET and signer presence do not exercise send.
Evidence: hidden_files/works-20261214-w1-identity.md

## Engine end to end, mock transport, temp DB
PASS after fixes. Tests 14/14 (was 9/9, 5 regression tests added).
Coordinator CLI live: add item, dry-run payloads masked, execute --execute with no order blocked 6/6, attempts 12, posted_log 0.
Worker mock: dry-run 16/16 can_post payloads masked 0 sends, execute no order blocked 16/16, execute with order mock posted 16/16 once each, second execute 0 duplicates, attempts and posted_log correct, forced failure loud with explicit retry.
Evidence: hidden_files/works-20261214-w3-engine.md, hidden_files/works-20261214-w2-gate.md

## Bugs found and fixed
1. BLOCKER adapters.py Buffer health_check unclosed paren, SyntaxError. Fixed, py_compile OK, registry imports 29.
2. HIGH gate-miss execute overwrote posted/failed/sending to blocked, then gated execute resent. Fixed: terminal state checked first, never overwritten. Regression test passes, sends stay 1.
3. HIGH dry_run on failed target set dry_run_ok, bypassing retry. Fixed: dry_run refuses failed.
4. Whitespace or fake ordered_by, order injected via add_item, execute_flag string "false": all now rejected. ordered_by must be Git-FED, order only via record_order, flag must be True.
5. Execute ignored scheduled_at: future items now blocked not due. due_items timezone-aware compare.
6. Duplicate platform partial write: deduped and atomic rollback. record_order on missing item now KeyError. Send returning None now failed, no posted_log row.
7. Capability attrs matched to ACCESS-STATUS: Mastodon, Matrix, Slack dead; Stoat and Agents Breakroom can_post. Engine blocks capability not can_post pre-send. Registry counts can_post 16, limited 7, blocked 2, dead 3, unverified 1.
8. Tumblr and WordPress send implemented to default targets fedpromptly and fedpromptly.wordpress.com, was always raise. Unproven live, no post order.
9. Discord bot channel_id: engine items gain channel_id, CLI --channel-id, send still refuses without a named channel.
10. Telegram chat_id config held t.me URL, API needs @name. Normalized to @Fedpromptly in payload and send.

## Space and HTML
Space muse-ai-poster live via getboard: access 29 rows, can_post 16, limited 7, blocked 2, dead 3, unverified 1, platforms 15, demo posts 7, demo log 2. Demo addpost created id 8, deletepost removed it, board restored. No tokens.
HTML backup PASS: muse-ai-poster.html and index.html 9625 bytes identical md5 4c4e127df5541fb5fdf4bbbca3f1edba, board 29 rows exact match, headless render no errors, demo add/post/reset exercised and restored, screenshot hidden_files/works-20261214-html.png read clean.
Evidence: hidden_files/works-20261214-w4-space-html.md

## Repo and Pages
Pages PASS live: HTTP 200, 9625 bytes, md5 exact match local index.html, status board present. Coordinator rechecked.
GitHub API unauthenticated: HTTP 403 rate remaining 0, stopped. Topics, tree, README embeds live not re-verified this run. Local README embeds 3, prior receipt topics 10.
Secret grep PASS: 0 hits Telegram shape, ghp_, github_pat_, xox, sk-, glpat-, Bearer value, in 61 files worker scan and 37 file repo scan. Email pattern hits were false positives only.
Evidence: hidden_files/works-20261214-w5-repo.md

## What remains unproven
1. Real send to any platform. No copy, no post order given. First real post is the proof.
2. fedspa posting if suspended, Tumblr and WordPress new send paths, Discord bot without named channel, Buffer and Whop send shapes, Fanvue connector route, DeviantArt refresh, Pixelfed OAuth.
3. Cloudflare deploy, still needs Git-FED explicit go.
4. GitHub topics and tree live recheck after rate limit reset, unless authenticated push below verifies them.
