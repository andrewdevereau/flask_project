from flask import Flask, request, render_template
from pathlib import Path
import logging
from typing import Dict, Any, Optional

from GnomadConstraint import settings
from GnomadConstraint.models import model
from GnomadConstraint.logger import setup_logging


# -------------------------------------------------------------------
# Application Factory
# -------------------------------------------------------------------
def create_app() -> Flask:
    """
    Create and configure the Flask application.

    This function encapsulates application creation to avoid
    global side-effects and allow flexible configuration.

    Returns
    -------
    Flask
        Configured Flask application instance.
    """

    # Create Flask instance (NOT at import time anymore)
    app: Flask = Flask(__name__)

    # ---------------------------------------------------------------
    # Logging setup
    # ---------------------------------------------------------------
    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Initialising Flask application via factory")

    # ---------------------------------------------------------------
    # Load data (now happens ONCE when app is created)
    # ---------------------------------------------------------------
    DATA_FILE: Path = Path(settings.DATA_DIR) / "gnomad_constraint_1.1.csv"

    logger.info(f"Loading data from {DATA_FILE}")

    try:
        # Store data inside app config to avoid global state
        # ✅ This is important for testing and flexibility
        app.config["DATA"] = model.read_file(DATA_FILE)
        logger.info("Data loaded successfully")

    except Exception:
        logger.exception("Failed to load data")
        raise

    # ---------------------------------------------------------------
    # Routes
    # ---------------------------------------------------------------

    @app.route("/")
    def home() -> str:
        """
        Render the homepage.

        Returns
        -------
        str
            Rendered HTML template.
        """
        logger.debug("Rendering homepage")
        return render_template("index.html")

    @app.route("/search", methods=["POST"])
    def search() -> str:
        """
        Handle gene search requests.

        This endpoint retrieves a gene name from form input
        and queries the dataset loaded at application creation.

        Returns
        -------
        str
            Rendered template containing results or error messages.
        """
        try:
            gene: str = request.form.get("gene", "").strip()
            logger.debug(f"Received search request for gene: {gene}")

            # -------------------------------------------------------
            # Validate input
            # -------------------------------------------------------
            if not gene:
                logger.warning("No gene provided in request")
                return render_template(
                    "index.html",
                    output_text_1="Error: No gene provided",
                    output_text_2=""
                )

            # -------------------------------------------------------
            # Retrieve data from app config (NOT global variable)
            # -------------------------------------------------------
            data: Dict[str, Any] = app.config["DATA"]

            selection: Optional[Dict[str, Any]] = model.find_gene(gene, data)

            if selection is None:
                logger.info(f"Gene not found: {gene}")
                return render_template(
                    "index.html",
                    output_text_1=f"Error: Gene '{gene}' not found",
                    output_text_2=""
                )

            logger.info(f"Gene found: {gene}")

            output_text_1: str = f"Gene = {selection['gene']}"
            output_text_2: str = (
                f"Missense Z = {selection['mis_z']}, "
                f"LOEUF = {selection['loeuf']}"
            )

            return render_template(
                "index.html",
                output_text_1=output_text_1,
                output_text_2=output_text_2
            )

        except KeyError as e:
            logger.warning(f"Missing expected data field: {e}")
            return render_template(
                "index.html",
                output_text_1=f"Error: missing data field {str(e)}",
                output_text_2=""
            )

        except Exception as e:
            logger.exception("Unexpected error during search")
            return render_template(
                "index.html",
                output_text_1=f"Error: {str(e)}",
                output_text_2=""
            )

    return app


# -------------------------------------------------------------------
# Application instance (for mounting to gunicorn or mod_wsgi)
# -------------------------------------------------------------------
app: Flask = create_app()


# -------------------------------------------------------------------
# Entry point (local development only)
# -------------------------------------------------------------------
if __name__ == "__main__":
    logging.getLogger(__name__).info("Running Flask app")
    app.run()
