"""Reusable Sentry initialization for Django projects."""

from .sentry import init_sentry

__all__ = ["init_sentry"]
__version__ = "0.1.0"
