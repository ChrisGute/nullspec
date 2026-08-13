# @generated from spec: shortener.core.Shortener@0.1.0
# Regenerated fresh for the "code is disposable" stress test — deliberately
# uses a different approach (urllib.parse + secrets) than the version this
# replaces, to prove this is a real re-derivation from spec/shortener.core
# .spec.yaml, not a restore of the deleted file.

from __future__ import annotations

import secrets
import string
from urllib.parse import urlsplit

from code_store import InMemoryCodeStore
from errors import NotFoundError, ValidationError

_CODE_LENGTH = 7
_CODE_ALPHABET = string.ascii_letters + string.digits
_ALLOWED_SCHEMES = {"http", "https"}
_MAX_URL_LENGTH = 2048


def _validate_url(raw_url: str) -> str:
    candidate = raw_url.strip()
    if not candidate:
        raise ValidationError("url must not be empty")
    if len(candidate) > _MAX_URL_LENGTH:
        raise ValidationError(f"url exceeds {_MAX_URL_LENGTH} characters")

    parts = urlsplit(candidate)
    if parts.scheme.lower() not in _ALLOWED_SCHEMES or not parts.scheme:
        raise ValidationError("url must use the http or https scheme")
    if "://" not in candidate:
        raise ValidationError("url must use the http or https scheme")
    return candidate


def _validate_code(code: str) -> None:
    if len(code) != _CODE_LENGTH or not code.isalnum() or not code.isascii():
        raise ValidationError("code has an invalid format")


def _generate_code() -> str:
    return "".join(secrets.choice(_CODE_ALPHABET) for _ in range(_CODE_LENGTH))


class Shortener:
    """shortener.core.Shortener (spec/shortener.core.spec.yaml)."""

    def __init__(self, store: InMemoryCodeStore) -> None:
        self._store = store

    def shorten(self, url: str) -> str:
        validated_url = _validate_url(url)
        code = _generate_code()
        while not self._store.set(code, validated_url):
            code = _generate_code()
        return code

    def resolve(self, code: str) -> str:
        _validate_code(code)
        stored_url = self._store.get(code)
        if stored_url is None:
            raise NotFoundError(f"no url found for code {code!r}")
        return stored_url
