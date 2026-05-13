from flask import Flask, request, render_template
from pathlib import Path
import logging
from typing import Dict, Any

from GnomadConstraint import settings
from GnomadConstraint.models import model
from GnomadConstraint.logger import setup_logging

app = Flask(__name__)

# -------------------------------------------------------------------
# Logging setup
# -------------------------------------------------------------------
setup_logging()
logger = logging.getLogger(__name__)
logger.info("Starting Flask application")

# -------------------------------------------------------------------
# Load data
# -------------------------------------------------------------------
DATA_FILE: Path = Path(settings.DATA_DIR) / "gnomad_constraint_1.1.csv"

logger.info(f"Loading data from {DATA_FILE}")

try:
    data = model.read_file(DATA_FILE)
    logger.info("Data loaded successfully")
except Exception as e:
    logger.exception("Failed to load data")
    raise


# -------------------------------------------------------------------
# Routes
# -------------------------------------------------------------------
@app.route("/")
def home() -> str:
    """
    Render the homepage.

    Returns
    -------
    str
        Rendered HTML template for the homepage.
    """
    logger.debug("Rendering homepage")
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search() -> str:
    """
    Search for a gene in the gnomAD constraint dataset.

    This endpoint accepts a gene identifier via POST form data,
    retrieves the corresponding gene record from the loaded dataset,
    and returns constraint metrics.

    Returns
    -------
    str
        Rendered HTML template with search results or error message.

    Raises
    ------
    KeyError
        If expected fields are missing from the dataset.
    Exception
        For any unexpected runtime issues.
    """
    try:
        gene: str = request.form.get("gene", "").strip()

        logger.debug(f"Received search request for gene: {gene}")

        if not gene:
            logger.warning("No gene provided in search request")
            return render_template(
                "index.html",
                output_text_1="Error: No gene provided",
                output_text_2=""
            )

        # Perform lookup
        selection: Dict[str, Any] = model.find_gene(gene, data)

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
        logger.exception("Unexpected error during gene search")
        return render_template(
            "index.html",
            output_text_1=f"Error: {str(e)}",
            output_text_2=""
        )


# -------------------------------------------------------------------
# Entry point
# -------------------------------------------------------------------
if __name__ == "__main__":
    logger.info("Running Flask app")
    app.run()
