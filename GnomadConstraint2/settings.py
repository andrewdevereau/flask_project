# settings.py
"""
DJANGO RUNTIME CONFIGURATION + APPLICATION LOGGING

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------
This module defines all configuration required for Django to start,
alongside application-specific settings (logging, data paths).

Django loads this file exactly once during startup.

Unlike Flask:
- There is no application factory
- Configuration must be complete at import time
"""

import os
from pathlib import Path


# -------------------------------------------------------------------
# DJANGO CORE CONFIGURATION (MINIMUM REQUIRED TO RUN)
# -------------------------------------------------------------------

"""
BASE_DIR

Root directory of the project.

Used to construct absolute paths in a platform-independent way.
"""
BASE_DIR = Path(__file__).resolve().parent.parent


"""
SECRET_KEY

Required by Django for cryptographic operations:
- CSRF protection
- session signing
- internal security mechanisms

For development: fixed value is acceptable.
"""
SECRET_KEY = "dev"


"""
DEBUG

Controls:
- error reporting
- template debugging
- static file handling

True: development mode
"""
DEBUG = True


"""
ALLOWED_HOSTS

Defines valid host/domain names for this application.

Empty list is acceptable in development.
"""
ALLOWED_HOSTS = []


# -------------------------------------------------------------------
# APPLICATION REGISTRY
# -------------------------------------------------------------------

"""
INSTALLED_APPS

Registers application components.

Only required components are included:

- staticfiles:
    Enables serving CSS via Django

- constraint_app:
    Contains views, templates, and domain logic
"""
INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "GnomadConstraint2.constraint_app",
]


# -------------------------------------------------------------------
# REQUEST PROCESSING
# -------------------------------------------------------------------

"""
MIDDLEWARE

Defines processing layers applied to every request.

Minimal set:

- CommonMiddleware:
    Basic request/response handling

- CsrfViewMiddleware:
    Required for POST form protection
"""
MIDDLEWARE = [
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]


# -------------------------------------------------------------------
# URL ENTRY POINT
# -------------------------------------------------------------------

"""
ROOT_URLCONF

Specifies the top-level URL routing module.

Request flow:
    request → ROOT_URLCONF → app urls → view
"""
ROOT_URLCONF = "GnomadConstraint2.urls"


# -------------------------------------------------------------------
# TEMPLATE ENGINE
# -------------------------------------------------------------------

"""
TEMPLATES

Configures template loading and rendering.

APP_DIRS = True enables automatic discovery of:
    <app>/templates/

No global template directory is required.
"""
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    }
]


# -------------------------------------------------------------------
# REQUIRED INTERNAL CONFIGURATION
# -------------------------------------------------------------------

"""
DATABASES

Django requires a database configuration for internal operation,
even if the application does not persist data.

This application does not use the database layer.
The default SQLite configuration is inert and unused.
"""
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# -------------------------------------------------------------------
# STATIC FILES
# -------------------------------------------------------------------

"""
STATIC_URL

URL prefix for static assets (CSS, JS).

Used by the template system:
    {% static '...' %}
"""
STATIC_URL = "/static/"


# -------------------------------------------------------------------
# APPLICATION LOGGING (UNCHANGED LOGIC)
# -------------------------------------------------------------------

"""
Django automatically reads LOGGING and configures the Python
logging subsystem at startup.

Only requirement:
    The variable must be named LOGGING
"""

home_dir = os.path.expanduser("~")
DEFAULT_LOG = os.path.join(home_dir, ".gnomad_constraint2.log")

LOG_FILE = os.path.abspath(os.path.expanduser(DEFAULT_LOG))

log_dir = os.path.dirname(LOG_FILE)
if log_dir:
    os.makedirs(log_dir, exist_ok=True)

"""
APPLICATION LOGGING

Django configures Python logging automatically during application
startup.

By default, Django calls:

    logging.config.dictConfig(LOGGING)

using the dictionary defined below.

It is therefore important that the configuration dictionary is named
LOGGING.

Note that Django also has a setting named LOGGING_CONFIG.

Despite the similar name, it serves a completely different purpose.

LOGGING
    The logging configuration dictionary.

LOGGING_CONFIG
    A string specifying the function Django should call to apply the
    configuration.

The default value of LOGGING_CONFIG is:

    "logging.config.dictConfig"

which is appropriate for almost all applications and therefore does not
need to be changed.
"""


LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,

    "formatters": {
        "standard": {
            "format": (
                "%(asctime)s | %(levelname)s | %(name)s | "
                "%(filename)s:%(lineno)d | %(message)s"
            )
        }
    },

    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "INFO",
            "formatter": "standard",
        },
        "file": {
            "class": "logging.FileHandler",
            "level": "DEBUG",
            "formatter": "standard",
            "filename": LOG_FILE,
        },
    },

    "loggers": {
        "GnomadConstraint2": {
            "level": "DEBUG",
            "handlers": ["console", "file"],
            "propagate": False
        },
    },

    "root": {
        "level": "DEBUG",
        "handlers": ["console", "file"],
    }
}


# -------------------------------------------------------------------
# APPLICATION DATA CONFIGURATION
# -------------------------------------------------------------------

"""
DATA CONFIGURATION

Defines location of input dataset used by the application.

Centralising this avoids:
- hardcoded paths in views
- ambiguity in data location
"""
DATA_DIR = BASE_DIR / "data"
DATA_FILE = os.path.join(DATA_DIR, "gnomad_constraint_1.csv")

