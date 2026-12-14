# Muse AI Poster: Dry-Run Proof

Statement: nothing was sent. Dry-run built payloads only. A follow-up execute
attempt with the flag but NO recorded per-post order was blocked on every target.
Secrets are masked placeholders; real values load from ~/.config/connections/ at runtime.

Demo item id: 1
Text: DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.
Targets: 29
Attempt log rows: 58
Posted log rows: 0

## Execute gate result (flag on, no order recorded)

```json
{
  "agents-breakroom": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:fedspa.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:git-fed.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:muse-ai.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:museaibot.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:museaisports.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:patreonnsfw.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "bluesky:spafed.bsky.social": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "buffer:buffer1": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "buffer:buffer2": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "deviantart:FEDpromptly": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "deviantart:patreonnsfw": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "discord:token-town-bot": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "discord:webhook": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "fanvue": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "farcaster": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "github:fedbot": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "github:museaibot": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "gitlab": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "mastodon": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "matrix": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "nerimity:bot": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "pixelfed": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "slack": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "stoat:webhook": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "telegram": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "tumblr": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "whop:forum": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  },
  "wordpress": {
    "blocked": "no recorded per-post order (order_ref/ordered_by/ordered_at)"
  }
}
```

## Exact payload per platform (dry-run)

### agents-breakroom

```json
{
  "method": "POST",
  "url": "{base}/api/posts",
  "auth": "Bearer [MASKED]",
  "body": {
    "title": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "body": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### bluesky:fedspa.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account fedspa.bsky.social)",
  "body": {
    "repo": "fedspa.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:52.209131+00:00"
    }
  }
}
```

### bluesky:git-fed.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account git-fed.bsky.social)",
  "body": {
    "repo": "git-fed.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:52.402091+00:00"
    }
  }
}
```

### bluesky:muse-ai.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account muse-ai.bsky.social)",
  "body": {
    "repo": "muse-ai.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:52.598071+00:00"
    }
  }
}
```

### bluesky:museaibot.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account museaibot.bsky.social)",
  "body": {
    "repo": "museaibot.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:52.855928+00:00"
    }
  }
}
```

### bluesky:museaisports.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account museaisports.bsky.social)",
  "body": {
    "repo": "museaisports.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:53.085538+00:00"
    }
  }
}
```

### bluesky:patreonnsfw.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account patreonnsfw.bsky.social)",
  "body": {
    "repo": "patreonnsfw.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:53.233290+00:00"
    }
  }
}
```

### bluesky:spafed.bsky.social

```json
{
  "method": "POST",
  "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
  "auth": "Bearer [MASKED] (session from app password, account spafed.bsky.social)",
  "body": {
    "repo": "spafed.bsky.social",
    "collection": "app.bsky.feed.post",
    "record": {
      "$type": "app.bsky.feed.post",
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "createdAt": "2026-12-14T12:05:53.396179+00:00"
    }
  }
}
```

### buffer:buffer1

```json
{
  "method": "POST",
  "url": "https://api.buffer.com/graphql",
  "auth": "Bearer [MASKED]",
  "body": {
    "query": "mutation CreatePost (UNVERIFIED shape)",
    "variables": {
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "channels": [
        "Substack",
        "Twitter/X",
        "LinkedIn"
      ]
    }
  }
}
```

### buffer:buffer2

```json
{
  "method": "POST",
  "url": "https://api.buffer.com/graphql",
  "auth": "Bearer [MASKED]",
  "body": {
    "query": "mutation CreatePost (UNVERIFIED shape)",
    "variables": {
      "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
      "channels": [
        "YouTube",
        "Pinterest",
        "TikTok"
      ]
    }
  }
}
```

### deviantart:FEDpromptly

```json
{
  "method": "POST",
  "url": "https://www.deviantart.com/api/v1/oauth2/stash/submit",
  "auth": "Bearer [MASKED]",
  "body": {
    "title": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "artist_comments": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  },
  "then": "POST /stash/publish with returned itemid",
  "note": "media file required; text-only item cannot publish"
}
```

### deviantart:patreonnsfw

```json
{
  "method": "POST",
  "url": "https://www.deviantart.com/api/v1/oauth2/stash/submit",
  "auth": "Bearer [MASKED]",
  "body": {
    "title": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "artist_comments": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  },
  "then": "POST /stash/publish with returned itemid",
  "note": "media file required; text-only item cannot publish"
}
```

### discord:token-town-bot

```json
{
  "method": "POST",
  "url": "https://discord.com/api/v10/channels/{channel_id}/messages",
  "auth": "Bot [MASKED]",
  "body": {
    "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  },
  "note": "channel_id must be set per post, none in config"
}
```

### discord:webhook

```json
{
  "method": "POST",
  "url": "https://discord.com/api/webhooks/[MASKED]/[MASKED]",
  "auth": "webhook URL itself (masked)",
  "body": {
    "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### fanvue

```json
{
  "method": "POST",
  "url": "https://api.fanvue.com/posts (shape from research, unverified)",
  "auth": "Bearer [MASKED]",
  "headers": {
    "X-Fanvue-API-Version": "2025-06-26"
  },
  "body": {
    "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "audience": "followers"
  },
  "note": "scope write:post on file; media IDs from vault for media posts"
}
```

### farcaster

```json
{
  "method": "POST",
  "url": "https://api.neynar.com/v2/farcaster/cast",
  "auth": "x-api-key [MASKED]",
  "body": {
    "signer_uuid": "[MASKED]",
    "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### github:fedbot

```json
{
  "blocked": "GitHub zero-writes law: adapter never sends"
}
```

### github:museaibot

```json
{
  "blocked": "GitHub zero-writes law: adapter never sends"
}
```

### gitlab

```json
{
  "method": "POST",
  "url": "https://gitlab.com/api/v4/snippets",
  "auth": "PRIVATE-TOKEN [MASKED]",
  "body": {
    "title": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "visibility": "public",
    "files": [
      {
        "file_path": "post.md",
        "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
      }
    ]
  }
}
```

### mastodon

```json
{
  "method": "POST",
  "url": "https://mastodon.social/api/v1/statuses",
  "auth": "Bearer [MASKED]",
  "headers": {
    "Idempotency-Key": "<engine idempotency key>"
  },
  "body": {
    "status": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "visibility": "public"
  }
}
```

### matrix

```json
{
  "method": "PUT",
  "url": "https://matrix-client.matrix.org/_matrix/client/v3/rooms/%[MASKED]/send/m.room.message/{txnId}",
  "auth": "Bearer [MASKED]",
  "body": {
    "msgtype": "m.text",
    "body": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### nerimity:bot

```json
{
  "method": "POST",
  "url": "https://nerimity.com/api/channels/1795967041577070593/messages",
  "auth": "[MASKED]",
  "body": {
    "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### pixelfed

```json
{
  "method": "POST",
  "url": "https://pixelfed.social/api/v1/statuses",
  "auth": "Bearer [MASKED]",
  "body": {
    "status": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  },
  "note": "Pixelfed is media-first, text-only status may be rejected; no token on file"
}
```

### slack

```json
{
  "method": "POST",
  "url": "https://slack.com/api/chat.postMessage",
  "auth": "Bearer [MASKED]",
  "body": {
    "channel": "{channel_id}",
    "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### stoat:webhook

```json
{
  "method": "POST",
  "url": "https://api.stoat.chat/webhooks/[MASKED]/[MASKED]",
  "auth": "webhook URL itself (masked)",
  "body": {
    "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### telegram

```json
{
  "method": "POST",
  "url": "https://api.telegram.org/bot[MASKED]/sendMessage",
  "auth": "bot token in URL (masked)",
  "body": {
    "chat_id": "https://t.me/Fedpromptly",
    "text": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### tumblr

```json
{
  "method": "POST",
  "url": "https://api.tumblr.com/v2/blog/{blog}/posts",
  "auth": "OAuth1 HMAC-SHA1 [MASKED]",
  "body": {
    "type": "text",
    "body": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "state": "published"
  },
  "note": "blog name set per post from account blogs"
}
```

### whop:forum

```json
{
  "method": "POST",
  "url": "https://api.whop.com/api/v1/forum_posts (UNVERIFIED shape)",
  "auth": "Bearer [MASKED]",
  "body": {
    "experience_id": "exp_7jZ4xcxgfeoWJi",
    "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted."
  }
}
```

### wordpress

```json
{
  "method": "POST",
  "url": "https://public-api.wordpress.com/rest/v1.1/sites/{site}/posts/new",
  "auth": "Bearer [MASKED]",
  "body": {
    "title": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "content": "DEMO dry run only. Muse AI Poster engine test. Nothing is being posted.",
    "status": "publish"
  },
  "note": "site id set per post"
}
```

## Target states after dry-run and blocked execute

| Platform | Account | State | Idempotency key |
|---|---|---|---|
| agents-breakroom | muse3 | blocked | bf71b99db58b1292... |
| bluesky:fedspa.bsky.social | fedspa.bsky.social | blocked | 348db69ff2709e1c... |
| bluesky:git-fed.bsky.social | git-fed.bsky.social | blocked | 9a4ed0111effe409... |
| bluesky:muse-ai.bsky.social | muse-ai.bsky.social | blocked | 53edd61cf3ceecd6... |
| bluesky:museaibot.bsky.social | museaibot.bsky.social | blocked | 1a3662893e4a698a... |
| bluesky:museaisports.bsky.social | museaisports.bsky.social | blocked | 6f558a7554e0d60a... |
| bluesky:patreonnsfw.bsky.social | patreonnsfw.bsky.social | blocked | a3d8c2029522fc68... |
| bluesky:spafed.bsky.social | spafed.bsky.social | blocked | 917b8a3e4a128d77... |
| buffer:buffer1 | Substack, Twitter/X, LinkedIn | blocked | a34d06955a9f5bb5... |
| buffer:buffer2 | YouTube, Pinterest, TikTok | blocked | b4764d7866578187... |
| deviantart:FEDpromptly | FEDpromptly | blocked | 6bb2af7d9bc4f50c... |
| deviantart:patreonnsfw | patreonnsfw | blocked | 3f6290b04aec56c9... |
| discord:token-town-bot | token-town bot | blocked | 9ab864a72cd9487e... |
| discord:webhook | webhook (channel in config) | blocked | f5b5faebdef2d348... |
| fanvue | patreonplus | blocked | 3dda2b8aeec926aa... |
| farcaster | fid=3353993 | blocked | 3ec9569cc5f63f2b... |
| github:fedbot | FED-BOT | blocked | b143ee217859cba2... |
| github:museaibot | museaibot | blocked | 5d73afc7ccf03a42... |
| gitlab | fedpromptly | blocked | fd31bc049b2617d7... |
| mastodon | @fedpromptly3@mastodon.social | blocked | f9294a28539f98f8... |
| matrix | @fedpromptly:matrix.org | blocked | 28b2103f479bfd7d... |
| nerimity:bot | Muse3 | blocked | ff37a4fe26dc0be4... |
| pixelfed | Fedpromptly | blocked | d60edf322423b331... |
| slack | slack account | blocked | 4a779a4c5c1e2904... |
| stoat:webhook | webhook (channel in config) | blocked | 103c1ead849ab9d3... |
| telegram | https://t.me/Fedpromptly | blocked | e733851933b943ac... |
| tumblr | Fed-OS | blocked | ec82202a9da277ae... |
| whop:forum | whop business (id withheld) | blocked | 0697b50ddc6222e6... |
| wordpress | FedPromptly Poster | blocked | 52cf5eb86281327f... |
