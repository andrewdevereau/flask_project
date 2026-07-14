"""
Data access and parsing utilities for the Gnomad Constraint application.

This module provides functionality to load, parse, and query
gnomAD constraint data from CSV input files.

Note
----
This is a service-layer module and does not define Django ORM models.
"""

import logging
from pathlib import Path
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)


# -------------------------------------------------------------------
# Data Loading
# -------------------------------------------------------------------
def read_file(filename: Path) -> List[Dict[str, str]]:
    """
    Read a gnomAD constraint file into a structured list of dictionaries.

    Each valid line in the input file is parsed into a dictionary
    containing the fields:
        - gene
        - transcript
        - mis_z
        - loeuf

    Parameters
    ----------
    filename : Path
        Path to the input CSV file.

    Returns
    -------
    List[Dict[str, str]]
        Parsed records, one per valid line in the file.

    Raises
    ------
    IOError
        If the file cannot be opened or read.
    ValueError
        If no valid records are parsed.
    """
    logger.info(f"Reading data file: {filename}")

    output_list: List[Dict[str, str]] = []

    try:
        with open(filename, "r") as file:
            for line_number, entry in enumerate(file, start=1):
                try:
                    parsed = parse_line(entry)

                    if parsed is not None:
                        output_list.append(parsed)

                except Exception:
                    logger.warning(f"Skipping malformed line {line_number}")

        if not output_list:
            raise ValueError("No valid data parsed from file")

        logger.info(f"Successfully loaded {len(output_list)} records")
        return output_list

    except Exception:
        logger.exception("Error reading input file")
        raise


# -------------------------------------------------------------------
# Parsing
# -------------------------------------------------------------------
def parse_line(line: str) -> Optional[Dict[str, str]]:
    """
    Parse a CSV line into a structured dictionary.

    Expected format:
        gene,transcript,mis_z,loeuf

    Parameters
    ----------
    line : str
        Raw line from the input file.

    Returns
    -------
    Optional[Dict[str, str]]
        Parsed data as a dictionary, or None if the line
        is empty or should be skipped.

    Raises
    ------
    ValueError
        If the line does not match the expected format.
    """
    line = line.strip()

    if not line:
        return None

    keys = ["gene", "transcript", "mis_z", "loeuf"]
    values = line.split(",")

    if len(values) != len(keys):
        raise ValueError("Line does not match expected format")

    return dict(zip(keys, values))


# -------------------------------------------------------------------
# Querying
# -------------------------------------------------------------------
def find_gene(
    search: str,
    gnomad_list: List[Dict[str, str]]
) -> Optional[Dict[str, str]]:
    """
    Locate a gene entry within a parsed gnomAD dataset.

    Parameters
    ----------
    search : str
        Gene identifier to search for.
    gnomad_list : List[Dict[str, str]]
        Dataset produced by `read_file`.

    Returns
    -------
    Optional[Dict[str, str]]
        Matching gene record if found, otherwise None.

    Notes
    -----
    - Search is case-sensitive.
    - Matches exact gene symbols only.
    """
    logger.debug(f"Searching for gene: {search}")

    for entry in gnomad_list:
        if entry.get("gene") == search:
            logger.info(f"Match found for gene: {search}")
            return entry

    logger.info(f"No match found for gene: {search}")
    return None
