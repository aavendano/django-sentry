"""Basic tests for django_sentry.init_sentry."""

import pytest

from django_sentry import init_sentry


def test_init_sentry_no_dsn_returns_false(monkeypatch):
    monkeypatch.delenv("SENTRY_DSN", raising=False)
    assert init_sentry(debug=True) is False


def test_init_sentry_from_env(monkeypatch, mocker):
    monkeypatch.setenv("SENTRY_DSN", "https://example@o0.ingest.sentry.io/0")
    mock_init = mocker.patch("django_sentry.sentry.sentry_sdk.init")
    assert init_sentry(debug=True) is True
    mock_init.assert_called_once()
    kwargs = mock_init.call_args.kwargs
    assert kwargs["dsn"] == "https://example@o0.ingest.sentry.io/0"
    assert kwargs["environment"] == "development"
    assert kwargs["send_default_pii"] is False


def test_init_sentry_production_env(monkeypatch, mocker):
    monkeypatch.setenv("SENTRY_DSN", "https://example@o0.ingest.sentry.io/0")
    mock_init = mocker.patch("django_sentry.sentry.sentry_sdk.init")
    assert init_sentry(debug=False) is True
    assert mock_init.call_args.kwargs["environment"] == "production"


def test_init_sentry_explicit_dsn(mocker):
    mock_init = mocker.patch("django_sentry.sentry.sentry_sdk.init")
    assert init_sentry(dsn="https://explicit@o0.ingest.sentry.io/0", debug=True) is True
    assert mock_init.call_args.kwargs["dsn"] == "https://explicit@o0.ingest.sentry.io/0"


def test_init_sentry_secure_settings(mocker, tmp_path, monkeypatch):
    sec = tmp_path / "secure_settings.py"
    sec.write_text('SENTRY_DSN = "https://secure@o0.ingest.sentry.io/0"\n')
    monkeypatch.syspath_prepend(str(tmp_path))
    mock_init = mocker.patch("django_sentry.sentry.sentry_sdk.init")
    assert init_sentry(secure_settings_module="secure_settings", debug=True) is True
    assert mock_init.call_args.kwargs["dsn"] == "https://secure@o0.ingest.sentry.io/0"
