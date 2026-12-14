# Muse AI Poster - Slack Access Inventory (labels only)

Worker 3 of 5, 2026-12-14. Source: Slack #private-data (C0C7SCAB2KA), read detailed, 2 pages, 181 messages, 2026-10-05 to 2026-12-10. No values in this file. No posting done. Local configs checked by filename, key names, mtime, and in-memory equality booleans only.

## Update made

- Bluesky NSFW @patreonnsfw.bsky.social: Slack 2026-10-24 held a newer app password (app name "Muse3 access to DM", DM scope) than local bluesky-nsfw.json (2026-10-17, app name Muse3NSFW), values differed. Updated bluesky-nsfw.json app_password and app_name from Slack, chmod 600, verified equality after write. Value not printed anywhere.

## Posting-relevant access by platform

| Platform | Label in Slack | Slack date | Local config | Status |
|---|---|---|---|---|
| Bluesky | git-fed.bsky.social app password | 2026-10-13 | bluesky.json (2026-10-13) | Matches local |
| Bluesky | patreonnsfw.bsky.social app name PNSFW | 2026-10-17 | bluesky-nsfw.json | Superseded by 2026-10-24 item below |
| Bluesky | patreonnsfw.bsky.social app name Muse3NSFW | 2026-10-17 | bluesky-nsfw.json (was 2026-10-17) | Was local, now superseded |
| Bluesky | patreonnsfw.bsky.social app name "Muse3 access to DM" | 2026-10-24 | bluesky-nsfw.json | UPDATED from Slack 2026-12-14, 600 perms |
| Bluesky | museaibot.bsky.social app name Muse3acct | 2026-10-25 | bluesky-museaibot.json (2026-10-25) | Matches local |
| Bluesky | anime3 app password, now museaisports.bsky.social | 2026-11-05 | bluesky-nextdoormovies.json (2026-12-13) | Matches local, local newer |
| Bluesky | spafed.bsky.social app name Muse1 | 2026-11-16 | bluesky-spafed.json (2026-11-17) | Matches local |
| Bluesky | app name Muse5 | 2026-12-03 | bluesky-muse-ai.json (2026-12-03) | Matches local |
| Bluesky | fedspa.bsky.social app name blueskyfedspa | not in Slack cred messages | bluesky-fedspa.json (2026-10-20) | Local only, account suspended per memory |
| Buffer | Buffer 1, Buffer 2 tokens, channels incl YouTube, TikTok, Pinterest, LinkedIn, Twitter/X, Substack | 2026-10-06 | buffer1.json, buffer2.json (2026-10-19) | Local newer, Slack copy older |
| Mastodon | Application FEDPromptly, client key and secret, access token | 2026-10-06 to 2026-10-07 | mastodon.json (2026-10-07) | Matches local |
| Telegram | bot token and channel in Oct 6 access list | 2026-10-06 | telegram.json (2026-10-06) | Matches local |
| Stoat | webhook in Oct 6 access list | 2026-10-06 | stoat.json (2026-10-08) | Local newer |
| Whop | Musebot key in Oct 6 list; Company API keys, webhook secret | 2026-10-06, 2026-10-10 | whop.json (2026-10-11), whop-oauth.json (2026-11-09) | Oct 10 items match local, local newer |
| GitHub | MuseAiBot fine-grained and classic PATs in Oct 6 list | 2026-10-06 | github-museaibot.json, github-gist.json (2026-10-06/07) | Match local |
| GitHub | FED-BOT personal access token, "connected" | 2026-12-08 | github-fedbot.json (2026-12-08) | Matches local |
| WordPress | FedPromptly Poster app, client secret, tokens | 2026-10-07 | wordpress.json (2026-10-07) | Same day local capture, left alone |
| Tumblr | mentioned with WordPress item | 2026-10-07 | tumblr.json (2026-10-20) | Local newer |
| Supabase | Fedpromptly Fed-os project keys | 2026-10-07 | supabase-fedpromptly-fedos.json (2026-10-07) | Matches local |
| Supabase | Muse3 project, access token, project password, publishable key | 2026-12-04 | none matching | Different project label, no config created, report only |
| Farcaster | Apps API key item | 2026-10-07 | farcaster.json (2026-10-08) | Local newer |
| GitLab | Application Muse3 OAuth secret | 2026-10-08 | gitlab.json (2026-12-02) | Local newer |
| GitLab | GITLAB_PAT_LEGACY, GITLAB_PAT_FINEGRAINED | 2026-12-01 | gitlab.json (2026-12-02) | Both already in local config |
| Nerimity | application client id and secret, bot token | 2026-10-08 | nerimity.json (2026-10-08) | Matches local |
| Nerimity | webhook backup | 2026-10-08 | nerimity.json webhook_backup field | Local config holds a webhook field, exact match not proven, left alone |
| Matrix | access token item | 2026-10-09 | matrix.json (2026-10-10) | Local newer |
| Reddit | token and Reddit Pro items | 2026-10-08 to 2026-10-09 | none | No local config, report only |
| Patreon | app name Muse3NSFW password item | 2026-10-17 | none | No local config, report only |
| DeviantArt | named in Oct 20 recovery backup, note says no secret values in it | 2026-10-20 | deviantart.json (2026-10-18), deviantart-patreonnsfw.json (2026-10-20) | Local only for values |
| Fanvue | named in Oct 20 backup; FANVUE RECONNECT, account patreonplus, app Muse3, scopes incl write:post | 2026-11-22 | fanvue.json (2026-11-08) | Slack says secret is in Secure Vault custom.fanvue and old local secret is dead. No value in Slack to copy. Poster must use the Fanvue connector, not fanvue.json |
| Cloudflare | API token, R2 keys | 2026-10-24 | cloudflare-cli.json (2026-10-24) | Matches local |
| Pixelfed | Client Created, client id and secret, username Fedpromptly | 2026-10-24 | pixelfed.json (2026-10-24 evening) | Slack values did not match local and timing is same day, ambiguous, left alone |
| Discord | main discord webhook | 2026-10-27 | discord.json (2026-10-18) | Matches local webhook |
| Discord | museai token discord, channel newspaper-chatroom | 2026-10-28 | discord.json, discord-token-town-bot.json (2026-10-08) | No clear token value or field mapping, left alone |
| Relay | RELAY_SECRET label | 2026-10-28 | none | No matching local config, report only |
| Nextdoor | account password item | 2026-11-05 | none | No local config, report only |
| GitGoon | token generated | 2026-11-18 | gitgoon.json (2026-11-19) | Matches local |
| Forgejo | Muse3 access token, write scopes | 2026-12-08 | none | Repo access, not social posting, no config created |
| CircleCI | CIRCLECI_MFA_RECOVERY_CODE label | 2026-12-10 | none | Not posting access, excluded |
| Login with Muse | ES256 signing keys | 2026-10-30, 2026-11-02 | muse-approval.json (2026-11-03) | Local newer, not a posting platform |
| Unknown | Client Created, client id and secret, no platform label | 2026-11-01 | unknown | Ambiguous, left alone |
| MuseAi Social | worker shared secret | not in Slack cred messages | museai-social-worker-secret.json (2026-12-04) | Local only |
| Agents Breakroom | api key, handle | not in Slack cred messages | agents-breakroom.json (2026-10-09) | Local only |
| FED-XIV wiki | muse3test login | not in Slack cred messages | fed-xiv-wiki-muse3test.json (2026-12-12) | Local only, not posting |
| Git-fed worker | admin token | not in Slack cred messages | git-fed-permanent-worker.json (2026-12-14) | Local only |

## Notes for the poster build

- Ready local posting configs: Bluesky (6 accounts plus fedspa), Buffer 1 and 2, Mastodon, Telegram, Stoat, Whop, WordPress, Tumblr, Farcaster, Nerimity, Matrix, Discord webhook, Pixelfed (client credentials only, no access token field), DeviantArt (2 accounts, OAuth tokens with expiry fields).
- Fanvue posting access lives in Secure Vault via custom.fanvue connector per Slack 2026-11-22. fanvue.json secret is dead per that same message. Do not build on fanvue.json.
- Slack-only labels with no local config: Reddit, Patreon app password, Nextdoor, RELAY_SECRET, Supabase Muse3 project, Forgejo Muse3 token. None were copied into new files. Creating configs for them needs Git-FED order.
- Oct 20 recovery backup explicitly contains no secret values. It is a state snapshot, not a credential source.
- Equality checks were boolean only. Unmatched candidate strings in old messages are mostly URLs, ids, and superseded values. Only the Bluesky NSFW item met all three tests: newer in Slack, same label, different value.
