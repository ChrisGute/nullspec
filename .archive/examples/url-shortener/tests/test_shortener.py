"""Harness for spec/shortener.core.spec.yaml — shortener.core.Shortener.

Every test name embeds its assertion ID, per the traceability convention
borrowed from research/old_draft/develop/references/testing.md.
"""
from __future__ import annotations

import os
import re
import sys
import unittest
from unittest.mock import MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from code_store import InMemoryCodeStore  # noqa: E402
from errors import NotFoundError, ValidationError  # noqa: E402
from shortener_core import Shortener  # noqa: E402


class TestShortenerHappyPath(unittest.TestCase):
    def setUp(self) -> None:
        self.shortener = Shortener(InMemoryCodeStore())

    def test_SHORT_GWT_happy_path_roundtrip(self) -> None:
        url = "https://example.com/some/long/path?query=1"
        code = self.shortener.shorten(url)
        self.assertEqual(self.shortener.resolve(code), url)

    def test_SHORT_GWT_code_format(self) -> None:
        code = self.shortener.shorten("https://example.com/x")
        self.assertRegex(code, r"^[A-Za-z0-9]{7}$")

    def test_SHORT_GWT_same_url_shortened_twice(self) -> None:
        url = "https://example.com/y"
        code_a = self.shortener.shorten(url)
        code_b = self.shortener.shorten(url)
        # Disjunctive per spec: either the same code, or a new one that
        # still resolves correctly. Never an error.
        self.assertEqual(self.shortener.resolve(code_a), url)
        self.assertEqual(self.shortener.resolve(code_b), url)

    def test_SHORT_GWT_resolve_unknown_code(self) -> None:
        with self.assertRaises(NotFoundError):
            self.shortener.resolve("zzzzzzz")

    def test_SHORT_INV_every_issued_code_resolves(self) -> None:
        urls = [f"https://example.com/{i}" for i in range(25)]
        for url in urls:
            code = self.shortener.shorten(url)
            self.assertEqual(self.shortener.resolve(code), url)


class TestShortenerBoundaries(unittest.TestCase):
    def setUp(self) -> None:
        self.shortener = Shortener(InMemoryCodeStore())

    def test_SHORT_BND_empty_url(self) -> None:
        with self.assertRaises(ValidationError):
            self.shortener.shorten("")

    def test_SHORT_BND_no_scheme(self) -> None:
        with self.assertRaises(ValidationError):
            self.shortener.shorten("example.com/page")

    def test_SHORT_BND_url_too_long(self) -> None:
        long_url = "https://example.com/" + ("a" * 2048)
        with self.assertRaises(ValidationError):
            self.shortener.shorten(long_url)

    def test_SHORT_BND_resolve_invalid_code_chars(self) -> None:
        with self.assertRaises(ValidationError):
            self.shortener.resolve("has-dashes")


class TestShortenerNeverAndAdversarial(unittest.TestCase):
    """SECURITY_CRITICAL — generated from SHORT.NEVER.non-http-scheme-accepted."""

    def setUp(self) -> None:
        self.shortener = Shortener(InMemoryCodeStore())

    def test_SHORT_ADV_javascript_scheme_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            self.shortener.shorten("javascript:alert(1)")

    def test_SHORT_ADV_leading_whitespace_not_silently_reclassified(self) -> None:
        # Must not silently accept as a *different* scheme than it appears;
        # normalizing to http and accepting, or rejecting, are both fine.
        try:
            code = self.shortener.shorten("  http://evil.example/x")
        except ValidationError:
            return
        resolved = self.shortener.resolve(code)
        self.assertTrue(resolved.lower().startswith("http://"))

    def test_SHORT_ADV_mixed_case_scheme_accepted(self) -> None:
        code = self.shortener.shorten("HTTP://Example.com")
        self.assertEqual(self.shortener.resolve(code), "HTTP://Example.com")

    def test_SHORT_ADV_data_scheme_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            self.shortener.shorten("data:text/html,<script>alert(1)</script>")

    def test_SHORT_ADV_malformed_authority_handled_safely(self) -> None:
        try:
            self.shortener.shorten("http:///evil")
        except ValidationError:
            pass  # acceptable — rejected cleanly, not an unhandled exception


class TestShortenerCollision(unittest.TestCase):
    def test_SHORT_GWT_collision_triggers_retry(self) -> None:
        store = InMemoryCodeStore()
        shortener = Shortener(store)

        # Force the first generated code to always collide once, by
        # pre-populating the store with whatever code the generator would
        # produce first. We can't know that value without reading the
        # implementation, so instead we monkeypatch the store's set() to
        # reject the first attempt regardless of code, then allow the rest —
        # proving the Shortener retries rather than erroring.
        original_set = store.set
        calls = {"count": 0}

        def flaky_set(code: str, url: str) -> bool:
            calls["count"] += 1
            if calls["count"] == 1:
                return False  # simulate a collision on the first attempt
            return original_set(code, url)

        store.set = flaky_set  # type: ignore[assignment]

        url = "https://example.com/collision-test"
        code = shortener.shorten(url)
        self.assertGreaterEqual(calls["count"], 2)
        self.assertEqual(shortener.resolve(code), url)


if __name__ == "__main__":
    unittest.main()
