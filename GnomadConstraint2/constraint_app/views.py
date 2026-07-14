"""
Django views for the Gnomad Constraint application.

This module handles HTTP requests, performs gene lookups,
and renders responses using Django templates.
"""

import logging
from typing import Dict, Any, Optional

from django.conf import settings
from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

from GnomadConstraint2.constraint_app import models
from GnomadConstraint2.logger import setup_logging


# -------------------------------------------------------------------
# Logging configuration
# -------------------------------------------------------------------
setup_logging()
logger = logging.getLogger(__name__)
logger.info("Initialising Django view layer")


# -------------------------------------------------------------------
# Data loading (executed once at module import)
# -------------------------------------------------------------------
DATA_FILE: str = settings.DATA_FILE

logger.info(f"Loading data from {DATA_FILE}")

try:
    # Load dataset into memory for reuse across requests
    DATA: Dict[str, Any] = models.model.read_file(DATA_FILE)
    logger.info("Data loaded successfully")

except Exception:
    logger.exception("Failed to load data")
    raise


# -------------------------------------------------------------------
# Views
# -------------------------------------------------------------------

def home(request: HttpRequest) -> HttpResponse:
    """
    Render the homepage.

    Parameters
    ----------
    request : HttpRequest
        Incoming HTTP request object.

    Returns
    -------
    HttpResponse
        Rendered HTML homepage.
    """
    logger.debug("Rendering homepage")

    return render(request, "constraint_app/index.html")


def search(request: HttpRequest) -> HttpResponse:
    """
    Process gene search requests.

    This view handles POST submissions from the search form,
    validates user input, and queries the loaded dataset for
    matching gene information.

    Parameters
    ----------
    request : HttpRequest
        Incoming HTTP request containing form data.

    Returns
    -------
    HttpResponse
        Rendered HTML response containing search results
        or an error message.
    """

    # ---------------------------------------------------------------
    # Ensure request method is POST
    # ---------------------------------------------------------------
    if request.method != "POST":
        logger.debug("Non-POST request received for search endpoint")
        return render(request, "constraint_app/index.html")

    try:
        # -----------------------------------------------------------
        # Extract and validate user input
        # -----------------------------------------------------------
        gene: str = request.POST.get("gene", "").strip()
        logger.debug(f"Received search request for gene: {gene}")

        if not gene:
            logger.warning("No gene provided in request")

            return render(
                request,
                "constraint_app/index.html",
                {
                    "output_text_1": "Error: No gene provided",
                    "output_text_2": "",
                },
            )

        # -----------------------------------------------------------
        # Perform lookup using preloaded dataset
        # -----------------------------------------------------------
        selection: Optional[Dict[str, Any]] = models.model.find_gene(gene, DATA)

        if selection is None:
            logger.info(f"Gene not found: {gene}")

            return render(
                request,
                "constraint_app/index.html",
                {
                    "output_text_1": f"Error: Gene '{gene}' not found",
                    "output_text_2": "",
                },
            )

        logger.info(f"Gene found: {gene}")

        # -----------------------------------------------------------
        # Format output for display
        # -----------------------------------------------------------
        output_text_1: str = f"Gene = {selection['gene']}"
        output_text_2: str = (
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
    # Error handling
    # ---------------------------------------------------------------
    except KeyError as e:
        logger.warning(f"Missing expected data field: {e}")

        return render(
            request,
            "constraint_app/index.html",
            {
                "output_text_1": f"Error: missing data field {str(e)}",
                "output_text_2": "",
            },
        )

    except Exception as e:
        logger.exception("Unexpected error during search")

        return render(
            request,
            "constraint_app/index.html",
            {
                "output_text_1": f"Error: {str(e)}",
                "output_text_2": "",
            },
        )
