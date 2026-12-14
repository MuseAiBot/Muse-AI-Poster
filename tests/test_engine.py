import os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import Engine, idempotency_key

class FakeAdapter:
    def __init__(self, name="fake", fail=False):
        self.name = name; self.account = "fake-acct"; self.fail = fail; self.sent = []
    def build_payload(self, item):
        return {"method": "POST", "url": "https://example.invalid/post",
                "auth": "Bearer [MASKED]", "body": {"text": item["text"]}}
    def send(self, item):
        if self.fail:
            raise RuntimeError("boom")
        self.sent.append(item["id"])
        return "remote-123"

def make(fail=False):
    fd, path = tempfile.mkstemp(suffix=".db"); os.close(fd); os.unlink(path)
    fake = FakeAdapter(fail=fail)
    return Engine(path, {"fake": fake}), fake, path

def test_idempotency_key_stable_and_unique():
    k1 = idempotency_key(1, "fake", "a", "hello")
    assert k1 == idempotency_key(1, "fake", "a", "hello")
    assert k1 != idempotency_key(1, "other", "a", "hello")
    assert k1 != idempotency_key(2, "fake", "a", "hello")
    assert k1 != idempotency_key(1, "fake", "a", "different")

def test_dry_run_sends_nothing():
    eng, fake, path = make()
    item_id = eng.add_item("hello world", ["fake"])
    out = eng.dry_run(item_id)
    assert fake.sent == []
    assert out["fake"]["body"]["text"] == "hello world"
    assert eng.get_item(item_id)["targets"][0]["state"] == "dry_run_ok"
    assert eng.posted_log() == []
    eng.close(); os.unlink(path)

def test_execute_gate_blocks_without_flag_and_without_order():
    eng, fake, path = make()
    item_id = eng.add_item("hello", ["fake"])
    # no flag, no order
    assert "blocked" in eng.execute(item_id, execute_flag=False)["fake"]
    # flag but no recorded order
    assert "blocked" in eng.execute(item_id, execute_flag=True)["fake"]
    assert fake.sent == []
    # order recorded but no flag
    eng.record_order(item_id, "order-1", "Git-FED")
    assert "blocked" in eng.execute(item_id, execute_flag=False)["fake"]
    assert fake.sent == []
    eng.close(); os.unlink(path)

def test_execute_with_flag_and_order_posts_once_no_resend():
    eng, fake, path = make()
    item_id = eng.add_item("hello", ["fake"])
    eng.record_order(item_id, "order-2", "Git-FED")
    assert eng.execute(item_id, execute_flag=True)["fake"] == {"posted": "remote-123"}
    assert fake.sent == [item_id]
    # second execute refuses: no silent resend
    assert "blocked" in eng.execute(item_id, execute_flag=True)["fake"]
    assert fake.sent == [item_id]
    assert len(eng.posted_log()) == 1
    eng.close(); os.unlink(path)

def test_failed_is_loud_and_needs_explicit_retry():
    eng, fake, path = make(fail=True)
    item_id = eng.add_item("hello", ["fake"])
    eng.record_order(item_id, "order-3", "Git-FED")
    assert "failed" in eng.execute(item_id, execute_flag=True)["fake"]
    assert eng.get_item(item_id)["targets"][0]["state"] == "failed"
    # no automatic resend
    assert "blocked" in eng.execute(item_id, execute_flag=True)["fake"]
    assert eng.retry_failed(item_id) == 1
    assert eng.get_item(item_id)["targets"][0]["state"] == "queued"
    eng.close(); os.unlink(path)

def test_attempt_log_records_every_step():
    eng, fake, path = make()
    item_id = eng.add_item("hello", ["fake"])
    eng.dry_run(item_id)
    eng.execute(item_id, execute_flag=True)  # blocked, no order
    modes = [(a["mode"], a["result"]) for a in eng.attempts(item_id)]
    assert ("dry_run", "dry_run_ok") in modes
    assert ("execute", "blocked") in modes
    eng.close(); os.unlink(path)

def test_schedule_due():
    eng, fake, path = make()
    a = eng.add_item("now", ["fake"])
    b = eng.add_item("later", ["fake"], scheduled_at="2999-01-01T00:00:00+00:00")
    due = eng.due_items()
    assert a in due and b not in due
    eng.close(); os.unlink(path)
