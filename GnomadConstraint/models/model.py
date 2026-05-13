import logging
from pathlib import Path
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)


def read_file(filename: Path) -> List[Dict[str, str]]:
    """
    Read a gnomAD constraint file into a structured list of dictionaries.

    Each line in the input file is parsed into a dictionary with fields:
    gene, transcript, mis_z, and loeuf.

    Parameters
    ----------
    filename : Path
        Path to the input CSV file.

    Returns
    -------
    list of dict
        Parsed records, one per line in the file.

    Raises
    ------
    IOError
        If the file cannot be opened or read.
    ValueError
        If parsing fails for all lines.
    """
    logger.info(f"Reading data file: {filename}")

    output_list: List[Dict[str, str]] = []

    try:
        with open(filename) as f:
            for i, entry in enumerate(f):
                try:
                    parsed = parse_line(entry)
                    if parsed:
                        output_list.append(parsed)
                except Exception:
                    logger.warning(f"Skipping malformed line {i+1}")

        if not output_list:
            raise ValueError("No valid data parsed from file")

        logger.info(f"Successfully loaded {len(output_list)} records")
        return output_list

    except Exception:
        logger.exception("Error reading input file")
        raise


def parse_line(line: str) -> Optional[Dict[str, str]]:
    """
    Parse a CSV line into a structured dictionary.

    Expected format:
        gene,transcript,mis_z,loeuf

    Parameters
    ----------
    line : str
        A line from the input file.

    Returns
    -------
    dict or None
        Parsed data as a dictionary, or None if the line is empty or invalid.

    Raises
    ------
    ValueError
        If the line structure is invalid.
    """
    line = line.strip()

    if not line:
        return None

    keys = ["gene", "transcript", "mis_z", "loeuf"]
    values = line.split(",")

    if len(values) != len(keys):
        raise ValueError("Line does not match expected format")

    return dict(zip(keys, values))


def find_gene(search: str, gnomad_list: List[Dict[str, str]]) -> Optional[Dict[str, str]]:
    """
    Find a gene entry within a parsed gnomAD dataset.

    Parameters
    ----------
    search : str
        Gene identifier to search for.
    gnomad_list : list of dict
        Parsed dataset returned from `read_file`.

    Returns
    -------
    dict or None
        Matching gene record if found, otherwise None.

    Notes
    -----
    Search is case-sensitive and matches exact gene symbols.
    """
    logger.debug(f"Searching for gene: {search}")

    for entry in gnomad_list:
        if entry.get("gene") == search:
            logger.info(f"Match found for gene: {search}")
            return entry

    logger.info(f"No match found for gene: {search}")
    return None
