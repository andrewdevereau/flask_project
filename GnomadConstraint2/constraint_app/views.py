"""
Django views for the Gnomad Constraint application.

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------

This module implements the application's presentation layer.

In the Django Model–View–Template (MVT) architecture, views receive HTTP
requests, coordinate application logic, and return HTTP responses.

This application performs a simple workflow:

    User submits a gene symbol
            │
            ▼
      search() view
            │
            ▼
      Query loaded dataset
            │
            ▼
      Render HTML template

Unlike many Django applications, this project does not use the Django
ORM. Instead, the application data is loaded from a CSV file once during
application startup and reused for every request.

This avoids repeatedly reading the same input file and provides much
better performance.

----------------------------------------------------------------------
MODULE OVERVIEW
----------------------------------------------------------------------

At import time:

    • obtain the configured data file location
    • load the CSV dataset into memory
    • initialise application logging

At request time:

    home()
        Render the application's homepage.

    search()
        Validate user input.
        Search the in-memory dataset.
        Render the results.

----------------------------------------------------------------------
APPLICATION STARTUP
----------------------------------------------------------------------

Django imports this module only once when the application starts.

The dataset is therefore loaded a single time:

    CSV file
        │
        ▼
    models.read_file()
        │
        ▼
    DATA

Every request subsequently searches the existing DATA object rather than
reading the CSV file again.

This significantly reduces filesystem access and improves response
times.

----------------------------------------------------------------------
IMPORTS
----------------------------------------------------------------------

The views depend upon:

    settings
        Provides application configuration.

    render()
        Renders HTML templates.

    models
        Implements the application's data layer.
"""

import logging
from typing import Any, Dict, Optional

from django.conf import settings
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from GnomadConstraint2.constraint_app import models


# -------------------------------------------------------------------
# Module logger
# -------------------------------------------------------------------

"""
Create a module-specific logger.

Django has already configured the logging subsystem during application
startup using the LOGGING dictionary defined in settings.py.

No further logging configuration is required here.
"""
logger = logging.getLogger(__name__)

logger.info("Initialising Django view layer")


# -------------------------------------------------------------------
# Load application data
# -------------------------------------------------------------------

"""
Load the gnomAD dataset once during application startup.

The resulting dataset is reused for every request.

This is substantially more efficient than reading the CSV file for
every search.
"""

DATA_FILE = settings.DATA_FILE

logger.info("Loading data from %s", DATA_FILE)

try:
    DATA = models.read_file(DATA_FILE)

    logger.info(
        "Successfully loaded %d records.",
        len(DATA),
    )

except Exception:
    logger.exception("Failed to load application data.")
    raise


# -------------------------------------------------------------------
# Views
# -------------------------------------------------------------------

def home(request: HttpRequest) -> HttpResponse:
    """
    Render the application homepage.

    Parameters
    ----------
    request : HttpRequest
        Incoming HTTP request.

    Returns
    -------
    HttpResponse
        Rendered homepage.
    """
    logger.debug("Rendering homepage.")

    return render(request, "constraint_app/index.html")


def search(request: HttpRequest) -> HttpResponse:
    """
    Process a gene search request.

    The workflow is:

        1. Validate the HTTP method.
        2. Read the submitted gene symbol.
        3. Validate the input.
        4. Search the preloaded dataset.
        5. Render the results.

    Parameters
    ----------
    request : HttpRequest
        Incoming HTTP request containing submitted form data.

    Returns
    -------
    HttpResponse
        Rendered HTML response containing either search results or an
        explanatory error message.
    """

    # ---------------------------------------------------------------
    # Only POST requests perform searches.
    # ---------------------------------------------------------------
    if request.method != "POST":
        logger.debug("Ignoring non-POST request.")

        return render(request, "constraint_app/index.html")

    try:

        # -----------------------------------------------------------
        # Extract submitted gene symbol.
        # -----------------------------------------------------------
        gene = request.POST.get("gene", "").strip()

        logger.debug("Searching for gene '%s'.", gene)

        if not gene:
            logger.warning("No gene supplied by user.")

            return render(
                request,
                "constraint_app/index.html",
                {
                    "output_text_1": "Error: No gene provided.",
                    "output_text_2": "",
                },
            )

        # -----------------------------------------------------------
        # Search the preloaded dataset.
        # -----------------------------------------------------------
        selection = models.find_gene(gene, DATA)

        if selection is None:
            logger.info("Gene '%s' was not found.", gene)

            return render(
                request,
                "constraint_app/index.html",
                {
                    "output_text_1": (
                        f"Error: Gene '{gene}' not found."
                    ),
                    "output_text_2": "",
                },
            )

        logger.info("Gene '%s' found.", gene)

        # -----------------------------------------------------------
        # Format results for presentation.
        # -----------------------------------------------------------
        output_text_1 = f"Gene = {selection['gene']}"

        output_text_2 = (
            f"Missense Z = {selection['mis_z']}, "
            f"LOEUF = {selection['loeuf']}"
        )

        return render(
            request,
            "constraint_app/index.html",
            {
                "output_text_1": output_text_1,
                "output_text_2": output_text_2,
            },
        )

    # ---------------------------------------------------------------
    # Expected application errors.
    # ---------------------------------------------------------------
    except KeyError as exc:
        logger.warning("Missing expected data field: %s", exc)

        return render(
            request,
            "constraint_app/index.html",
            {
                "output_text_1": (
                    f"Error: Missing data field '{exc}'."
                ),
                "output_text_2": "",
            },
        )

    # ---------------------------------------------------------------
    # Unexpected application errors.
    # ---------------------------------------------------------------
    except Exception as exc:
        logger.exception("Unexpected error during gene search.")

        return render(
            request,
            "constraint_app/index.html",
            {
                "output_text_1": f"Error: {exc}",
                "output_text_2": "",
            },
        )
