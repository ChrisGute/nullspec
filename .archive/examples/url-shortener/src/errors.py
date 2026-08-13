# @generated from spec: (none yet — this is the pre-implementation stub)
# Regenerated fresh, independent of the file this replaces (deleted for the
# regeneration stress test — see JOURNAL.md).

from __future__ import annotations


class ValidationError(Exception):
    """Raised when an input violates a BOUNDARY assertion."""


class NotFoundError(Exception):
    """Raised when resolve() is given a code with no store entry."""
