import json
import unittest

from scripts.replay import ROOT, review


class ReplayTests(unittest.TestCase):
    def setUp(self):
        sample = json.loads((ROOT / "examples/replay.json").read_text(encoding="utf-8"))
        self.event, self.job, self.seen = sample["event"], sample["job"], {}

    def test_retries_and_conflicts(self):
        self.assertEqual(review(self.event, self.job, self.seen), "eligible")
        self.assertEqual(review(self.event, self.job, self.seen), "duplicate")
        changed = dict(self.event, created_at="2026-12-05T12:01:00Z")
        self.assertEqual(review(changed, self.job, self.seen), "event_conflict")
        self.assertEqual(review(self.event, self.job, self.seen), "duplicate")

    def test_rejections_do_not_claim_event(self):
        for key in ("tenant_id", "job_id", "actor_sub"):
            with self.subTest(key=key):
                job = {**self.job, key: "other"}
                self.assertEqual(review(self.event, job, self.seen), "owner_mismatch")
        self.assertEqual(review(self.event, None, self.seen), "job_missing")
        self.assertEqual(review({}, self.job, self.seen), "invalid_event")
        self.assertEqual(review(self.event, dict(self.job, tenant_active=False), self.seen), "inactive_tenant")
        self.assertFalse(self.seen)

    def test_equal_event_id_in_two_tenants(self):
        self.assertEqual(review(self.event, self.job, self.seen), "eligible")
        tenant = "b0d2b125-cf72-4086-bf89-7f9d677246d1"
        other = dict(self.event, tenant_id=tenant)
        self.assertEqual(review(other, dict(self.job, tenant_id=tenant), self.seen), "eligible")
        self.assertEqual(len(self.seen), 2)
