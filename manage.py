#!/usr/bin/env python

"""
Django management entry point.

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------

This script is the primary entry point for all Django management
commands.

Unlike Flask, where the application is often started directly (for
example using ``flask run``), Django provides a single management
utility that performs many administrative tasks.

Typical examples include:

    python manage.py runserver
    python manage.py check
    python manage.py migrate
    python manage.py collectstatic

Every command begins execution here.

----------------------------------------------------------------------
HOW IT WORKS
----------------------------------------------------------------------

The execution sequence is:

    User runs:

        python manage.py <command>

                │
                ▼

    manage.py sets the Django settings module

                │
                ▼

    Django initialises the framework

                │
                ▼

    settings.py is imported

                │
                ▼

    Logging is configured

                │
                ▼

    Installed applications are loaded

                │
                ▼

    URL configuration is imported

                │
                ▼

    Requested management command executes

For example:

    python manage.py runserver

causes Django to initialise the entire application before starting the
development web server.

----------------------------------------------------------------------
DJANGO_SETTINGS_MODULE
----------------------------------------------------------------------

Django applications require a settings module.

The environment variable

    DJANGO_SETTINGS_MODULE

tells Django where that configuration is located.

In this project:

    GnomadConstraint2.settings

contains all runtime configuration including:

    • installed applications
    • middleware
    • template configuration
    • static file configuration
    • logging
    • application-specific settings

Without this variable Django cannot start.

----------------------------------------------------------------------
WHY USE os.environ.setdefault()?
----------------------------------------------------------------------

setdefault() only assigns a value if one has not already been defined.

This allows developers or deployment systems to override the settings
module by defining DJANGO_SETTINGS_MODULE before launching the
application.

For normal development this script simply provides the default.

----------------------------------------------------------------------
execute_from_command_line()
----------------------------------------------------------------------

Once configuration has been established, Django delegates execution to
its management framework.

execute_from_command_line() is responsible for:

    • parsing command-line arguments
    • locating the requested command
    • initialising Django
    • executing the command
    • reporting any errors

Almost every Django project uses exactly this pattern.

----------------------------------------------------------------------
TEACHING SUMMARY
----------------------------------------------------------------------

Flask:

    flask run
        │
        ▼
    Application starts

Django:

    python manage.py runserver
        │
        ▼
    manage.py
        │
        ▼
    Django initialises the framework
        │
        ▼
    Your application is imported
"""

import os
import sys


def main():
    """
    Execute a Django management command.

    The function:

        1. Specifies the project's settings module.
        2. Imports Django's management framework.
        3. Delegates execution to Django.

    Any command supplied on the command line is forwarded unchanged to
    Django for processing.
    """

    # ---------------------------------------------------------------
    # Tell Django which settings module to load.
    # ---------------------------------------------------------------
    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        "GnomadConstraint2.settings",
    )

    # ---------------------------------------------------------------
    # Import Django's management command framework.
    # ---------------------------------------------------------------
    try:
        from django.core.management import execute_from_command_line

    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Is it installed and is your "
            "conda environment activated?"
        ) from exc

    # ---------------------------------------------------------------
    # Pass the original command-line arguments directly to Django.
    # ---------------------------------------------------------------
    execute_from_command_line(sys.argv)


# -------------------------------------------------------------------
# Script entry point
# -------------------------------------------------------------------

"""
This conditional ensures that main() is executed only when this file is
run directly, for example:

    python manage.py runserver

If the module is imported by another Python module, main() is not
executed.
"""
if __name__ == "__main__":
    main()
