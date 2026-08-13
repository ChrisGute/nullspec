# @generated from spec: shortener.core.CodeStore@0.1.0
# Regenerated fresh for the "code is disposable" stress test — written
# without looking at the deleted version, from spec/store.interface.spec.yaml
# alone.

from __future__ import annotations


class InMemoryCodeStore:
    """In-memory implementation of the CodeStore interface (spec/store.interface.spec.yaml)."""

    def __init__(self) -> None:
        self._mapping: dict[str, str] = {}

    def get(self, code: str) -> str | None:
        return self._mapping.get(code, None)

    def set(self, code: str, url: str) -> bool:
        already_bound = code in self._mapping
        if already_bound:
            return False
        self._mapping[code] = url
        return True
