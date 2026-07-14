import pytest
from typing import Iterator
from flask.testing import FlaskClient

from GnomadConstraint2.app import app


# ------------------------------------------------------------------
# Fixtures
# ------------------------------------------------------------------

@pytest.fixture
def client() -> Iterator[FlaskClient]:
    """
    Create a Flask test client for the application.

    Yields
    ------
    FlaskClient
        Configured test client for sending requests.
    """
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# ------------------------------------------------------------------
# Home route tests
# ------------------------------------------------------------------

def test_home_page_status(client: FlaskClient) -> None:
    """
    Test that the home page returns HTTP 200.

    Parameters
    ----------
    client : FlaskClient
        Flask test client.
    """
    response = client.get("/")
    assert response.status_code == 200


def test_home_page_contains_html(client: FlaskClient) -> None:
    """
    Test homepage returns HTML content.

    Checks that basic HTML structure is present.

    Parameters
    ----------
    client : FlaskClient
    """
    response = client.get("/")
    html = response.data.decode()

    assert "<html" in html.lower()
    assert "</html>" in html.lower()


# ------------------------------------------------------------------
# Search route tests (happy path)
# ------------------------------------------------------------------

def test_search_valid_gene(client: FlaskClient) -> None:
    """
    Test submitting a valid gene returns expected output.

    Parameters
    ----------
    client : FlaskClient
    """
    response = client.post(
        "/search",
        data={"gene": "ZPBP"}
    )

    assert response.status_code == 200

    html = response.data.decode()

    # Check expected response structure
    assert "Gene =" in html
    assert "Missense Z" in html
    assert "LOEUF" in html


# ------------------------------------------------------------------
# Search route tests (edge cases)
# ------------------------------------------------------------------

def test_search_missing_gene(client: FlaskClient) -> None:
    """
    Test submitting empty gene returns error message.

    Parameters
    ----------
    client : FlaskClient
    """
    response = client.post("/search", data={"gene": ""})

    assert response.status_code == 200

    html = response.data.decode()
    assert "Error" in html or "No gene" in html


def test_search_no_form_data(client: FlaskClient) -> None:
    """
    Test POST with no form data does not crash.

    Parameters
    ----------
    client : FlaskClient
    """
    response = client.post("/search", data={})

    assert response.status_code == 200

    html = response.data.decode()
    assert "Error" in html


# ------------------------------------------------------------------
# Error handling tests
# ------------------------------------------------------------------

def test_search_invalid_gene(client: FlaskClient) -> None:
    """
    Test searching for non-existent gene.

    Should not crash and should return gracefully.

    Parameters
    ----------
    client : FlaskClient
    """
    response = client.post(
        "/search",
        data={"gene": "THIS_DOES_NOT_EXIST"}
    )

    assert response.status_code == 200

    html = response.data.decode()

    # Either error or empty result is acceptable
    assert "Error" in html or "Gene =" not in html


# ------------------------------------------------------------------
# HTML content sanity test
# ------------------------------------------------------------------

def test_response_is_html(client: FlaskClient) -> None:
    """
    Ensure response content type is HTML.

    Parameters
    ----------
    client : FlaskClient
    """
    response = client.get("/")

    assert "text/html" in response.content_type