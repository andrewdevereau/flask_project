"""
Data access and parsing utilities for the Gnomad Constraint application.

----------------------------------------------------------------------
PURPOSE
----------------------------------------------------------------------

This module implements the application's data layer.

Unlike a traditional Django application, this project does NOT use the
Django ORM or a relational database. Instead, all application data is
loaded directly from a CSV file into memory.

Consequently, this file should be viewed as a **service layer** rather
than a collection of Django database models.

The module provides three responsibilities:

    • Reading the input dataset
    • Parsing individual records
    • Searching the loaded dataset

----------------------------------------------------------------------
WHY IS THIS FILE CALLED models.py?
----------------------------------------------------------------------

Django convention expects each application to contain a module named
``models.py``.

In many Django projects this file contains ORM model classes such as:

    class Gene(models.Model):
        ...

However, Django does not require this.

For this application the data already exists as a flat CSV file and no
database tables are required. The module therefore contains ordinary
Python functions instead of ORM classes.

The name is retained simply because it is the conventional location for
application data logic within a Django app.

----------------------------------------------------------------------
MODULE OVERVIEW
----------------------------------------------------------------------

read_file()
    Read the CSV file into memory.

parse_line()
    Convert a CSV record into a structured dictionary.

find_gene()
    Search the loaded dataset for a specific gene.

----------------------------------------------------------------------
DATA FLOW
----------------------------------------------------------------------

Application startup

        CSV file
            │
            ▼
      read_file()
            │
            ▼
      parse_line()
            │
            ▼
 List[Dict[str, str]]
            │
            ▼
      find_gene()
            │
            ▼
     View renders template

----------------------------------------------------------------------
USAGE
----------------------------------------------------------------------

Import the module:

    from GnomadConstraint2.constraint_app import models

Read the dataset:

    data = models.read_file(DATA_FILE)

Search the dataset:

    gene = models.find_gene("BRCA1", data)

Notice that the module itself is called ``models``.

There is NO object named ``model``.

Correct:

    models.read_file(...)

Incorrect:

    models.model.read_file(...)

This distinction is important because Python modules are objects in
their own right. Functions are accessed directly from the imported
module.

----------------------------------------------------------------------
TEACHING SUMMARY
----------------------------------------------------------------------

Flask and Django both allow ordinary Python modules to organise
application logic.

The term "models" in Django often refers to ORM classes, but this is a
convention rather than a requirement.

If your application does not require a database, ``models.py`` can be
used as a clean home for data-processing code exactly as shown here.
"""

import logging
from pathlib import Path
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


# -------------------------------------------------------------------
# Data Loading
# -------------------------------------------------------------------

def read_file(filename: Path) -> List[Dict[str, str]]:
    """
    Read a gnomAD constraint CSV file into memory.

    Each valid line is parsed into a dictionary containing:

        • gene
        • transcript
        • mis_z
        • loeuf

    Parameters
    ----------
    filename : Path
        Path to the CSV file.

    Returns
    -------
    List[Dict[str, str]]
        Parsed dataset.

    Raises
    ------
    IOError
        If the file cannot be opened.

    ValueError
        If no valid records are found.
    """
    logger.info("Reading data file: %s", filename)

    output_list: List[Dict[str, str]] = []

    try:
        with open(filename, "r") as file:
            for line_number, entry in enumerate(file, start=1):
                try:
                    parsed = parse_line(entry)

                    if parsed is not None:
                        output_list.append(parsed)

                except Exception:
                    logger.warning(
                        "Skipping malformed line %d",
                        line_number
                    )

        if not output_list:
            raise ValueError("No valid data parsed from file.")

        logger.info(
            "Successfully loaded %d records",
            len(output_list)
        )

        return output_list

    except Exception:
        logger.exception("Error reading input file")
        raise


# -------------------------------------------------------------------
# Parsing
# -------------------------------------------------------------------

def parse_line(line: str) -> Optional[Dict[str, str]]:
    """
    Parse a single CSV record.

    Expected format::

        gene,transcript,mis_z,loeuf

    Empty lines are ignored.

    Parameters
    ----------
    line : str
        Raw line from the CSV file.

    Returns
    -------
    Optional[Dict[str, str]]
        Parsed record, or None for empty lines.

    Raises
    ------
    ValueError
        If the record does not contain the expected number of fields.
    """
    line = line.strip()

    if not line:
        return None

    keys = ["gene", "transcript", "mis_z", "loeuf"]
    values = line.split(",")

    if len(values) != len(keys):
        raise ValueError("Line does not match expected format.")

    return dict(zip(keys, values))


# -------------------------------------------------------------------
# Querying
# -------------------------------------------------------------------

def find_gene(
    search: str,
    gnomad_list: List[Dict[str, str]],
) -> Optional[Dict[str, str]]:
    """
    Search the loaded dataset for a gene.

    Parameters
    ----------
    search : str
        Gene symbol to locate.

    gnomad_list : List[Dict[str, str]]
        Dataset returned by ``read_file()``.

    Returns
    -------
    Optional[Dict[str, str]]
        Matching record if found, otherwise None.

    Notes
    -----
    Searches are:

    • exact
    • case-sensitive

    The first matching record is returned.
    """
    logger.debug("Searching for gene: %s", search)

    for entry in gnomad_list:
        if entry.get("gene") == search:
            logger.info("Match found for gene: %s", search)
            return entry

    logger.info("No match found for gene: %s", search)
    return None
