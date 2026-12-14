#!/usr/bin/env python3
"""Muse AI Poster engine. Dry-run is the default and the only mode unless
BOTH gates pass: explicit execute flag AND a recorded per-post order
(order_ref + ordered_by + ordered_at) on the queue item. No silent resend:
posted/sending targets refuse, failed targets need an explicit retry call.
Secrets are read from ~/.config/connections/ at runtime by adapters and
never stored in the queue DB, logs, or payloads (payloads carry masked
placeholders only)."""
import argparse, hashlib, json, os, sqlite3, sys, time
from datetime import datetime, timezone

STATES = ("queued", "dry_run_ok", "sending", "posted", "failed", "blocked")
SCHEMA = """
CREATE TABLE IF NOT EXISTS items(
  id INTEGER PRIMARY KEY, text TEXT NOT NULL, media_json TEXT DEFAULT '[]',
  scheduled_at TEXT, order_ref TEXT, ordered_by TEXT, ordered_at TEXT,
  created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS targets(
  id INTEGER PRIMARY KEY, item_id INTEGER NOT NULL REFERENCES items(id),
  platform TEXT NOT NULL, account TEXT NOT NULL DEFAULT '',
  idempotency_key TEXT NOT NULL UNIQUE, state TEXT NOT NULL DEFAULT 'queued',
  remote_id TEXT, last_error TEXT, updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS attempts(
  id INTEGER PRIMARY KEY, target_id INTEGER, item_id INTEGER, platform TEXT,
  mode TEXT NOT NULL, result TEXT NOT NULL, detail TEXT, at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS posted_log(
  id INTEGER PRIMARY KEY, target_id INTEGER NOT NULL, platform TEXT NOT NULL,
  account TEXT, remote_id TEXT, idempotency_key TEXT NOT NULL, at TEXT NOT NULL);
"""

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def _parse_ts(v):
    if not v:
        return None
    try:
        d = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)

def idempotency_key(item_id, platform, account, text):
    h = hashlib.sha256()
    h.update(f"{item_id}|{platform}|{account}|{hashlib.sha256(text.encode()).hexdigest()}".encode())
    return h.hexdigest()

class BlockedError(RuntimeError):
    pass

class Engine:
    def __init__(self, db_path, adapters):
        self.db_path = db_path
        self.adapters = adapters  # dict name -> adapter (has .account, .build_payload, .send)
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        cols = [r[1] for r in self.conn.execute("PRAGMA table_info(items)")]
        if "channel_id" not in cols:
            self.conn.execute("ALTER TABLE items ADD COLUMN channel_id TEXT")
        self.conn.commit()

    def close(self):
        self.conn.close()

    def _attempt(self, target_id, item_id, platform, mode, result, detail=""):
        self.conn.execute(
            "INSERT INTO attempts(target_id,item_id,platform,mode,result,detail,at) VALUES(?,?,?,?,?,?,?)",
            (target_id, item_id, platform, mode, result, str(detail)[:500], now()))
        self.conn.commit()

    def add_item(self, text, platforms, scheduled_at=None, media=None,
                 order_ref=None, ordered_by=None, ordered_at=None, channel_id=None):
        if order_ref or ordered_by or ordered_at:
            raise ValueError("order must be recorded via record_order(), not add_item()")
        if not text or not str(text).strip() or not platforms:
            raise ValueError("text and at least one platform required")
        platforms = list(dict.fromkeys(platforms))  # dedupe, keep order
        try:
            cur = self.conn.execute(
                "INSERT INTO items(text,media_json,scheduled_at,order_ref,ordered_by,ordered_at,created_at,channel_id)"
                " VALUES(?,?,?,?,?,?,?,?)",
                (text, json.dumps(media or []), scheduled_at, None, None, None, now(), channel_id))
            item_id = cur.lastrowid
            for platform in platforms:
                adapter = self.adapters.get(platform)
                account = getattr(adapter, "account", "") if adapter else ""
                key = idempotency_key(item_id, platform, account, text)
                self.conn.execute(
                    "INSERT INTO targets(item_id,platform,account,idempotency_key,state,updated_at)"
                    " VALUES(?,?,?,?, 'queued', ?)", (item_id, platform, account, key, now()))
            self.conn.commit()
        except Exception:
            self.conn.rollback()
            raise
        return item_id

    def record_order(self, item_id, order_ref, ordered_by):
        """Record the per-post order. Required before any execute."""
        order_ref = str(order_ref or "").strip()
        ordered_by = str(ordered_by or "").strip()
        if not order_ref or not ordered_by:
            raise ValueError("order_ref and ordered_by required, non-blank")
        if ordered_by.lower() not in ("git-fed", "gitfed"):
            raise ValueError("ordered_by must be Git-FED")
        cur = self.conn.execute("UPDATE items SET order_ref=?,ordered_by=?,ordered_at=? WHERE id=?",
                          (order_ref, ordered_by, now(), item_id))
        if cur.rowcount == 0:
            self.conn.rollback()
            raise KeyError(f"item {item_id} not found")
        self.conn.commit()

    def get_item(self, item_id):
        row = self.conn.execute("SELECT * FROM items WHERE id=?", (item_id,)).fetchone()
        if not row:
            raise KeyError(f"item {item_id} not found")
        item = dict(row)
        item["media"] = json.loads(item.pop("media_json") or "[]")
        item["targets"] = [dict(r) for r in self.conn.execute(
            "SELECT * FROM targets WHERE item_id=? ORDER BY id", (item_id,))]
        return item

    def due_items(self, at=None):
        at_dt = _parse_ts(at) or datetime.now(timezone.utc)
        rows = self.conn.execute(
            "SELECT DISTINCT i.id, i.scheduled_at FROM items i JOIN targets t ON t.item_id=i.id"
            " WHERE t.state IN ('queued','dry_run_ok') ORDER BY i.id")
        out = []
        for item_id, sched in rows:
            sched_dt = _parse_ts(sched)
            if sched is None or (sched_dt is not None and sched_dt <= at_dt):
                out.append(item_id)
        return out

    def _set_state(self, target_id, state, remote_id=None, error=None):
        assert state in STATES, state
        self.conn.execute(
            "UPDATE targets SET state=?,remote_id=COALESCE(?,remote_id),last_error=?,updated_at=? WHERE id=?",
            (state, remote_id, error, now(), target_id))
        self.conn.commit()

    def dry_run(self, item_id):
        """Build exact payloads, send nothing. Returns {platform: payload}."""
        item = self.get_item(item_id)
        out = {}
        for t in item["targets"]:
            if t["state"] in ("posted", "sending", "failed"):
                self._attempt(t["id"], item_id, t["platform"], "dry_run", "blocked",
                              f"state={t['state']}, refusing")
                out[t["platform"]] = {"blocked": f"already {t['state']}, explicit retry required" if t["state"]=="failed" else f"already {t['state']}"}
                continue
            adapter = self.adapters.get(t["platform"])
            if adapter is None:
                self._set_state(t["id"], "blocked", error="no adapter registered")
                self._attempt(t["id"], item_id, t["platform"], "dry_run", "blocked", "no adapter")
                out[t["platform"]] = {"blocked": "no adapter registered"}
                continue
            try:
                payload = adapter.build_payload(item)
            except Exception as e:  # loud, recorded
                self._set_state(t["id"], "failed", error=f"{type(e).__name__}: {e}")
                self._attempt(t["id"], item_id, t["platform"], "dry_run", "failed", str(e))
                out[t["platform"]] = {"failed": str(e)}
                continue
            self._set_state(t["id"], "dry_run_ok")
            self._attempt(t["id"], item_id, t["platform"], "dry_run", "dry_run_ok",
                          "payload built, nothing sent")
            out[t["platform"]] = payload
        return out

    def execute(self, item_id, execute_flag=False):
        """Real send. Blocked unless execute_flag is True AND recorded order.
        Terminal states are checked first and never overwritten by a gate
        miss: posted/sending/failed refuse, failed needs retry_failed()."""
        item = self.get_item(item_id)
        results = {}
        order_ok = bool(str(item.get("order_ref") or "").strip()
                        and str(item.get("ordered_by") or "").strip().lower() in ("git-fed", "gitfed")
                        and item.get("ordered_at"))
        gate_ok = bool(execute_flag is True and order_ok)
        sched_dt = _parse_ts(item.get("scheduled_at"))
        not_due = sched_dt is not None and sched_dt > datetime.now(timezone.utc)
        for t in item["targets"]:
            if t["state"] in ("posted", "sending", "failed"):
                reason = f"state={t['state']}, no silent resend"
                self._attempt(t["id"], item_id, t["platform"], "execute", "blocked", reason)
                results[t["platform"]] = {"blocked": reason}
                continue
            if not gate_ok:
                reason = ("execute flag missing" if execute_flag is not True
                          else "no recorded per-post order (order_ref/ordered_by/ordered_at)")
                self._set_state(t["id"], "blocked", error=reason)
                self._attempt(t["id"], item_id, t["platform"], "execute", "blocked", reason)
                results[t["platform"]] = {"blocked": reason}
                continue
            if not_due:
                reason = f"scheduled_at {item['scheduled_at']} not due yet"
                self._attempt(t["id"], item_id, t["platform"], "execute", "blocked", reason)
                results[t["platform"]] = {"blocked": reason}
                continue
            adapter = self.adapters.get(t["platform"])
            if adapter is None:
                self._set_state(t["id"], "blocked", error="no adapter registered")
                self._attempt(t["id"], item_id, t["platform"], "execute", "blocked", "no adapter")
                results[t["platform"]] = {"blocked": "no adapter registered"}
                continue
            capability = getattr(adapter, "capability", "can_post")
            if capability != "can_post":
                reason = f"capability={capability}, send disabled"
                self._set_state(t["id"], "blocked", error=reason)
                self._attempt(t["id"], item_id, t["platform"], "execute", "blocked", reason)
                results[t["platform"]] = {"blocked": reason}
                continue
            self._set_state(t["id"], "sending")
            self._attempt(t["id"], item_id, t["platform"], "execute", "sending",
                          f"order_ref={item['order_ref']}")
            try:
                remote_id = adapter.send(item)
                if remote_id is None or str(remote_id).strip() == "":
                    raise RuntimeError("send returned no remote_id, treating as failed")
            except Exception as e:
                self._set_state(t["id"], "failed", error=f"{type(e).__name__}: {e}")
                self._attempt(t["id"], item_id, t["platform"], "execute", "failed", str(e))
                results[t["platform"]] = {"failed": str(e)}
                continue
            self._set_state(t["id"], "posted", remote_id=str(remote_id))
            self.conn.execute(
                "INSERT INTO posted_log(target_id,platform,account,remote_id,idempotency_key,at)"
                " VALUES(?,?,?,?,?,?)",
                (t["id"], t["platform"], t["account"], str(remote_id), t["idempotency_key"], now()))
            self.conn.commit()
            self._attempt(t["id"], item_id, t["platform"], "execute", "posted", f"remote_id={remote_id}")
            results[t["platform"]] = {"posted": str(remote_id)}
        return results

    def retry_failed(self, item_id):
        """Explicit human retry: failed -> queued. Never automatic."""
        cur = self.conn.execute(
            "UPDATE targets SET state='queued',last_error=NULL,updated_at=? WHERE item_id=? AND state='failed'",
            (now(), item_id))
        self.conn.commit()
        self._attempt(None, item_id, None, "retry", "requeued", f"{cur.rowcount} target(s)")
        return cur.rowcount

    def attempts(self, item_id=None):
        q = "SELECT * FROM attempts"
        args = ()
        if item_id is not None:
            q += " WHERE item_id=?"; args = (item_id,)
        return [dict(r) for r in self.conn.execute(q + " ORDER BY id", args)]

    def posted_log(self):
        return [dict(r) for r in self.conn.execute("SELECT * FROM posted_log ORDER BY id")]

def main(argv=None):
    from adapters import build_registry
    ap = argparse.ArgumentParser(description="Muse AI Poster engine (dry-run default)")
    ap.add_argument("--db", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "poster.db"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("text"); a.add_argument("--platforms", required=True)
    a.add_argument("--at", default=None); a.add_argument("--channel-id", default=None)
    d = sub.add_parser("dry-run"); d.add_argument("item_id", type=int)
    o = sub.add_parser("record-order"); o.add_argument("item_id", type=int)
    o.add_argument("--order-ref", required=True); o.add_argument("--ordered-by", required=True)
    e = sub.add_parser("execute"); e.add_argument("item_id", type=int)
    e.add_argument("--execute", action="store_true",
                   help="required, plus a recorded per-post order, or nothing sends")
    sub.add_parser("due"); sub.add_parser("posted-log")
    args = ap.parse_args(argv)
    eng = Engine(args.db, build_registry())
    try:
        if args.cmd == "add":
            print(eng.add_item(args.text, [p.strip() for p in args.platforms.split(",") if p.strip()],
                               scheduled_at=args.at, channel_id=args.channel_id))
        elif args.cmd == "dry-run":
            print(json.dumps(eng.dry_run(args.item_id), indent=2, default=str))
        elif args.cmd == "record-order":
            eng.record_order(args.item_id, args.order_ref, args.ordered_by); print("order recorded")
        elif args.cmd == "execute":
            print(json.dumps(eng.execute(args.item_id, execute_flag=args.execute), indent=2))
        elif args.cmd == "due":
            print(json.dumps(eng.due_items()))
        elif args.cmd == "posted-log":
            print(json.dumps(eng.posted_log(), indent=2))
    finally:
        eng.close()
    return 0

if __name__ == "__main__":
    sys.exit(main())
