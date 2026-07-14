"""
ROOT URL CONFIGURATION

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------
Defines the entry point for URL routing in the Django application.

All incoming HTTP requests are first resolved here, then
delegated to application-level URL configurations.
"""

from django.urls import path, include


# -------------------------------------------------------------------
# URL PATTERNS
# -------------------------------------------------------------------

"""
urlpatterns

Ordered list of route mappings.

Each pattern:
    path(route, destination)

In this project:
- The empty path ("") routes all requests to constraint_app
"""
urlpatterns = [
    path("", include("GnomadConstraint2.constraint_app.urls")),
]