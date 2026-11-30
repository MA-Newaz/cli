"""Shared helpers for legacy session layout processors.

Extracted to remove duplicated old-layout detection and warning assembly
between cookie and header migration modules (Case Study #3 Clone-1).
"""
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from httpie.sessions import Session


def is_old_dict_layout(value: Any) -> bool:
    """Return True when a session field still uses the legacy dict layout."""
    return isinstance(value, dict)


def emit_legacy_warning(
    session: 'Session',
    *,
    base_warning: str,
    named_sessions_extra: str,
    link: str,
) -> None:
    """Assemble and emit a legacy-layout warning for the current session."""
    warning = base_warning.format(
        hostname=session.bound_host,
        session_id=session.session_id,
    )
    if not session.is_anonymous:
        warning += named_sessions_extra
    warning += link
    session.warn_legacy_usage(warning)
