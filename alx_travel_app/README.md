# alx_travel_app_0x01 – Listings & Bookings API

This project adds Django REST Framework API endpoints for **Listing** and **Booking**
models, with full CRUD support and RESTful routes.

## Endpoints

All endpoints are exposed under the `/api/` prefix (once you include `listings.urls`
from your project `urls.py`):

- `GET /api/listings/` – list all listings
- `POST /api/listings/` – create a new listing
- `GET /api/listings/{id}/` – retrieve a single listing
- `PUT /api/listings/{id}/` – update a listing
- `PATCH /api/listings/{id}/` – partially update a listing
- `DELETE /api/listings/{id}/` – delete a listing

- `GET /api/bookings/` – list all bookings
- `POST /api/bookings/` – create a new booking
- `GET /api/bookings/{id}/` – retrieve a single booking
- `PUT /api/bookings/{id}/` – update a booking
- `PATCH /api/bookings/{id}/` – partially update a booking
- `DELETE /api/bookings/{id}/` – delete a booking

## Wiring URLs

In your project-level `urls.py` (e.g. `alx_travel_app/urls.py`), include:

```python
from django.urls import path, include

urlpatterns = [
    # ...
    path("api/", include("listings.urls")),
]
```

## Swagger / API Documentation

If you use `drf-yasg` for Swagger docs, a simple setup could look like:

```python
from django.urls import path, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="ALX Travel API",
        default_version="v1",
        description="API documentation for listings and bookings",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # ...
    re_path(r"^swagger(?P<format>\.json|\.yaml)$", schema_view.without_ui(cache_timeout=0), name="schema-json"),
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
]
```

## Testing the API

You can test the endpoints with Postman or `curl`:

```bash
# List all listings
curl http://localhost:8000/api/listings/

# Create a new listing (example JSON body)
curl -X POST http://localhost:8000/api/listings/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Beach house", "price": 120}'
```

Make sure you have migrations applied and some data in the database before testing.
