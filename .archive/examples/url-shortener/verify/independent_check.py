"""Independent verification pass — Verify stage.

Deliberately does NOT import or reuse anything from tests/. Re-derives a
handful of checks directly from the .spec.yaml assertions, treating src/ as
a black box called only through its public Shortener/InMemoryCodeStore API.
This is the closest approximation to "the thing that checks is never the
thing that generated" achievable within a single agent session — see the
Verify section of JOURNAL.md for why this still falls short of the
principle's actual bar.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from code_store import InMemoryCodeStore  # noqa: E402
from errors import NotFoundError, ValidationError  # noqa: E402
from shortener_core import Shortener  # noqa: E402

results: list[tuple[str, bool, str]] = []


def check(assertion_id: str, condition: bool, detail: str = "") -> None:
    results.append((assertion_id, condition, detail))


# SHORT.GWT.happy-path-roundtrip
s = Shortener(InMemoryCodeStore())
code = s.shorten("https://example.org/verify")
check("SHORT.GWT.happy-path-roundtrip", s.resolve(code) == "https://example.org/verify")

# SHORT.GWT.code-format
check("SHORT.GWT.code-format", len(code) == 7 and code.isalnum())

# SHORT.NEVER.non-http-scheme-accepted
try:
    s.shorten("javascript:alert(1)")
    check("SHORT.NEVER.non-http-scheme-accepted", False, "did not raise")
except ValidationError:
    check("SHORT.NEVER.non-http-scheme-accepted", True)
except Exception as exc:  # noqa: BLE001
    check("SHORT.NEVER.non-http-scheme-accepted", False, f"wrong exception type: {exc!r}")

# SHORT.BND.input-edge-cases (empty url)
try:
    s.shorten("")
    check("SHORT.BND.input-edge-cases (empty)", False, "did not raise")
except ValidationError:
    check("SHORT.BND.input-edge-cases (empty)", True)

# SHORT.GWT.resolve-unknown-code
try:
    s.resolve("qqqqqqq")
    check("SHORT.GWT.resolve-unknown-code", False, "did not raise")
except NotFoundError:
    check("SHORT.GWT.resolve-unknown-code", True)
except ValidationError as exc:
    check("SHORT.GWT.resolve-unknown-code", False, f"raised ValidationError instead: {exc!r}")

# STORE.NEVER.silent-overwrite-on-collision
store = InMemoryCodeStore()
store.set("fixedcd", "https://a.example")
overwritten = store.set("fixedcd", "https://b.example")
check(
    "STORE.NEVER.silent-overwrite-on-collision",
    overwritten is False and store.get("fixedcd") == "https://a.example",
)

# Independent re-derivation the original harness DIDN'T cover:
# what does shorten() do with a url that is exactly at the 2048 boundary
# (not over it)? The spec's BND case only says ">2048 raises" — it never
# says what happens AT exactly 2048. Checking it here surfaces that this
# was never pinned down.
boundary_url = "https://example.com/" + ("a" * (2048 - len("https://example.com/")))
assert len(boundary_url) == 2048
try:
    boundary_code = s.shorten(boundary_url)
    check("SHORT.BND.exactly-2048-chars (undocumented case)", True, f"accepted, code={boundary_code}")
except ValidationError:
    check("SHORT.BND.exactly-2048-chars (undocumented case)", True, "rejected")

print(f"{'ASSERTION':<55} {'RESULT':<6} DETAIL")
all_ok = True
for assertion_id, ok, detail in results:
    print(f"{assertion_id:<55} {'OK' if ok else 'FAIL':<6} {detail}")
    all_ok = all_ok and ok

print()
print("ALL PASS" if all_ok else "AT LEAST ONE FAILURE")
sys.exit(0 if all_ok else 1)
