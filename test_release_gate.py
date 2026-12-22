"""Tests for the dashboard's release policy."""

import unittest

from release_gate import load_run, ready_to_release


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        build, policy = load_run()
        self.results = build["results"]
        self.required = policy["required"]
        self.all_pass = [dict(row, status="PASS") for row in self.results]

    def test_saved_run_with_skipped_required_test_blocks_release(self):
        self.assertFalse(ready_to_release(self.results, self.required))

    def test_all_required_pass(self):
        self.assertTrue(ready_to_release(self.all_pass, self.required))

    def test_failure_blocks_release(self):
        self.all_pass[0]["status"] = "FAIL"
        self.assertFalse(ready_to_release(self.all_pass, self.required))

    def test_missing_result_blocks_release(self):
        self.assertFalse(ready_to_release(self.all_pass[1:], self.required))

    def test_duplicate_result_blocks_release(self):
        self.assertFalse(ready_to_release(self.all_pass * 2, self.required))
