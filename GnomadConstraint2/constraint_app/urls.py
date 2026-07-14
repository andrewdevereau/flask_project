"""
URL configuration for the constraint_app.

Maps URL patterns to corresponding view functions.
"""

from django.urls import path
from GnomadConstraint2.constraint_app import views


urlpatterns = [
    path("", views.home, name="home"),
    path("search/", views.search, name="search"),
]
