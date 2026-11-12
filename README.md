# django-sentry

Reusable Sentry initialization for Django projects. One function, sensible defaults, zero project-specific coupling.

## Install

```bash
pip install django-sentry
# or from this repo:
pip install -e .
```

## Usage

In your Django `settings.py`, as early as possible:

```python
from django_sentry import init_sentry

init_sentry(
    debug=DEBUG,
    secure_settings_module="myproject.secure_settings",  # optional fallback
    release=os.environ.get("GIT_SHA"),                   # optional
)
```

## How it resolves the DSN

1. Explicit `dsn` argument
2. `SENTRY_DSN` environment variable
3. `SENTRY_DSN` attribute from `secure_settings_module`

If none is found, initialization is skipped silently (returns `False`).

## Defaults

- **environment**: `development` when `debug=True`, `production` otherwise
- **traces_sample_rate**: `0.2`
- **send_default_pii**: `False`
- **DjangoIntegration**: always included

## Testing

```bash
pip install -e ".[dev]"
pytest
```
