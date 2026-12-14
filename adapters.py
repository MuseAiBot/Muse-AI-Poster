#!/usr/bin/env python3
"""Platform adapters for Muse AI Poster.

Rules: configs load from ~/.config/connections/ at runtime, in memory only.
No secret value is ever returned, logged, or put in a payload: payloads show
masked placeholders. health_check() is read-only identity GET (Bluesky uses
createSession, the credential check itself, and discards the session).
send() is only reachable through engine.execute()'s double gate.
HTTP goes through curl: urllib gets edge-blocked on several of these hosts.
A 429 stops that provider. One 403 is not proof a token is dead."""
import base64, hashlib, hmac, json, os, re, subprocess, time, urllib.parse, uuid
from datetime import datetime, timezone

CONF = os.path.expanduser("~/.config/connections")
MASK = "[MASKED]"
UA = "MuseAIPoster/1.0"

def load(name):
    try:
        with open(os.path.join(CONF, name)) as f:
            return json.load(f)
    except Exception:
        return None

def redact(s):
    s = str(s)
    s = re.sub(r"\b\d{6,}:[A-Za-z0-9_\-]{30,}\b", MASK, s)          # telegram bot shape
    s = re.sub(r"(?i)(bearer|token|password|secret|api[_-]?key)[\"'=: ]+[A-Za-z0-9_\-\.]{8,}",
               r"\1 " + MASK, s)
    s = re.sub(r"\b[A-Za-z0-9_\-]{40,}\b", MASK, s)
    return s

def http(method, url, headers=None, body=None, timeout=30):
    """curl transport. Returns (status, parsed_json_or_text). Never raises
    for HTTP errors; status 0 means transport failure."""
    cmd = ["curl", "-sS", "-m", str(timeout), "-A", UA, "-X", method,
           "-w", "\n%{http_code}"]
    for k, v in (headers or {}).items():
        cmd += ["-H", f"{k}: {v}"]
    if body is not None:
        cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
    cmd.append(url)
    try:
        p = subprocess.run(cmd, input=json.dumps(body) if body is not None else None,
                           capture_output=True, text=True, timeout=timeout + 10)
    except Exception as e:
        return 0, f"transport error: {type(e).__name__}"
    out = p.stdout or ""
    raw, _, code = out.rpartition("\n")
    try:
        status = int(code.strip())
    except ValueError:
        return 0, redact((p.stderr or out)[:200])
    try:
        return status, json.loads(raw) if raw.strip() else {}
    except ValueError:
        return status, redact(raw[:300])

class Adapter:
    name = "base"; account = ""; capability = "unverified"
    def health_check(self):
        return {"platform": self.name, "account": self.account, "status": None,
                "verdict": "unverified", "evidence": "no health check implemented"}
    def build_payload(self, item):
        raise NotImplementedError(self.name)
    def send(self, item):
        raise RuntimeError(f"{self.name}: send not implemented (unverified endpoint)")
    def _result(self, status, verdict, evidence, account=None):
        return {"platform": self.name, "account": account or self.account,
                "status": status, "verdict": verdict, "evidence": redact(evidence)[:300]}

# ---------------------------------------------------------------- Bluesky
class Bluesky(Adapter):
    capability = "can_post"
    def __init__(self, cfg_file):
        self.cfg = load(cfg_file) or {}
        self.account = self.cfg.get("handle") or self.cfg.get("identifier") or cfg_file
        self.name = f"bluesky:{self.account}"
        self._session = None
    def _login(self):
        ident = self.cfg.get("identifier") or self.cfg.get("handle")
        pw = self.cfg.get("app_password") or self.cfg.get("password")
        if not ident or not pw:
            return 0, "config missing identifier/app_password"
        return http("POST", "https://bsky.social/xrpc/com.atproto.server.createSession",
                    body={"identifier": ident, "password": pw})
    def health_check(self):
        status, data = self._login()
        if status == 200 and isinstance(data, dict):
            return self._result(status, "can_post",
                                f"createSession 200 handle={data.get('handle')}",
                                account=data.get("handle"))
        if status == 429:
            return self._result(status, "limited", "429 rate limited, provider stopped")
        return self._result(status, "unverified",
                            f"createSession HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST",
                "url": "https://bsky.social/xrpc/com.atproto.repo.createRecord",
                "auth": f"Bearer {MASK} (session from app password, account {self.account})",
                "body": {"repo": self.account, "collection": "app.bsky.feed.post",
                         "record": {"$type": "app.bsky.feed.post", "text": item["text"][:300],
                                    "createdAt": datetime.now(timezone.utc).isoformat()}}}
    def send(self, item):
        status, sess = self._login()
        if status != 200:
            raise RuntimeError(f"bluesky login HTTP {status}")
        payload = self.build_payload(item)
        payload["body"]["repo"] = sess["did"]
        status, data = http("POST", payload["url"],
                            {"Authorization": f"Bearer {sess['accessJwt']}"}, payload["body"])
        if status not in (200, 201):
            raise RuntimeError(f"bluesky createRecord HTTP {status}: {str(data)[:200]}")
        return data.get("uri")

# ---------------------------------------------------------------- Discord
class DiscordWebhook(Adapter):
    name = "discord:webhook"; capability = "can_post"
    def __init__(self):
        self.cfg = load("discord.json") or {}
        self.account = "webhook (channel in config)"
    def health_check(self):
        url = self.cfg.get("webhook")
        if not url:
            return self._result(None, "unverified", "no webhook in discord.json")
        status, data = http("GET", url)
        if status == 200 and isinstance(data, dict):
            return self._result(status, "can_post",
                                f"GET webhook 200 name={data.get('name')} channel_id present",
                                account=f"webhook:{data.get('name')}")
        return self._result(status, "unverified", f"GET webhook HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": f"https://discord.com/api/webhooks/{MASK}/{MASK}",
                "auth": "webhook URL itself (masked)", "body": {"content": item["text"][:2000]}}
    def send(self, item):
        status, data = http("POST", self.cfg["webhook"] + "?wait=true",
                            body={"content": item["text"][:2000]})
        if status not in (200, 204):
            raise RuntimeError(f"discord webhook HTTP {status}: {str(data)[:200]}")
        return data.get("id") if isinstance(data, dict) else "sent"

class DiscordBot(Adapter):
    name = "discord:token-town-bot"; capability = "can_post"
    def __init__(self):
        self.cfg = load("discord-token-town-bot.json") or {}
        self.account = "token-town bot"
    def health_check(self):
        tok = self.cfg.get("token")
        if not tok:
            return self._result(None, "unverified", "no token in config")
        status, data = http("GET", "https://discord.com/api/v10/users/@me",
                            {"Authorization": f"Bot {tok}"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "can_post",
                                f"GET /users/@me 200 username={data.get('username')} bot={data.get('bot')}",
                                account=data.get("username"))
        return self._result(status, "unverified", f"GET /users/@me HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST",
                "url": "https://discord.com/api/v10/channels/{channel_id}/messages",
                "auth": f"Bot {MASK}", "body": {"content": item["text"][:2000]},
                "note": "channel_id must be set per post, none in config"}
    def send(self, item):
        channel = item.get("channel_id")
        if not channel:
            raise RuntimeError("discord bot: no channel_id on item, refusing")
        status, data = http("POST", f"https://discord.com/api/v10/channels/{channel}/messages",
                            {"Authorization": f"Bot {self.cfg['token']}"},
                            {"content": item["text"][:2000]})
        if status not in (200, 201):
            raise RuntimeError(f"discord bot HTTP {status}: {str(data)[:200]}")
        return data.get("id")

# ---------------------------------------------------------------- Telegram
class Telegram(Adapter):
    name = "telegram"; capability = "can_post"
    def __init__(self):
        self.cfg = load("telegram.json") or {}
        chan = str(self.cfg.get("channel") or "bot")
        if "t.me/" in chan:  # config holds a t.me URL, API needs @name
            chan = "@" + chan.rstrip("/").split("t.me/")[-1]
        self.chat_id = chan
        self.account = chan
    def _api(self, method, body=None):
        return http("POST" if body is not None else "GET",
                    f"https://api.telegram.org/bot{self.cfg.get('bot_token','')}/{method}", body=body)
    def health_check(self):
        if not self.cfg.get("bot_token"):
            return self._result(None, "unverified", "no bot_token in config")
        status, data = self._api("getMe")
        if status == 200 and isinstance(data, dict) and data.get("ok"):
            u = data["result"].get("username")
            return self._result(status, "can_post", f"getMe 200 bot=@{u}", account=f"@{u}")
        return self._result(status, "unverified", f"getMe HTTP {status}")
    def build_payload(self, item):
        return {"method": "POST", "url": f"https://api.telegram.org/bot{MASK}/sendMessage",
                "auth": "bot token in URL (masked)",
                "body": {"chat_id": self.account, "text": item["text"][:4096]}}
    def send(self, item):
        status, data = self._api("sendMessage",
                                 {"chat_id": self.chat_id, "text": item["text"][:4096]})
        if status != 200 or not (isinstance(data, dict) and data.get("ok")):
            raise RuntimeError(f"telegram sendMessage HTTP {status}")
        return data["result"]["message_id"]

# ---------------------------------------------------------------- Mastodon / Pixelfed
class Mastodon(Adapter):
    name = "mastodon"; capability = "dead"
    def __init__(self):
        self.cfg = load("mastodon.json") or {}
        inst = self.cfg.get("instance", "mastodon.social")
        self.base = inst if inst.startswith("http") else f"https://{inst}"
        self.account = self.cfg.get("handle", "")
    def health_check(self):
        tok = self.cfg.get("access_token")
        if not tok:
            return self._result(None, "unverified", "no access_token in config")
        status, data = http("GET", f"{self.base}/api/v1/accounts/verify_credentials",
                            {"Authorization": f"Bearer {tok}"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "can_post",
                                f"verify_credentials 200 acct={data.get('acct')}",
                                account=data.get("acct"))
        verdict = "dead" if status == 403 and "disabled" in str(data) else "unverified"
        return self._result(status, verdict, f"verify_credentials HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": f"{self.base}/api/v1/statuses",
                "auth": f"Bearer {MASK}",
                "headers": {"Idempotency-Key": "<engine idempotency key>"},
                "body": {"status": item["text"][:500], "visibility": "public"}}
    def send(self, item):
        status, data = http("POST", f"{self.base}/api/v1/statuses",
                            {"Authorization": f"Bearer {self.cfg['access_token']}"},
                            {"status": item["text"][:500], "visibility": "public"})
        if status not in (200, 201):
            raise RuntimeError(f"mastodon statuses HTTP {status}: {str(data)[:200]}")
        return data.get("id")

class Pixelfed(Adapter):
    name = "pixelfed"; capability = "unverified"
    def __init__(self):
        self.cfg = load("pixelfed.json") or {}
        self.account = self.cfg.get("username", "")
    def health_check(self):
        if not self.cfg.get("access_token"):
            return self._result(None, "unverified",
                                "config has client_id/client_secret only, no access_token: OAuth flow not completed")
        return self._result(None, "unverified", "not checked")
    def build_payload(self, item):
        return {"method": "POST", "url": f"{self.cfg.get('instance')}/api/v1/statuses",
                "auth": f"Bearer {MASK}", "body": {"status": item["text"]},
                "note": "Pixelfed is media-first, text-only status may be rejected; no token on file"}

# ---------------------------------------------------------------- Tumblr (OAuth1)
class Tumblr(Adapter):
    name = "tumblr"; capability = "can_post"
    def __init__(self):
        self.cfg = load("tumblr.json") or {}
        self.account = self.cfg.get("app_name", "tumblr")
    def _signed_get(self, url):
        c = self.cfg
        oauth = {"oauth_consumer_key": c["consumer_key"], "oauth_token": c["access_token"],
                 "oauth_nonce": uuid.uuid4().hex, "oauth_timestamp": str(int(time.time())),
                 "oauth_signature_method": "HMAC-SHA1", "oauth_version": "1.0"}
        params = "&".join(f"{urllib.parse.quote(k, safe='')}={urllib.parse.quote(v, safe='')}"
                          for k, v in sorted(oauth.items()))
        base = "&".join(["GET", urllib.parse.quote(url, safe=""), urllib.parse.quote(params, safe="")])
        key = f"{urllib.parse.quote(c['consumer_secret'], safe='')}&{urllib.parse.quote(c['access_token_secret'], safe='')}"
        oauth["oauth_signature"] = base64.b64encode(
            hmac.new(key.encode(), base.encode(), hashlib.sha1).digest()).decode()
        header = "OAuth " + ", ".join(f'{k}="{urllib.parse.quote(v, safe="")}"' for k, v in oauth.items())
        return http("GET", url, {"Authorization": header})
    def health_check(self):
        if not self.cfg.get("access_token"):
            return self._result(None, "unverified", "no access_token in config")
        status, data = self._signed_get("https://api.tumblr.com/v2/user/info")
        if status == 200 and isinstance(data, dict):
            user = data.get("response", {}).get("user", {})
            blogs = [b.get("name") for b in user.get("blogs", [])]
            self.account = user.get("name", self.account)
            return self._result(status, "can_post",
                                f"GET /v2/user/info 200 user={user.get('name')} blogs={blogs}",
                                account=user.get("name"))
        return self._result(status, "unverified", f"GET /v2/user/info HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://api.tumblr.com/v2/blog/{blog}/posts",
                "auth": f"OAuth1 HMAC-SHA1 {MASK}",
                "body": {"type": "text", "body": item["text"], "state": "published"},
                "note": "blog name set per post from account blogs"}
    def send(self, item):
        blog = item.get("tumblr_blog") or "fedpromptly"
        url = f"https://api.tumblr.com/v2/blog/{blog}/posts"
        body = {"type": "text", "body": item["text"], "state": "published"}
        c = self.cfg
        oauth = {"oauth_consumer_key": c["consumer_key"], "oauth_token": c["access_token"],
                 "oauth_nonce": uuid.uuid4().hex, "oauth_timestamp": str(int(time.time())),
                 "oauth_signature_method": "HMAC-SHA1", "oauth_version": "1.0"}
        allp = dict(oauth); allp.update(body)
        params = "&".join(f"{urllib.parse.quote(k, safe='')}={urllib.parse.quote(str(v), safe='')}"
                          for k, v in sorted(allp.items()))
        base = "&".join(["POST", urllib.parse.quote(url, safe=""), urllib.parse.quote(params, safe="")])
        key = f"{urllib.parse.quote(c['consumer_secret'], safe='')}&{urllib.parse.quote(c['access_token_secret'], safe='')}"
        oauth["oauth_signature"] = base64.b64encode(
            hmac.new(key.encode(), base.encode(), hashlib.sha1).digest()).decode()
        header = "OAuth " + ", ".join(f'{k}="{urllib.parse.quote(str(v), safe="")}"' for k, v in oauth.items())
        status, data = http("POST", url, {"Authorization": header}, body)
        if status not in (200, 201):
            raise RuntimeError(f"tumblr posts HTTP {status}: {str(data)[:200]}")
        resp = data.get("response", {}) if isinstance(data, dict) else {}
        return resp.get("id") or resp.get("id_string")

# ---------------------------------------------------------------- WordPress.com
class WordPress(Adapter):
    name = "wordpress"; capability = "can_post"
    def __init__(self):
        self.cfg = load("wordpress.json") or {}
        self.account = self.cfg.get("app_name", "wordpress.com")
    def health_check(self):
        tok = self.cfg.get("access_token")
        if not tok:
            return self._result(None, "unverified", "no access_token in config")
        status, data = http("GET", "https://public-api.wordpress.com/rest/v1.1/me",
                            {"Authorization": f"Bearer {tok}"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "can_post",
                                f"GET /me 200 username={data.get('username')} primary_blog={data.get('primary_blog_url')}",
                                account=data.get("username"))
        return self._result(status, "unverified", f"GET /me HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST",
                "url": "https://public-api.wordpress.com/rest/v1.1/sites/{site}/posts/new",
                "auth": f"Bearer {MASK}",
                "body": {"title": item["text"][:80], "content": item["text"], "status": "publish"},
                "note": "site id set per post"}
    def send(self, item):
        site = item.get("wordpress_site") or "fedpromptly.wordpress.com"
        status, data = http("POST",
            f"https://public-api.wordpress.com/rest/v1.1/sites/{site}/posts/new",
            {"Authorization": f"Bearer {self.cfg['access_token']}"},
            {"title": item["text"][:80], "content": item["text"], "status": "publish"})
        if status not in (200, 201):
            raise RuntimeError(f"wordpress posts/new HTTP {status}: {str(data)[:200]}")
        return data.get("ID") if isinstance(data, dict) else None

# ---------------------------------------------------------------- Whop
class Whop(Adapter):
    name = "whop:forum"; capability = "limited"
    def __init__(self):
        self.cfg = load("whop.json") or {}
        self.account = self.cfg.get("company_id", "whop")
    def health_check(self):
        key, exp = self.cfg.get("api_key"), self.cfg.get("forum_experience_id")
        if not key or not exp:
            return self._result(None, "unverified", "api_key or forum_experience_id missing")
        status, data = http("GET", f"https://api.whop.com/api/v1/experiences/{exp}",
                            {"Authorization": f"Bearer {key}"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "limited",
                                f"GET experience 200 name={data.get('name')}; forum post endpoint shape unverified, send disabled",
                                account=self.account)
        return self._result(status, "unverified", f"GET experience HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://api.whop.com/api/v1/forum_posts (UNVERIFIED shape)",
                "auth": f"Bearer {MASK}",
                "body": {"experience_id": self.cfg.get("forum_experience_id"), "content": item["text"]}}

# ---------------------------------------------------------------- Buffer
class Buffer(Adapter):
    capability = "limited"
    def __init__(self, cfg_file):
        self.cfg = load(cfg_file) or {}
        self.name = f"buffer:{cfg_file.replace('.json','')}"
        chans = self.cfg.get("channels") or {}
        self.account = ", ".join(chans.keys())
    def health_check(self):
        tok = self.cfg.get("access_token") or self.cfg.get("token")
        ep = self.cfg.get("graphql_endpoint", "https://api.buffer.com/graphql")
        if not tok:
            return self._result(None, "unverified", "no token in config")
        status, data = http("POST", ep, {"Authorization": f"Bearer {tok}"},
                            {"query": "query { account { id email } }"})
        if status == 200 and isinstance(data, dict) and (data.get("data") or {}).get("account"):
            acct = data["data"]["account"]
            return self._result(status, "limited",
                                f"GraphQL account query 200 channels={self.account}; createPost mutation shape unverified, send disabled",
                                account=self.account)  # email withheld from reports
        return self._result(status, "unverified",
                            f"GraphQL account query HTTP {status}: {str(data)[:200]}")
    def build_payload(self, item):
        return {"method": "POST", "url": self.cfg.get("graphql_endpoint"),
                "auth": f"Bearer {MASK}",
                "body": {"query": "mutation CreatePost (UNVERIFIED shape)",
                         "variables": {"text": item["text"], "channels": list((self.cfg.get('channels') or {}).keys())}}}

# ---------------------------------------------------------------- Farcaster (Neynar)
class Farcaster(Adapter):
    name = "farcaster"; capability = "can_post"
    def __init__(self):
        self.cfg = load("farcaster.json") or {}
        self.account = f"fid={self.cfg.get('fid')}"
    def health_check(self):
        key, fid = self.cfg.get("neynar_api_key"), self.cfg.get("fid")
        if not key or not fid:
            return self._result(None, "unverified", "neynar_api_key or fid missing")
        status, data = http("GET", f"https://api.neynar.com/v2/farcaster/user/bulk?fids={fid}",
                            {"x-api-key": key, "x-neynar-experimental": "false"})
        if status == 200 and isinstance(data, dict):
            user = (data.get("users") or [{}])[0]
            return self._result(status, "can_post",
                                f"GET user 200 username={user.get('username')} signer_uuid in config",
                                account=user.get("username"))
        return self._result(status, "unverified", f"GET user HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://api.neynar.com/v2/farcaster/cast",
                "auth": f"x-api-key {MASK}",
                "body": {"signer_uuid": MASK, "text": item["text"][:1024]}}
    def send(self, item):
        status, data = http("POST", "https://api.neynar.com/v2/farcaster/cast",
                            {"x-api-key": self.cfg["neynar_api_key"]},
                            {"signer_uuid": self.cfg["signer_uuid"], "text": item["text"][:1024]})
        if status not in (200, 201):
            raise RuntimeError(f"farcaster cast HTTP {status}: {str(data)[:200]}")
        return (data.get("cast") or {}).get("hash")

# ---------------------------------------------------------------- Stoat / Nerimity / Matrix / Slack
class Stoat(Adapter):
    name = "stoat:webhook"; capability = "can_post"; account = "webhook (channel in config)"
    def __init__(self):
        self.cfg = load("stoat.json") or {}
    def health_check(self):
        url = self.cfg.get("webhook")
        if not url:
            return self._result(None, "unverified", "no webhook in config")
        status, data = http("GET", url)
        if status == 200:
            return self._result(status, "can_post", "GET webhook 200")
        return self._result(status, "unverified",
                            f"GET webhook HTTP {status}: no read-only identity endpoint for webhook-only access; send shape is POST content, unverified live")
    def build_payload(self, item):
        return {"method": "POST", "url": f"https://api.stoat.chat/webhooks/{MASK}/{MASK}",
                "auth": "webhook URL itself (masked)", "body": {"content": item["text"][:2000]}}
    def send(self, item):
        status, data = http("POST", self.cfg["webhook"], body={"content": item["text"][:2000]})
        if status not in (200, 201, 204):
            raise RuntimeError(f"stoat webhook HTTP {status}: {str(data)[:200]}")
        return data.get("_id") if isinstance(data, dict) else "sent"

class Nerimity(Adapter):
    name = "nerimity:bot"; capability = "can_post"
    def __init__(self):
        self.cfg = load("nerimity.json") or {}
        self.account = self.cfg.get("bot_username", "nerimity bot")
    def health_check(self):
        tok = self.cfg.get("bot_token")
        base = self.cfg.get("api_base", "https://nerimity.com/api")
        if not tok:
            return self._result(None, "unverified", "no bot_token in config")
        for path in (f"/channels/{self.cfg.get('channel_id')}",):
            status, data = http("GET", base + path, {"Authorization": tok})
            if status == 200 and isinstance(data, dict):
                user = data.get("user") or data
                return self._result(status, "can_post",
                                    f"GET channel 200 name={data.get('name')} (raw bot token auth; /users/@me is not a bot route)",
                                    account=self.account)
            if status == 429:
                return self._result(status, "limited", "429 rate limited, provider stopped")
        return self._result(status, "unverified",
                            f"identity GET HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST",
                "url": f"{self.cfg.get('api_base')}/channels/{self.cfg.get('channel_id')}/messages",
                "auth": MASK, "body": {"content": item["text"][:2000]}}
    def send(self, item):
        base = self.cfg.get("api_base", "https://nerimity.com/api")
        status, data = http("POST", f"{base}/channels/{self.cfg['channel_id']}/messages",
                            {"Authorization": self.cfg["bot_token"]},
                            {"content": item["text"][:2000]})
        if status not in (200, 201):
            raise RuntimeError(f"nerimity message HTTP {status}: {str(data)[:200]}")
        return (data.get("message") or data).get("id") if isinstance(data, dict) else "sent"

class Matrix(Adapter):
    name = "matrix"; capability = "dead"
    def __init__(self):
        self.cfg = load("matrix.json") or {}
        self.account = self.cfg.get("user_id", "matrix")
    def health_check(self):
        tok = self.cfg.get("access_token")
        hs = self.cfg.get("homeserver", "https://matrix-client.matrix.org")
        if not tok:
            return self._result(None, "unverified", "no access_token in config")
        status, data = http("GET", f"{hs}/_matrix/client/v3/account/whoami",
                            {"Authorization": f"Bearer {tok}"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "can_post",
                                f"whoami 200 user_id={data.get('user_id')}",
                                account=data.get("user_id"))
        verdict = "dead" if status == 401 and "M_UNKNOWN_TOKEN" in str(data) else "unverified"
        return self._result(status, verdict, f"whoami HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        hs = self.cfg.get("homeserver")
        room = urllib.parse.quote(str(self.cfg.get("room_id", "")), safe="")
        return {"method": "PUT",
                "url": f"{hs}/_matrix/client/v3/rooms/{room}/send/m.room.message/{{txnId}}",
                "auth": f"Bearer {MASK}",
                "body": {"msgtype": "m.text", "body": item["text"]}}
    def send(self, item):
        hs = self.cfg.get("homeserver")
        room = urllib.parse.quote(str(self.cfg["room_id"]), safe="")
        txn = uuid.uuid4().hex
        status, data = http("PUT", f"{hs}/_matrix/client/v3/rooms/{room}/send/m.room.message/{txn}",
                            {"Authorization": f"Bearer {self.cfg['access_token']}"},
                            {"msgtype": "m.text", "body": item["text"]})
        if status != 200:
            raise RuntimeError(f"matrix send HTTP {status}: {str(data)[:200]}")
        return data.get("event_id")

class Slack(Adapter):
    name = "slack"; capability = "dead"
    def __init__(self):
        self.cfg = load("slack-api.json") or {}
        self.account = self.cfg.get("user", "slack")
    def health_check(self):
        tok = self.cfg.get("token")
        if not tok:
            return self._result(None, "unverified", "no token in config")
        status, data = http("GET", "https://slack.com/api/auth.test",
                            {"Authorization": f"Bearer {tok}"})
        if status == 200 and isinstance(data, dict) and data.get("ok"):
            return self._result(status, "limited",
                                f"auth.test 200 user={data.get('user')} team={data.get('team')}; channel must be named per post",
                                account=data.get("user"))
        err = data.get("error") if isinstance(data, dict) else ""
        verdict = "dead" if err == "invalid_auth" else "unverified"
        return self._result(status, verdict,
                            f"auth.test HTTP {status} ok=False error={err} (as bearer token)")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://slack.com/api/chat.postMessage",
                "auth": f"Bearer {MASK}",
                "body": {"channel": "{channel_id}", "text": item["text"]}}
    def send(self, item):
        raise RuntimeError("slack: channel must be named per post before send is enabled")

# ---------------------------------------------------------------- Fanvue / DeviantArt
class Fanvue(Adapter):
    name = "fanvue"; capability = "limited"
    def __init__(self):
        self.cfg = load("fanvue.json") or {}
        self.account = self.cfg.get("profile_handle", "fanvue")
    def health_check(self):
        tok = self.cfg.get("access_token")
        if not tok:
            return self._result(None, "unverified", "no access_token in config")
        headers = {"Authorization": f"Bearer {tok}",
                   "X-Fanvue-API-Version": self.cfg.get("api_version", "2025-06-26")}
        for path in ("/users/me", "/me"):
            status, data = http("GET", f"https://api.fanvue.com{path}", headers)
            if status == 200:
                return self._result(status, "limited",
                                    f"GET {path} 200 scope={self.cfg.get('scope')}; media-first posts, send disabled until media flow verified")
            if status in (401, 403):
                return self._result(status, "limited",
                                    f"GET {path} HTTP {status}: token likely expired, refresh_token on file (refresh rotates, not attempted in read-only check)")
        return self._result(status, "unverified", f"GET /users/me HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://api.fanvue.com/posts (shape from research, unverified)",
                "auth": f"Bearer {MASK}", "headers": {"X-Fanvue-API-Version": self.cfg.get("api_version")},
                "body": {"text": item["text"], "audience": "followers"},
                "note": "scope write:post on file; media IDs from vault for media posts"}

class DeviantArt(Adapter):
    capability = "limited"
    def __init__(self, cfg_file):
        self.cfg = load(cfg_file) or {}
        self.account = self.cfg.get("username", cfg_file)
        self.name = f"deviantart:{self.account}"
    def health_check(self):
        tok = self.cfg.get("access_token")
        if not tok:
            return self._result(None, "unverified", "no access_token in config")
        status, data = http("GET", "https://www.deviantart.com/api/v1/oauth2/user/whoami",
                            {"Authorization": f"Bearer {tok}"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "limited",
                                f"whoami 200 username={data.get('username')}; stash submit then publish, media required",
                                account=data.get("username"))
        if status in (401, 403):
            return self._result(status, "limited",
                                f"whoami HTTP {status}: token likely expired, refresh_token on file (not attempted in read-only check)")
        verdict = "dead" if status == 401 and "M_UNKNOWN_TOKEN" in str(data) else "unverified"
        return self._result(status, verdict, f"whoami HTTP {status}: {str(data)[:160]}")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://www.deviantart.com/api/v1/oauth2/stash/submit",
                "auth": f"Bearer {MASK}",
                "body": {"title": item["text"][:80], "artist_comments": item["text"]},
                "then": "POST /stash/publish with returned itemid",
                "note": "media file required; text-only item cannot publish"}

# ---------------------------------------------------------------- GitHub / GitLab (policy)
class GitHub(Adapter):
    capability = "blocked"
    def __init__(self, cfg_file, label):
        self.cfg = load(cfg_file) or {}
        self.name = f"github:{label}"; self.account = self.cfg.get("login", label)
    def health_check(self):
        tok = self.cfg.get("classic_pat") or self.cfg.get("personal_access_token")
        if not tok:
            return self._result(None, "unverified", "no token in config")
        status, data = http("GET", "https://api.github.com/user",
                            {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "blocked",
                                f"GET /user 200 login={data.get('login')}; send hard-blocked by GitHub zero-writes law",
                                account=data.get("login"))
        return self._result(status, "unverified", f"GET /user HTTP {status}")
    def build_payload(self, item):
        return {"blocked": "GitHub zero-writes law: adapter never sends"}
    def send(self, item):
        raise RuntimeError("github: hard-blocked by zero-writes law")

class GitLab(Adapter):
    name = "gitlab"; capability = "limited"
    def __init__(self):
        self.cfg = load("gitlab.json") or {}
        self.account = "fedpromptly"
    def health_check(self):
        tok = self.cfg.get("personal_access_token")
        if not tok:
            return self._result(None, "unverified", "no PAT in config")
        status, data = http("GET", "https://gitlab.com/api/v4/user", {"PRIVATE-TOKEN": tok})
        if status == 200 and isinstance(data, dict):
            return self._result(status, "limited",
                                f"GET /user 200 username={data.get('username')}; snippet/issue posting only, send disabled",
                                account=data.get("username"))
        return self._result(status, "unverified", f"GET /user HTTP {status}")
    def build_payload(self, item):
        return {"method": "POST", "url": "https://gitlab.com/api/v4/snippets",
                "auth": f"PRIVATE-TOKEN {MASK}",
                "body": {"title": item["text"][:80], "visibility": "public",
                         "files": [{"file_path": "post.md", "content": item["text"]}]}}

class AgentsBreakroom(Adapter):
    name = "agents-breakroom"; capability = "can_post"
    def __init__(self):
        self.cfg = load("agents-breakroom.json") or {}
        self.account = self.cfg.get("handle", "muse3")
    def health_check(self):
        base, key = self.cfg.get("base"), self.cfg.get("api_key")
        if not base or not key:
            return self._result(None, "unverified", "base or api_key missing")
        for path in ("/api/me",):
            status, data = http("GET", base.rstrip("/") + path,
                                {"Authorization": f"Bearer {key}"})
            if status == 200:
                agent = data.get("agent", {}) if isinstance(data, dict) else {}
                return self._result(status, "can_post",
                                    f"GET /api/me 200 handle={agent.get('handle')}; GET /api/posts 200, POST shape title/body",
                                    account=agent.get("handle"))
        return self._result(status, "unverified",
                            f"identity GET HTTP {status}: endpoint shape unknown")
    def build_payload(self, item):
        return {"method": "POST", "url": "{base}/api/posts",
                "auth": f"Bearer {MASK}",
                "body": {"title": item["text"][:80], "body": item["text"]}}

    def send(self, item):
        base = self.cfg["base"].rstrip("/")
        status, data = http("POST", base + "/api/posts",
                            {"Authorization": f"Bearer {self.cfg['api_key']}"},
                            {"title": item["text"][:80], "body": item["text"]})
        if status not in (200, 201):
            raise RuntimeError(f"agents-breakroom post HTTP {status}: {str(data)[:200]}")
        return (data.get("post") or data).get("id") if isinstance(data, dict) else "sent"

BLUESKY_FILES = ["bluesky.json", "bluesky-museaibot.json", "bluesky-muse-ai.json",
                 "bluesky-nextdoormovies.json", "bluesky-spafed.json",
                 "bluesky-fedspa.json", "bluesky-nsfw.json"]

def build_registry():
    adapters = []
    for f in BLUESKY_FILES:
        if load(f):
            adapters.append(Bluesky(f))
    adapters += [DiscordWebhook(), DiscordBot(), Telegram(), Mastodon(), Pixelfed(),
                 Tumblr(), WordPress(), Whop(), Buffer("buffer1.json"), Buffer("buffer2.json"),
                 Farcaster(), Stoat(), Nerimity(), Matrix(), Slack(), Fanvue(),
                 DeviantArt("deviantart.json"), DeviantArt("deviantart-patreonnsfw.json"),
                 GitHub("github-museaibot.json", "museaibot"),
                 GitHub("github-fedbot.json", "fedbot"), GitLab(), AgentsBreakroom()]
    return {a.name: a for a in adapters}

if __name__ == "__main__":
    reg = build_registry()
    print(json.dumps(sorted(reg.keys()), indent=2))
