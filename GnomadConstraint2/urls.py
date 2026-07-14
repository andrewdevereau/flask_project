"""
Project URL configuration.

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------

This module defines the root URL configuration for the entire Django
project.

Every incoming HTTP request begins its journey here.

Rather than directly mapping every URL to a view, the project delegates
responsibility to individual Django applications.

This keeps projects modular and allows each application to manage its
own URL structure independently.

----------------------------------------------------------------------
REQUEST FLOW
----------------------------------------------------------------------

An incoming request follows this sequence:

    Browser
        │
        ▼
    HTTP Request
        │
        ▼
    Project URL Configuration (this file)
        │
        ▼
    Application URL Configuration
        │
        ▼
    View
        │
        ▼
    Template
        │
        ▼
    HTTP Response

For this project the flow is:

    /
        │
        ▼
    GnomadConstraint2.urls
        │
        ▼
    constraint_app.urls
        │
        ▼
    views.home()

or

    /search/
        │
        ▼
    GnomadConstraint2.urls
        │
        ▼
    constraint_app.urls
        │
        ▼
    views.search()

----------------------------------------------------------------------
WHY HAVE TWO URL CONFIGURATION FILES?
----------------------------------------------------------------------

Django separates URL routing into two levels.

Project URL configuration

    Responsible for deciding which application should handle a request.

Application URL configuration

    Responsible for deciding which view within that application should
    process the request.

This separation allows multiple applications to coexist within the same
project without their routes becoming intertwined.

For example, a larger project might contain:

    /
        ├── constraint_app/
        ├── admin/
        ├── api/
        └── accounts/

Each application manages its own routing independently.

----------------------------------------------------------------------
THE include() FUNCTION
----------------------------------------------------------------------

The include() function imports another URL configuration and delegates
routing to it.

Rather than listing every route here, Django transfers responsibility to
the application.

Conceptually:

    include("GnomadConstraint2.constraint_app.urls")

means

    "Continue matching URLs using the application's urlpatterns."

----------------------------------------------------------------------
THE path() FUNCTION
----------------------------------------------------------------------

General form:

    path(route, destination)

where

route
    URL prefix to match.

destination
    Either a view function or another URL configuration via include().

----------------------------------------------------------------------
TEACHING SUMMARY
----------------------------------------------------------------------

Flask typically combines routing and request handling:

    @app.route("/search")
    def search():
        ...

Django separates responsibilities into three layers:

    Project URLs
        Decide which application receives the request.

    Application URLs
        Decide which view processes the request.

    Views
        Implement the application logic.

Although this appears more verbose, it scales much better as projects
grow and encourages a clear separation of responsibilities.
"""

from django.urls import include, path


# -------------------------------------------------------------------
# Project URL patterns
# -------------------------------------------------------------------

"""
urlpatterns

Ordered collection of URL mappings.

Each incoming request is compared against these patterns in sequence.

In this project there is a single application, so every request is
delegated to the constraint_app URL configuration.
"""

urlpatterns = [

    # ---------------------------------------------------------------
    # Delegate all requests to the application.
    #
    # Examples:
    #
    #     /
    #     /search/
    #
    # are both resolved by:
    #
    #     GnomadConstraint2.constraint_app.urls
    #
    # ---------------------------------------------------------------
    path("", include("GnomadConstraint2.constraint_app.urls")),
]