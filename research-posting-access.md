# Muse AI Poster: Posting Access Research

Date checked: 2026-12-14 EST. Research only. No posting was done. No token values are in this file.
Base files read first: research-apis-cloudflare.md and WORKER-PLAN.md in this folder.
Capability flags below use the WORKER-PLAN.md set: can_post, limited, draft_only, manual.
Unverified means the number or rule came from secondary sources quoting official docs, or official docs could not be opened directly in this run. Do not hard code unverified numbers. Read live quota or rate headers where the platform offers them.

## Summary table

| Platform | Flag | Posting verdict | Auth the poster needs | Main wall |
|---|---|---|---|---|
| Bluesky | can_post | Yes, direct API post | App password or AT Protocol OAuth | Text and media size, write points |
| Threads | limited | Yes, if Meta app and permission granted | Meta OAuth, threads_content_publish | App Review for other people, no native scheduling |
| Instagram | limited | Yes, professional accounts only | Meta OAuth, content publish permission | Personal accounts cannot publish by API, public media URL |
| Facebook | limited | Yes, Pages only | Page access token | No personal profile posting |
| Discord | can_post | Yes, bot or webhook | Bot token or webhook URL | Bot must be in server with channel permission |
| Telegram | can_post | Yes, bot to channel or group | Bot token | Bot must be admin in channel |
| Fanvue | limited | Reported yes, unverified | OAuth 2.0 with PKCE only | No API keys, docs not opened directly |
| DeviantArt | limited | Yes, two step stash then publish | OAuth2, stash and publish scopes | Draft cap unverified, Sta.sh storage cap is documented |
| Mastodon | can_post | Yes, per instance | OAuth token on the account instance, write:statuses | Every instance is its own API and limit set |
| Tumblr | can_post | Yes, NPF post endpoint | OAuth 2.0 write scope, app consumer key | Shared app call budget, automation policy risk |
| WordPress | can_post | Yes, self hosted or WordPress.com | Application Password, or WordPress.com OAuth2 | Two different APIs, do not mix them |
| Whop | limited | Yes, forum posts only in this research | Account or app API key, or user OAuth, forum:post:create | Experience scoped, not a general social feed |
| Buffer | limited | Yes, through Buffer as middleman | Personal API key or OAuth app client | Plan queue caps and API request budget, legacy REST dying |
| Farcaster | limited | Yes, cast with approved signer | Neynar API key plus signer, or own hub signer | Signer approval, credits and storage limits |
| Stoat | can_post | Yes, bot message or webhook | Bot token | Small platform, rate numbers secondary, unverified |
| Nerimity | can_post | Reported yes by community SDKs, unverified | Bot token from developer applications | No official API docs found in this run |
| Pixelfed | limited | Yes, Mastodon shaped API | OAuth2 user token, write scope | Media required, no server scheduling found |
| Matrix | can_post | Yes, message to a joined room | Homeserver access token | Encrypted rooms need crypto state a plain poster lacks |

No platform in this set is draft_only on the evidence found. DeviantArt looks draft first, but stash publish completes the post. Buffer can land as draft when the account role is Collaborator. That is a role limit, not a platform draft_only flag.

## Per platform detail

### Bluesky: can_post
- Post: com.atproto.repo.createRecord with app.bsky.feed.post. Session via com.atproto.server.createSession, or AT Protocol OAuth for end user apps.
- Media: up to 4 images reported. Upload blobs first, then reference them in the post record.
- Limits from prior verified research: 300 graphemes and 3,000 bytes, writes 5,000 points per hour and 35,000 per day per account, create costs 3 points, createSession 30 per 5 minutes and 300 per day, PDS 3,000 requests per 5 minutes per IP.
- Queue note: refresh sessions instead of logging in per run. Login churn is the easy way to hit a limit that posting volume alone would not hit.
- Source: https://bsky.network/docs/rate-limits/ (from research-apis-cloudflare.md, verified there for rate limits)

### Threads: limited, unverified numbers
- Post: two step container then threads_publish. Scopes threads_basic and threads_content_publish. Long lived token reported at 60 days, refreshable.
- Media: container flow, carousel 2 to 20 items counts as 1 post. 500 characters, max 5 unique links reported.
- Limits reported: 250 API published posts and 1,000 replies per profile per rolling 24 hours. Container expires if unpublished for 24 hours.
- Wall: App Review needed before non testers can grant permission. No native scheduling, poster holds the queue and publishes at due time.
- Queue note: create the container near due time, not days early, because of the 24 hour container expiry.
- Source: https://developers.facebook.com/docs/threads/overview (named in prior research, not opened directly, unverified)

### Instagram: limited, unverified quota
- Post: two step container then media_publish. Professional account only, Business or Creator. Personal accounts have no API publishing path.
- Media: fetched from a public URL, JPEG images reported. The poster cannot just attach a local file. Media must sit at a reachable public URL at publish time.
- Limits reported: 100 API published posts per account per rolling 24 hours, carousel counts as 1, but one Meta section shows 50. 400 containers per rolling 24 hours reported.
- Queue note: read GET content_publishing_limit per account. Do not hard code 50 or 100.
- Source: https://blog.lots.social/instagram-api-publishing-limits-and-requirements (secondary, unverified, from prior research)

### Facebook: limited, unverified numbers
- Post: Pages only, no personal profiles. POST to page feed for text and links, photos and videos edges for media. Permissions pages_manage_posts, pages_read_engagement, pages_show_list.
- Scheduling: native scheduling reported, published false plus scheduled_publish_time, window reported 10 minutes to 30 days in one guide and up to 75 days elsewhere. Stay inside 30 days.
- Wall: Standard Access covers people with a role on the app. Advanced Access through App Review is needed to serve other people.
- Queue note: Facebook is the one Meta surface where handing the post over early can work. Still keep the poster queue as truth and record the returned post id.
- Source: https://taskwind.ai/blog/facebook-posting-api (secondary, unverified, from prior research)

### Discord: can_post
- Post: bot token in Authorization header, or channel webhook URL for simple posting. Bot must be in the server with channel permission.
- Media: attachments on the message create call. Message length 2,000 characters reported by secondary sources.
- Limits verified in prior research: global 50 requests per second per bot, per route buckets from X-RateLimit headers, HTTP 429 returns retry_after, invalid request limit 10,000 per 10 minutes per IP.
- Queue note: never hard code per route buckets. Read headers and retry_after. Webhook is the lowest friction lane for one channel.
- Source: https://docs.discord.com/developers/topics/rate-limits (verified in prior research)

### Telegram: can_post
- Post: bot token from BotFather. Bot must be admin in a channel, or member with send rights in a group.
- Media: photo, video, and document send methods exist alongside text. Text up to 4,096 characters reported by secondary sources. Caption limits are lower than text limits in general Telegram use, unverified here, check before building caption logic.
- Limits verified in prior research: about 1 message per second in a single chat, 20 messages per minute in a group, about 30 messages per second bulk broadcast, HTTP 429 with retry_after.
- Queue note: pace per chat, not just globally. One channel queue at 1 per second is still far above poster volume.
- Source: https://core.telegram.org/bots/faq (verified in prior research)

### Fanvue: limited, unverified
- Post: reported POST to posts endpoint with media IDs from the vault, audience, optional price, optional publishAt for scheduled posts.
- Auth: OAuth 2.0 with PKCE only. No API keys or personal access tokens. Bearer token plus X-Fanvue-API-Version header. Scopes write:post and write:media reported. Creator or agency admin account with verified email, app in Developer Area.
- Media: vault first, then attach media IDs. Do not assume direct file attach on the post call.
- Limit reported: 200 requests per 60 seconds per user and app, unverified.
- Wall: official docs domain was blocked for direct opening in prior research. Confirm scopes, endpoint shape, and rate limit in the Developer Area before building.
- Source: https://api.fanvue.com/docs/authentication/scopes (not opened directly, unverified, from prior research)

### DeviantArt: limited, draft cap unverified
- Post: two step flow. POST stash/submit uploads to Sta.sh, then POST stash/publish publishes the item. OAuth2 authorization code, newer apps with PKCE, scopes stash and publish.
- Draft limit: no official numeric draft cap was found in prior research or this run. Do not assume one and do not invent one. The documented cap is storage: Sta.sh 2 GB free, up to 100 GB with Core by plan. After Core lapses, stored items stay, but new uploads stop until usage drops under 2 GB or Core renews.
- Media: file goes to Sta.sh first. Multi image deviations up to 10 images for all deviants and up to 100 for Core, per help center. Non image file cap 200 MB, 1 GB for Core, per secondary summary of help center.
- Scheduling: Core unlocks bulk submit, bulk schedule, and bulk draft management in Studio. Whether the API publish call itself accepts a schedule time was not verified in this run. Treat the poster queue as the scheduler until proven otherwise.
- Rate limit: API rate limits exist and can change at DeviantArt discretion per prior research, no public number found. Unverified. Build backoff on 429 and slow pacing.
- Queue note: the failure mode is silent storage full, not post count. Check stash space before a batch. Publish one, confirm, then next. This matches the old FedPoster wall noted in memory: draft visibility limits are an API wall, not a poster bug.
- Sources: https://deviantart.readme.io/reference/stash_publish and https://www.deviantartsupport.com/kb/en/article/how-do-i-manage-my-stash-content and https://www.deviantartsupport.com/kb/en/article/what-are-the-benefits-of-core-membership

### Mastodon: can_post
- Post: POST /api/v1/statuses on the account own instance, Bearer token with write:statuses. No central developer portal. Register the app on that instance.
- Media: POST /api/v2/media first with write:media, then media_ids on the status. Video, gifv, and audio can return 202 while processing. Poll GET /api/v1/media/:id until 200, then publish. Default 4 images, or 1 video, gif, or audio, never mixed. Default image 16 MB, video about 99 MB, per instance configuration.
- Limits: default 300 requests per 5 minutes per account and per IP, media uploads 30 per 30 minutes, deletes 30 per 30 minutes. Character limit default 500, set per instance. Read GET /api/v2/instance for real values. One secondary source also reports 300 posts per 3 hours, not on the rate limit page, unverified.
- Scheduling: scheduled_at at least 5 minutes ahead returns a ScheduledStatus. Secondary sources report 300 scheduled queued and 25 per same date from source code, unverified in official docs.
- Queue note: Idempotency-Key is kept up to 1 hour. Use it. Media upload cap is the queue bottleneck for image batches, not status creation.
- Sources: https://postgate.studio/blog/mastodon-api and https://blog.lots.social/mastodon-api-how-to-post-which-limits-apply-and-what-an-agent-needs-2026 (secondary quoting official docs, checked Nov and Dec 2026)

### Tumblr: can_post, policy risk
- Post: POST /v2/blog/{blog-identifier}/posts in Neue Post Format. Legacy /post endpoint exists, NPF is the encouraged route. State can be published, draft, queue, or private in general API use. Queue scheduling uses state queue plus publish_on, and publish_on only works with state queue per secondary source.
- Auth: register app for consumer key and secret, OAuth 2.0 scopes basic, write, offline_access. OAuth 1.0a also supported. Access token life reported 42 minutes, refresh token reported 42 days, secondary, unverified. Ask for offline_access or queued posts fail on expiry.
- Media: NPF blocks for text, image, link, video, audio. Multipart form with json part plus files. Up to 30 images and 1 uploaded video per post reported.
- Limits reported from official docs by secondary sources: 1,000 calls per hour and 5,000 per day per consumer key, shared across all users of the app. Per user per day: 250 published posts including reblogs, 250 images, 20 videos and 60 minutes total. Queued posts 1,000 per blog. Native queue publishes up to 50 per day. GET /v2/user/limits shows remaining quota.
- Wall: Community Guidelines list mass registration or automation as prohibited in one secondary summary. API posting for own blog at poster volume is normal use, bulk automated posting is the risk zone. Flagged, not settled here.
- Queue note: the shared consumer key budget is the real cap if many accounts ever share one app. For one account it is plenty.
- Sources: https://postgate.studio/blog/tumblr-api and https://www.breakreach.com/developers/tumblr-api (secondary quoting official docs)

### WordPress: can_post, two APIs
- Self hosted: POST /wp-json/wp/v2/posts on the site itself. Application Passwords built in since WordPress 5.6, Basic auth over HTTPS, user role must be able to publish. Status publish, future, draft, pending, or private. Future plus date schedules. Media upload first for featured_media.
- WordPress.com hosted: OAuth2 through public-api.wordpress.com, also covers Jetpack connected self hosted sites. Free WordPress.com sites have no REST API at their own address.
- Media: upload to media endpoint, then attach. Host upload size limits apply, no core number.
- Limits: none in WordPress itself for self hosted. Host, firewall, and security plugins set their own. Application Password carries the user whole role, no narrower scope. Some hosts strip the Authorization header, which shows as 401 with a correct password.
- Queue note: WP-Cron future posts fire on site visits unless real cron hits the site. A quiet site can publish late. Poster publishing at due time with status publish avoids that.
- Sources: https://developer.wordpress.com/docs/api/getting-started/ and https://www.breakreach.com/developers/wordpress-api and https://learn.wordpress.org/lesson/interacting-with-the-wordpress-rest-api/

### Whop: limited, forum scoped
- Post: POST https://api.whop.com/api/v1/forum_posts with experience_id required, content in Markdown, optional attachments, polls, paywall, pinning, mentions. Comments are posts with parent_id. Public forum uses experience_id public plus account_id.
- Auth: Account API key, account scoped JWT, App API key, or user OAuth token, Bearer header. Permission forum:post:create required, forum:read for reading. Key type matters: app key and business or account key are not interchangeable, per prior workspace lessons. Read the 403 body, it names which key type was rejected.
- Media: attachments are existing file inputs with IDs. Upload flow for new files was not verified in this run. Do not assume direct file attach.
- Limit: 600 requests per minute per operation and per credential on /api/v1, HTTP 429 with retry window, per official Whop troubleshooting docs in search results.
- Wall: this posts inside a Whop community forum experience. It is not posting to a public social feed. No delete endpoint on v1 per one secondary source, PATCH to blank is the soft delete path, unverified against official docs here.
- Queue note: rate limit is far above poster volume. The risk is wrong experience_id or wrong key type, not volume.
- Sources: https://docs.whop.com/developer/guides/forums and https://docs.whop.com/api-reference/legacy/forum-posts/create-forum-post and https://docs.whop.com/developer/troubleshooting

### Buffer: limited, middleman
- Post: current API is GraphQL at https://api.buffer.com, createPost mutation, one channelId per post, one mutation per channel. Mode addToQueue or customScheduled with dueAt. saveToDraft true makes a draft. Collaborator role posts land as drafts awaiting approval.
- Auth: personal API key Bearer for own account, or OAuth 2.0 app client for other users. API access included on every plan including Free.
- Channels reported: Instagram, Threads, LinkedIn, X, Facebook, TikTok, Google Business Profile, Mastodon, YouTube, Pinterest, Bluesky. Buffer handles publishing to the channel. Personal profile limits of the underlying network still apply, for example notification scheduling on some Instagram personal profiles.
- Media: images and video by public link, plus uploaded asset IDs through a separate upload service reported added Nov 30, 2026. Upload limits 30 starts per minute and 300 per hour per account. Polling assets counts as API requests.
- Limits official: Free 150 requests per 15 minutes, 600 per 24 hours, 1,000 per channel per 30 days up to 3,000. Essentials 450, 1,800, 3,000 per channel up to 30,000. Team 1,500, 6,000, 10,000 per channel up to 100,000. All keys and MCP connections share one pool. Free plan queue cap reported 3 channels and 10 scheduled posts per channel at a time, slot refills on publish.
- Wall: legacy REST at api.bufferapp.com/1/ shuts down February 1, 2027 per secondary sources quoting Buffer. Build on GraphQL only. Buffer is a second queue in front of the network queue. If Muse AI Poster holds its own queue, Buffer adds a dependency and a request budget for channels the poster could reach direct. Value is channels with hard direct walls, mainly Meta surfaces, if the account is already connected there.
- Queue note: Free 30 day budget is the binding cap for a busy poster, not the 15 minute limit. Count every poll and edit against it.
- Sources: https://developers.buffer.com/guides/rest-migration.html and https://developers.buffer.com/guides/api-limits.html and https://support.buffer.com/articles/using-buffers-api-GtIYIQilz5

### Farcaster: limited, signer and credits
- Post: cast via Neynar POST /v2/farcaster/cast with signer_uuid, or direct protocol message signed by an approved Ed25519 signer key. No plain password or API key alone posts. The signer must be approved by the account.
- Text: CastAddBody text at most 1,024 UTF-8 bytes, 0 to 320 bytes regular cast, 321 to 1,024 long cast, per secondary source quoting protocol spec. Older sources say 320 characters. Bytes is the safe reading. Emoji cost multiple bytes.
- Media: embeds by URL in general Farcaster use. Image upload and hosting path was not verified in this run. Treat media as link embed until checked.
- Limits: Neynar rate limits by plan. Official docs search result: Free global 1,000 RPM across APIs, most endpoints 600 RPM, cast creation also limited by account storage, under 1,000 casts per 24 hours needs no storage requirement, at or above needs available storage. Credit pricing page lists POST /v2/farcaster/cast at 150 credits per object. Plan credit totals were not verified here. Older secondary sources quoting 300 requests per minute free appear stale against the official docs result.
- Queue note: cost per cast in credits is the queue budget, not RPM. Confirm plan credits before promising volume. Signer approval is a one time human step.
- Sources: https://docs.neynar.com/reference/what-are-the-rate-limits-on-neynar-apis and https://dev.neynar.com/pricing and https://postbroad.com/docs/networks/farcaster

### Stoat: can_post, unverified rates
- Stoat is the renamed Revolt. Post: POST /channels/{target}/messages with bot token, X-Bot-Token header reported. Webhooks also exist, POST /webhooks/{webhook_id}/{token}. Bot must be in the server with channel permission. No OAuth consent screen for bots, token reach equals bot role permissions.
- Media: attachments supported in general, upload to its CDN. Message length 2,000 characters, 5 attachments and 5 embeds per message, attachment size 20,000,000 bytes, all from one secondary source, unverified.
- Limits reported: fixed window buckets refill 10 seconds after first request, message posting 10 per bucket, unlisted routes 20. Unverified against official docs in this run.
- Wall: hostnames moved with rename, api.revolt.chat became stoat.chat/api per secondary source. Old Revolt tutorials will have dead URLs. Self hosted instances serve API under /api by default.
- Queue note: pace well under 1 message per second and handle 429. Poster volume will not stress this.
- Sources: https://appriseit.com/services/revolt/ and https://www.agenticfabriq.com/integrations/revolt and https://docs.type.com/integrations/revolt/ (all secondary, unverified)

### Nerimity: can_post reported, unverified
- Post: bot token from nerimity.com/app/settings/developer/applications, create application, add Bot, copy token. Community SDKs report send messages to channels with attachments, buttons, HTML embeds, plus create posts and comments on the post surface, plus webhooks and OAuth2 client support.
- Media: file attachments reported by SDKs. Size and count limits not found. Unverified.
- Limits: no official rate limit, message length, or media cap found in this run. Do not invent numbers. Build conservative pacing and 429 backoff, then measure on a test server only on Git-FED order.
- Wall: no official API documentation surfaced. Everything here is community wrapper evidence. Endpoint shapes must be read from wrapper source or live docs before building, and can change without notice.
- Queue note: treat as experimental lane. Keep it behind capability flag so a break does not block other platforms.
- Sources: https://pypi.org/project/nerimity/1.6.4/ and https://pypi.org/project/nerimity-sdk/1.4.9/ (community SDKs, unverified)

### Pixelfed: limited, media first
- Post: Mastodon compatible API. POST /api/v1/statuses with status caption, media_ids, visibility. OAuth2 user token, write scope. Register app on the instance, for example settings applications.
- Media: required. Text only posts rejected per secondary source verified against a live instance. Upload first: POST /api/v2/media returns 202 with url null while processing, unattached uploads deleted after 2 hours. POST /api/v1/media older endpoint returns 200 with url filled. Poll GET /api/v1/media/{id} until ready. Alt text is description on upload.
- Limits official docs search result: both upload endpoints share 1,250 uploads per 24 hours, per account storage quota 1,000,000 KB by default when enforced, media update 10 per minute. Instance example: max 4 media attachments, caption 500 characters, image size limit 15,360,000 bytes. Instance values vary, read instance config.
- Scheduling: no server side scheduling found, no scheduled_at on status create per secondary source. Poster holds queue.
- Wall: Mastodon shaped but partial. Some endpoints missing, error shapes vary by version. Spam filter can turn public posts unlisted after acceptance per secondary source.
- Queue note: upload close to due time because unattached media expires in 2 hours. Do not pre upload a week of queue.
- Sources: https://developers.pixelfed.org/api/media and https://developers.pixelfed.org/api/instance and https://developers.pixelfed.org/api/pixelfed-entities

### Matrix: can_post, encryption wall
- Post: PUT /_matrix/client/v3/rooms/{roomId}/send/m.room.message/{txnId} on the homeserver, Bearer access token. Account must be joined to the room. txnId makes retries idempotent, reuse the same txnId on retry of the same send.
- Media: upload to media repository first, then send m.image or m.file event with mxc URL in general Matrix use. Upload size cap is homeserver set, not verified here.
- Limits: homeserver set. Rate limited response is 429 with M_LIMIT_EXCEEDED, wait per Retry-After header, retry_after_ms body field deprecated. One secondary source cites Synapse default pacing around 12 messages per minute burst 10, unverified for any specific homeserver.
- Wall: end to end encrypted rooms need device keys and crypto state. A plain HTTP poster cannot post encrypted. Use unencrypted rooms, or accept that encrypted room posting is manual or needs a full Matrix client library with key backup handling.
- Queue note: idempotency is built in through txnId. Map queue item id to txnId and retries cannot double post.
- Sources: https://matrixdocs.github.io/docs/specification/client-server and https://docs.blinklabs.io/guides/adder/matrix/

## Queue design rules that fall out of this research

1. Two step platforms need state in the queue item: Threads and Instagram containers, DeviantArt stash item id, Mastodon and Pixelfed media ids, Fanvue vault media ids, WordPress media id, Matrix media mxc URL. Store the step result before moving on, so a retry resumes instead of restarting and duplicating.
2. Expiring handoffs set max lead time: Threads container 24 hours, Pixelfed unattached media 2 hours, Tumblr access token reported 42 minutes without refresh. Create handoffs near due time.
3. Native scheduling exists on Facebook, Mastodon, Tumblr queue, Fanvue reported publishAt, WordPress future, and Buffer. Even there, poster queue stays truth. Record platform returned id and scheduled state.
4. Read live quotas where offered: Instagram content_publishing_limit, Tumblr /v2/user/limits, Mastodon and Pixelfed instance config, Discord and Mastodon rate headers, Buffer rate headers, Whop and Telegram and Matrix 429 retry values.
5. Media URL versus media upload splits the set. Instagram and Buffer link media need public URLs. Bluesky, Mastodon, Pixelfed, Tumblr, WordPress, Discord, Telegram, Stoat, Nerimity, Matrix take uploads. Fanvue and Whop take pre uploaded IDs, upload step unverified for Whop.
6. Text only is not universal. Pixelfed rejects it. Instagram needs media. DeviantArt needs a file. Queue validation must be per platform, not one global post shape.
7. Budget caps that bind at poster volume: Buffer Free 30 day requests, Farcaster Neynar credits per cast, Tumblr shared consumer key calls, DeviantArt Sta.sh storage, Pixelfed storage quota. Rate per minute caps mostly do not bind.
8. Experimental lanes: Nerimity first, Stoat second, Fanvue third. Community docs or blocked docs. Keep behind flags, fail loud, never block the rest of the queue.

## Open items to verify before build

1. Meta App Review state and token lifetimes for Threads, Instagram, Facebook on the actual accounts.
2. Instagram live quota from content_publishing_limit, 50 versus 100 conflict stands.
3. Fanvue scopes, endpoint shape, vault upload, and rate limit inside Developer Area.
4. DeviantArt draft cap if any, API schedule support, and API rate limit number. Storage cap is the only documented cap.
5. Whop file upload path for forum attachments, and which key type the stored access is, without printing values.
6. Farcaster Neynar plan credits and media embed rules.
7. Nerimity official endpoint shapes and limits, Stoat official rate buckets.
8. Pixelfed target instance limits and whether text only is rejected there.
9. Matrix target homeserver, room encryption state, upload cap.
10. Buffer plan level and connected channels, if Buffer lane is used at all.
