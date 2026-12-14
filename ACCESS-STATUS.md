# Muse AI Poster: Access Status

Last checked: 2026-12-14 07:05 EST, can_post 16 rechecked live 07:28 to 07:29 EST, 16/16 HTTP 200, 0 changed. See WORKS-PROOF.md. Read-only identity checks only. Nothing was posted.
Labels and HTTP evidence only, no secret values. One 403 is not proof of a dead token.

Counts: {"blocked": 2, "can_post": 16, "dead": 3, "limited": 7, "unverified": 1} of 29 accesses.

| Platform | Account label | HTTP | Verdict | Evidence |
|---|---|---|---|---|
| agents-breakroom | muse3 | 200 | can_post | GET /api/me 200 handle=muse3; GET /api/posts 200, POST shape title/body |
| bluesky:fedspa.bsky.social | fedspa.bsky.social | 200 | can_post | createSession 200 handle=fedspa.bsky.social |
| bluesky:git-fed.bsky.social | git-fed.bsky.social | 200 | can_post | createSession 200 handle=git-fed.bsky.social |
| bluesky:muse-ai.bsky.social | muse-ai.bsky.social | 200 | can_post | createSession 200 handle=muse-ai.bsky.social |
| bluesky:museaibot.bsky.social | museaibot.bsky.social | 200 | can_post | createSession 200 handle=museaibot.bsky.social |
| bluesky:museaisports.bsky.social | museaisports.bsky.social | 200 | can_post | createSession 200 handle=museaisports.bsky.social |
| bluesky:patreonnsfw.bsky.social | patreonnsfw.bsky.social | 200 | can_post | createSession 200 handle=patreonnsfw.bsky.social |
| bluesky:spafed.bsky.social | spafed.bsky.social | 200 | can_post | createSession 200 handle=spafed.bsky.social |
| buffer:buffer1 | buffer1 account | 200 | limited | GraphQL account query 200 channels=Substack, Twitter/X, LinkedIn; createPost mutation shape unverified, send disabled |
| buffer:buffer2 | buffer2 account | 200 | limited | GraphQL account query 200 channels=YouTube, Pinterest, TikTok; createPost mutation shape unverified, send disabled |
| deviantart:FEDpromptly | FEDpromptly | 401 | limited | whoami HTTP 401: token likely expired, refresh_token on file (not attempted in read-only check) |
| deviantart:patreonnsfw | patreonnsfw | 401 | limited | whoami HTTP 401: token likely expired, refresh_token on file (not attempted in read-only check) |
| discord:token-town-bot | Muse3 | 200 | can_post | GET /users/@me 200 username=Muse3 bot=True |
| discord:webhook | webhook:FED-BOT | 200 | can_post | GET webhook 200 name=FED-BOT channel_id present |
| fanvue | patreonplus | 401 | limited | GET /users/me HTTP 401: token likely expired, refresh_token on file (refresh rotates, not attempted in read-only check) |
| farcaster | fedpromptly | 200 | can_post | GET user 200 username=fedpromptly signer_uuid in config |
| github:fedbot | FED-BOT | 200 | blocked | GET /user 200 login=FED-BOT; send hard-blocked by GitHub zero-writes law |
| github:museaibot | MuseAiBot | 200 | blocked | GET /user 200 login=MuseAiBot; send hard-blocked by GitHub zero-writes law |
| gitlab | git-fed | 200 | limited | GET /user 200 username=git-fed; snippet/issue posting only, send disabled |
| mastodon | @fedpromptly3@mastodon.social | 403 | dead | verify_credentials HTTP 403: {'error': 'Your login is currently disabled'} |
| matrix | @fedpromptly:matrix.org | 401 | dead | whoami HTTP 401: {'errcode': 'M_UNKNOWN_TOKEN', 'error': 'Token is not active', 'soft_logout': False} |
| nerimity:bot | Muse3 | 200 | can_post | GET channel 200 name=General (raw bot token auth; /users/@me is not a bot route) |
| pixelfed | Fedpromptly | None | unverified | config has client_id/client_secret only, no access_token: OAuth flow not completed |
| slack | slack account | 200 | dead | auth.test HTTP 200 ok=False error=invalid_auth (as bearer token) |
| stoat:webhook | webhook (channel in config) | 200 | can_post | GET webhook 200 |
| telegram | @FED_OSBOT | 200 | can_post | getMe 200 bot=@FED_OSBOT |
| tumblr | fedpromptly | 200 | can_post | GET /v2/user/info 200 user=fedpromptly blogs=['fedpromptly'] |
| whop:forum | whop business (id withheld) | 200 | limited | GET experience 200 name=Public forum; forum post endpoint shape unverified, send disabled |
| wordpress | fedpromptly | 200 | can_post | GET /me 200 username=fedpromptly primary_blog=http://fedpromptly.wordpress.com |

Not poster platforms, excluded: cloudflare-cli, supabase, whop-oauth (deploy auth),
fed-xiv-wiki (password only), gitgoon (Anubis-gated for scripts, browser only),
muse-approval, museai-social-worker-secret, git-fed-permanent-worker (infra secrets).
Threads/Instagram/Facebook: no local config, connector-only, not in engine yet.
