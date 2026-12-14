# Muse AI Poster: Cloudflare and Posting API Research

Date checked: 2026-12-13 EST. Official docs were checked first. Rows marked unverified rely on secondary sources quoting official docs, or official pages that could not be opened directly in this run. No prices are invented. No posting, tokens, or deploy were done.

## Platform posting capability

| Platform | Can post via API | Auth type | Key limits and notes | Source URL | Status |
|---|---|---|---|---|---|
| Bluesky | Yes | App password for a bot or script, or AT Protocol OAuth for end user apps. Session via com.atproto.server.createSession, post via com.atproto.repo.createRecord with app.bsky.feed.post. | 300 graphemes and 3,000 bytes per post, up to 4 images. Writes: 5,000 points per hour and 35,000 per day per account, create costs 3 points, so about 1,666 creates per hour and 11,666 per day. createSession: 30 per 5 minutes and 300 per day, so refresh sessions instead of logging in each run. PDS requests: 3,000 per 5 minutes per IP. | https://bsky.network/docs/rate-limits/ | Verified for rate limits from official Bluesky docs search result. Post size from secondary sources quoting the lexicon. |
| Threads | Limited | Meta app OAuth. Scopes threads_basic and threads_content_publish. Long lived token reported at 60 days, refreshable. | Two step flow: create container, then threads_publish. 500 characters, max 5 unique links, carousel 2 to 20 items counts as 1 post. 250 API published posts and 1,000 replies per profile per rolling 24 hours. Container expires if unpublished for 24 hours. App Review needed before non testers can grant permission. No native scheduling, so the poster must hold the queue and publish at due time. | https://developers.facebook.com/docs/threads/overview | Unverified. Official Meta page named in secondary sources, not opened directly. Numbers agree across multiple secondary sources quoting Meta docs in Nov and Dec 2026. |
| Instagram | Limited | Meta app OAuth, Instagram Login or Facebook Login route. Content publish permission, reported as instagram_content_publish or instagram_business_content_publish depending on route. | Professional account only, Business or Creator. Personal accounts have no API publishing path. Two step container then media_publish, media fetched from a public URL, JPEG images. Limit reported as 100 API published posts per account per rolling 24 hours, carousel counts as 1, but Meta pages also show 50 in one section. Read GET content_publishing_limit per account instead of hard coding. 400 containers per rolling 24 hours reported. No native scheduling. | https://blog.lots.social/instagram-api-publishing-limits-and-requirements | Unverified. Secondary source quoting Meta Content Publishing guide. The 100 versus 50 conflict is real in the sources found, so treat the live quota endpoint as truth. |
| Facebook | Limited | Facebook Login OAuth, then a Page access token. Permissions pages_manage_posts, pages_read_engagement, pages_show_list. | Pages only, no personal profiles. POST page feed for text and links, photos and videos edges for media. Native scheduling exists: published false plus scheduled_publish_time, reported window 10 minutes to 30 days in the posts guide, other Meta pages say up to 75 days for feed. Stay inside 30 days. Standard Access covers people with a role on the app. Advanced Access through App Review is needed to serve other people. | https://taskwind.ai/blog/facebook-posting-api | Unverified. Secondary source following Meta Pages API docs as of Dec 2026. |
| Discord | Yes | Bot token in Authorization header, or a channel webhook URL for simple posting. Bot must be in the server with channel permission. | Global limit 50 requests per second per bot. Per route buckets vary and must be read from X-RateLimit headers, not hard coded. HTTP 429 returns retry_after. Invalid request limit 10,000 per 10 minutes per IP can trigger a temporary Cloudflare ban. Message length 2,000 characters reported by secondary sources. | https://docs.discord.com/developers/topics/rate-limits | Verified from official Discord docs opened directly. Message length is secondary. |
| Telegram | Yes | Bot token from BotFather. Bot must be admin in a channel, or a member with send rights in a group. | About 1 message per second in a single chat, 20 messages per minute in a group, about 30 messages per second for bulk broadcast. HTTP 429 with retry_after. Paid broadcast up to 1,000 per second exists but needs 100,000 Stars balance and 100,000 monthly active users, not relevant here. Text up to 4,096 characters reported by secondary sources. | https://core.telegram.org/bots/faq | Verified from official Telegram Bots FAQ search result. |
| Fanvue | Limited | OAuth 2.0 with PKCE only. No API keys or personal access tokens. Bearer token plus X-Fanvue-API-Version header. Scopes write:post for posts and write:media for media. Creator or agency admin account with verified email, app created in the Developer Area. | POST to the posts endpoint, with media IDs from the vault, audience, optional price, and optional publishAt for scheduled posts, per secondary sources. Rate limit reported as 200 requests per 60 seconds per user and app. | https://api.fanvue.com/docs/authentication/scopes | Unverified. Official Fanvue docs domain was blocked for direct opening in this run. Details come from secondary sources quoting Fanvue docs checked Nov 2026. Confirm scopes, endpoint shape, and rate limit in the Developer Area before building. |
| DeviantArt | Limited | OAuth2 authorization code, newer apps with PKCE. Scopes stash and publish for upload and publish. | Two step flow: POST stash/submit uploads to Sta.sh, then POST stash/publish publishes the item. Draft limit: no official numeric draft cap was found in this run. Do not assume one. What is documented: Sta.sh storage is 2 GB on free membership and up to 100 GB with Core, by plan. Core unlocks bulk submit, bulk schedule, and bulk draft management in Studio. API rate limits exist and can change at DeviantArt discretion per its API license, with no public number found. | https://deviantart.readme.io/reference/stash_publish and https://www.deviantartsupport.com/kb/en/article/how-do-i-manage-my-stash-content | Unverified for draft count. Stash publish endpoint and 2 GB free Sta.sh limit come from DeviantArt API reference and help center search results. Draft cap needs a live account check or a direct answer from DeviantArt docs before relying on it. |

## Cloudflare Workers, Cron, KV, and D1

Sources: https://developers.cloudflare.com/workers/platform/pricing/ and https://developers.cloudflare.com/workers/platform/limits , both opened directly on 2026-12-13. Status: verified.

### Workers and Cron Triggers

| Item | Free | Paid |
|---|---|---|
| Price | $0 | $5 USD per month minimum per account |
| Requests | 100,000 per day | 10 million included per month, then $0.30 per additional million |
| CPU time included | 10 ms per invocation, hard cap | 30 million CPU ms included per month, then $0.02 per additional million CPU ms |
| CPU cap per Cron Trigger | 10 ms | 5 min default 30 seconds for intervals under 1 hour, 15 min for intervals of 1 hour or more |
| Cron Triggers per account | 5 | 1,000 |
| Cron wall clock duration limit | 15 min | 15 min |
| Subrequests per invocation | 50 | 10,000 |
| Workers per account | 100 | 500 |

Notes that matter for a poster:

1. CPU time counts code execution only. Waiting on fetch calls, KV reads, and D1 queries does not count.
2. Cloudflare says the average Worker uses about 2.2 ms CPU per request, and heavier auth or parsing work typically uses 10 to 20 ms. That second range breaks the Free 10 ms cap.
3. One cron expression checking the whole queue uses 1 of the 5 Free triggers. Trigger count is not the problem. CPU per run is.

### Workers KV

| Item | Free | Paid |
|---|---|---|
| Keys read | 100,000 per day | 10 million per month, then $0.50 per million |
| Keys written | 1,000 per day | 1 million per month, then $5.00 per million |
| Keys deleted | 1,000 per day | 1 million per month, then $5.00 per million |
| List requests | 1,000 per day | 1 million per month, then $5.00 per million |
| Stored data | 1 GB | 1 GB included, then $0.50 per GB-month |
| Namespaces | 1,000 | First 1,000 included, then $0.10 per additional namespace per month |

Free daily limits reset at 00:00 UTC. Exceeding a Free limit makes further operations of that type fail with an error.

### D1

| Item | Free | Paid |
|---|---|---|
| Rows read | 5 million per day | First 25 billion per month included, then $0.001 per million rows |
| Rows written | 100,000 per day | First 50 million per month included, then $1.00 per million rows |
| Storage | 5 GB total | First 5 GB included, then $0.75 per GB-month |
| Databases | 10 | First 100,000 included, then $0.10 per additional database per month |

Rows read counts rows scanned, so indexed queue queries matter. Rows written counts each insert, update, and delete row, and indexes add written rows.

## Estimated monthly cost for a queue checking poster

Assumptions, stated plainly so the math can be checked:

1. One Worker, one Cron Trigger, checking the queue every 5 or every 15 minutes, 30 day month.
2. Each check does 1 indexed D1 query reading about 10 rows. Writes happen only when a post is due. For a worst case bound, also count 1 KV write per check as if state were saved every run.
3. CPU per check: 10 ms used as the bound, since that is the Free cap. Real idle checks should be lower.

### Run counts

| Interval | Runs per day | Runs per 30 day month |
|---|---|---|
| Every 5 minutes | 1,440 / 5 = 288 | 288 x 30 = 8,640 |
| Every 15 minutes | 1,440 / 15 = 96 | 96 x 30 = 2,880 |

### Usage against quotas

| Usage | Every 5 min | Every 15 min | Free quota | Paid included |
|---|---|---|---|---|
| Worker requests per month | 8,640 | 2,880 | 100,000 per day | 10,000,000 per month |
| CPU ms per month at 10 ms per run | 8,640 x 10 = 86,400 | 2,880 x 10 = 28,800 | 10 ms cap per run | 30,000,000 per month |
| D1 rows read per month at 10 per check | 86,400 | 28,800 | 5,000,000 per day | 25,000,000,000 per month |
| KV writes per month at 1 per check | 8,640 | 2,880 | 1,000 per day, and 288 per day is under it | 1,000,000 per month |

### Cost result

Free plan: $0 per month at either interval, if every run stays under 10 ms CPU and under 50 subrequests. Posting to 8 platforms in one run, with container polling on Threads and Instagram, can pass 50 subrequests and can pass 10 ms CPU for auth and payload work. That is the Free plan risk, not request volume.

Paid plan: $5.00 per month flat at either interval. Math: requests 8,640 is under 10,000,000 included, overage $0. CPU 86,400 ms is under 30,000,000 included, overage $0. KV and D1 usage above is under included amounts, overage $0. Total is the $5 minimum. Even at 100 ms CPU per run every 5 minutes, CPU is 8,640 x 100 = 864,000 ms, still under 30,000,000 included, total still $5.00.

Recommendation from the numbers: build so it can run on Free for idle checks, but budget $5 per month for Paid. The $5 buys the CPU headroom and subrequest headroom that multi platform posting runs need. Queue checking frequency between 5 and 15 minutes does not change the bill on either plan.

## Open items to verify before build

1. Meta App Review path and token lifetimes for Threads, Instagram, and Facebook, confirmed in the Meta app dashboard for the actual accounts.
2. Instagram live publishing quota from content_publishing_limit, because sources show both 100 and 50.
3. Fanvue scopes, post endpoint shape, and rate limit inside the Fanvue Developer Area, because official docs could not be opened here.
4. DeviantArt draft cap, if any, from a live account or DeviantArt support. Only the Sta.sh storage limit is documented in sources found: 2 GB free, up to 100 GB Core.
5. Whether each target account type qualifies: Instagram professional, Facebook Page, Telegram channel admin, Discord bot permissions, Fanvue creator.
