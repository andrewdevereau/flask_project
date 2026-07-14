"""
UI tests for the Gnomad Constraint Django application.

These tests exercise the application through Django's test client,
simulating requests from a web browser.

The tests verify:

    • Homepage availability
    • HTML rendering
    • Gene search functionality
    • User input validation
    • Error handling

The application is treated as a black box—tests interact only through
HTTP requests and inspect the returned responses.
"""

from typing import Iterator

import pytest
from django.test import Client


# -------------------------------------------------------------------
# Fixtures
# -------------------------------------------------------------------

@pytest.fixture
def client() -> Iterator[Client]:
    """
    Create a Django test client.

    The Django test client simulates a web browser and allows GET and
    POST requests to be issued without running the development server.

    Yields
    ------
    Client
        Configured Django test client.
    """
    yield Client()


# -------------------------------------------------------------------
# Homepage tests
# -------------------------------------------------------------------

def test_home_page_status(client: Client) -> None:
    """
    Verify that the homepage returns HTTP 200.
    """
    response = client.get("/")

    assert response.status_code == 200


def test_home_page_contains_html(client: Client) -> None:
    """
    Verify that the homepage returns HTML.
    """
    response = client.get("/")

    html = response.content.decode()

    assert "<html" in html.lower()
    assert "</html>" in html.lower()


# -------------------------------------------------------------------
# Search tests (happy path)
# -------------------------------------------------------------------

def test_search_valid_gene(client: Client) -> None:
    """
    Verify that a valid gene returns the expected information.
    """
    response = client.post(
        "/search/",
        {"gene": "ZPBP"},
    )

    assert response.status_code == 200

    html = response.content.decode()

    assert "Gene =" in html
    assert "Missense Z" in html
    assert "LOEUF" in html


# -------------------------------------------------------------------
# Search tests (input validation)
# -------------------------------------------------------------------

def test_search_missing_gene(client: Client) -> None:
    """
    Verify that an empty gene submission returns an error.
    """
    response = client.post(
        "/search/",
        {"gene": ""},
    )

    assert response.status_code == 200

    html = response.content.decode()

    assert "Error" in html
    assert "No gene" in html


def test_search_no_form_data(client: Client) -> None:
    """
    Verify that an empty POST request is handled gracefully.
    """
    response = client.post(
        "/search/",
        {},
    )

    assert response.status_code == 200

    html = response.content.decode()

    assert "Error" in html


# -------------------------------------------------------------------
# Search tests (invalid gene)
# -------------------------------------------------------------------

def test_search_invalid_gene(client: Client) -> None:
    """
    Verify that searching for a non-existent gene returns an
    informative error rather than crashing.
    """
    response = client.post(
        "/search/",
        {"gene": "THIS_DOES_NOT_EXIST"},
    )

    assert response.status_code == 200

    html = response.content.decode()

    assert "Error" in html
    assert "not found" in html


# -------------------------------------------------------------------
# Response sanity tests
# -------------------------------------------------------------------

def test_response_is_html(client: Client) -> None:
    """
    Verify that the homepage is served as HTML.
    """
    response = client.get("/")

    assert response["Content-Type"].startswith("text/html")
