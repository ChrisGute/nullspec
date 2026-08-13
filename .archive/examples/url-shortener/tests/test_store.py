"""Harness for spec/store.interface.spec.yaml — shortener.core.CodeStore.

Every test name embeds its assertion ID, per the traceability convention
borrowed from research/old_draft/develop/references/testing.md.
"""
from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from code_store import InMemoryCodeStore  # noqa: E402


class TestCodeStore(unittest.TestCase):
    def test_STORE_GWT_set_then_get_returns_same_url(self) -> None:
        store = InMemoryCodeStore()
        store.set("abc1234", "https://example.com/a")
        self.assertEqual(store.get("abc1234"), "https://example.com/a")

    def test_STORE_GWT_get_unknown_code_returns_none(self) -> None:
        store = InMemoryCodeStore()
        self.assertIsNone(store.get("nope000"))

    def test_STORE_NEVER_silent_overwrite_on_collision(self) -> None:
        """SECURITY_CRITICAL"""
        store = InMemoryCodeStore()
        store.set("abc1234", "https://example.com/a")
        result = store.set("abc1234", "https://example.com/b")
        self.assertFalse(result)
        self.assertEqual(store.get("abc1234"), "https://example.com/a")

    def test_STORE_GWT_set_existing_code_returns_false(self) -> None:
        store = InMemoryCodeStore()
        store.set("abc1234", "https://example.com/a")
        self.assertFalse(store.set("abc1234", "https://example.com/b"))
        self.assertEqual(store.get("abc1234"), "https://example.com/a")


if __name__ == "__main__":
    unittest.main()
