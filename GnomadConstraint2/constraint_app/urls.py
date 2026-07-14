"""
URL configuration for the constraint_app.

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------

This module defines the URL routes for the Gnomad Constraint
application.

In Django, URL routing determines which view function should handle an
incoming HTTP request.

Each URL pattern maps:

    URL
        │
        ▼
    View function
        │
        ▼
    HTTP response

The views themselves are responsible for processing the request,
performing any required application logic, and rendering the
appropriate HTML template.

----------------------------------------------------------------------
APPLICATION URL FLOW
----------------------------------------------------------------------

Incoming request

        /
        │
        ▼
    home()
        │
        ▼
    Render homepage

or

    /search/
        │
        ▼
    search()
        │
        ▼
    Validate user input
        │
        ▼
    Search dataset
        │
        ▼
    Render results

----------------------------------------------------------------------
HOW DJANGO USES THIS MODULE
----------------------------------------------------------------------

This module is included by the project's root URL configuration
(GnomadConstraint2.urls).

Application startup:

    GnomadConstraint2.urls
            │
            ▼
    include("GnomadConstraint2.constraint_app.urls")
            │
            ▼
    urlpatterns
            │
            ▼
    URL matching begins

Requests are tested against each pattern in order until a match is
found.

----------------------------------------------------------------------
THE path() FUNCTION
----------------------------------------------------------------------

Each URL is defined using Django's path() helper.

General form:

    path(route, view, name)

where

route
    URL pattern to match.

view
    Function that processes matching requests.

name
    Human-readable identifier used elsewhere in Django (for example
    when generating URLs inside templates).

----------------------------------------------------------------------
TEACHING SUMMARY
----------------------------------------------------------------------

Flask:

    @app.route("/search")

        defines both the URL and the view together.

Django separates these responsibilities:

    urls.py
        Defines routing.

    views.py
        Implements application behaviour.

This separation keeps large applications organised and makes URL
structures easier to maintain.
"""

from django.urls import path

from GnomadConstraint2.constraint_app import views


urlpatterns = [
    # ---------------------------------------------------------------
    # Homepage
    # ---------------------------------------------------------------
    #
    # URL:
    #     /
    #
    # Displays the search form.
    #
    path("", views.home, name="home"),

    # ---------------------------------------------------------------
    # Gene search endpoint
    # ---------------------------------------------------------------
    #
    # URL:
    #     /search/
    #
    # Processes POST requests submitted by the homepage form.
    #
    path("search/", views.search, name="search"),
]