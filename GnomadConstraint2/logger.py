# logger.py
"""
LOGGING UTILITIES FOR THE DJANGO APPLICATION

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------

This module provides access to Python loggers.

Unlike the previous Flask implementation, this module DOES NOT
configure logging.

Why?

Django automatically configures the logging system during application
startup using the LOGGING dictionary defined in settings.py.

The startup sequence is therefore:

    manage.py
        ↓
    Django initialises
        ↓
    settings.py is loaded
        ↓
    Django applies LOGGING using logging.config.dictConfig()
        ↓
    Views and other modules are imported
        ↓
    Loggers are ready to use

By the time application code is executed, logging has already been
configured.

There is therefore no need for a setup_logging() function.

----------------------------------------------------------------------
HOW TO USE
----------------------------------------------------------------------

Inside any module simply create a logger:

    import logging

    logger = logging.getLogger(__name__)

The __name__ variable automatically names the logger according to the
module it is defined in.

For example:

    GnomadConstraint2.constraint_app.views

This allows log messages to identify exactly where they originated.

----------------------------------------------------------------------
LOGGER HIERARCHY
----------------------------------------------------------------------

Python logging is hierarchical.

For example:

    GnomadConstraint2
        │
        ├── constraint_app
        │     ├── views
        │     └── urls
        │
        └── utilities

Each child logger inherits configuration from its parent unless
explicitly overridden.

Ultimately every logger inherits from the ROOT logger defined in
settings.py.

This means all modules automatically share:

    • formatting
    • handlers
    • log level

without any additional configuration.

----------------------------------------------------------------------
BEST PRACTICE
----------------------------------------------------------------------

Create one logger per module:

    logger = logging.getLogger(__name__)

Never call logging.basicConfig() inside application code.

Never manually configure handlers in individual modules.

All configuration should remain centralised in settings.py.

----------------------------------------------------------------------
TEACHING SUMMARY
----------------------------------------------------------------------

Flask:
    application starts
        ↓
    application manually configures logging

Django:
    application starts
        ↓
    Django configures logging automatically
        ↓
    application simply requests loggers

The application therefore focuses on USING logging rather than
CONFIGURING logging.
"""

import logging

# Module logger.
#
# The logger name is automatically set to the module path, for example:
#
#     GnomadConstraint2.logger
#
# It inherits all configuration from the LOGGING dictionary defined in
# settings.py.
logger = logging.getLogger(__name__)