# django-placeholder-indexer

Reusable Django app exposing a placeholder `POST /index` endpoint with `django-ninja`.

## Install

Add the app to your Django project dependencies, then include it in `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...,
    "django_placeholder_indexer",
]
```

Register the router on your `NinjaAPI` instance:

```python
from ninja import NinjaAPI

from django_placeholder_indexer.api import mount_index_routes

api = NinjaAPI()
mount_index_routes(api)
```

That exposes `POST /index`.
