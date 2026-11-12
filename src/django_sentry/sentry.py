"""Sentry initialization with sensible defaults for Django."""

from __future__ import annotations

import os
from typing import Any, Callable

import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration


def _resolve_dsn(dsn: str | None, secure_settings_module: str | None) -> str | None:
    """Resolve DSN from explicit arg, env var, or secure_settings module."""
    if dsn:
        return dsn
    env_dsn = os.environ.get("SENTRY_DSN")
    if env_dsn:
        return env_dsn
    if secure_settings_module:
        try:
            import importlib

            mod = importlib.import_module(secure_settings_module)
            return getattr(mod, "SENTRY_DSN", None)
        except ImportError:
            return None
    return None


def _resolve_environment(environment: str | None, debug: bool) -> str:
    if environment:
        return environment
    return "development" if debug else "production"


def init_sentry(
    *,
    dsn: str | None = None,
    secure_settings_module: str | None = None,
    debug: bool = False,
    environment: str | None = None,
    release: str | None = None,
    traces_sample_rate: float = 0.2,
    send_default_pii: bool = False,
    before_send: Callable[[dict[str, Any], dict[str, Any]], dict[str, Any] | None] | None = None,
    extra_integrations: list | None = None,
) -> bool:
    """Initialize Sentry for a Django project.

    Returns True if initialization happened, False if skipped (no DSN).
    """
    resolved_dsn = _resolve_dsn(dsn, secure_settings_module)
    if not resolved_dsn:
        return False

    resolved_env = _resolve_environment(environment, debug)
    integrations = [DjangoIntegration()]
    if extra_integrations:
        integrations.extend(extra_integrations)

    sentry_sdk.init(
        dsn=resolved_dsn,
        integrations=integrations,
        environment=resolved_env,
        release=release,
        traces_sample_rate=traces_sample_rate,
        send_default_pii=send_default_pii,
        before_send=before_send,
    )
    return True
