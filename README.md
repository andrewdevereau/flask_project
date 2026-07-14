# DJANGO PROJECT

## GnomadConstraint2

GnomadConstraint2 is a lightweight Django web application that provides rapid access to gnomAD gene constraint metrics for use during clinical variant interpretation.

Users enter a gene symbol (for example, `BRCA2`) and the application returns the corresponding:

- Missense Z score
- Loss-of-function (LoF) LOEUF score

These metrics are commonly used during variant pathogenicity assessment to evaluate a gene's tolerance to different classes of variation.

---

# Data source

The application uses locally stored copies of the gnomAD constraint dataset available from the Broad Institute:

https://gnomad.broadinstitute.org/data

The original TSV files have been converted to CSV format and restricted to MANE Ensembl transcripts, providing a single entry per gene.

Two datasets are included:

| File | Source |
|------|--------|
| `gnomad_constraint_1.csv` | Converted from `gnomad.v4.1.constraint_metrics.tsv` |
| `gnomad_constraint_1.1.csv` | Converted from `gnomad.v4.1.1.constraint_metrics.tsv` |

Testing revealed discrepancies between the original v4.1 dataset and the values displayed on the live gnomAD website. These differences were traced to the release of the updated **v4.1.1** constraint dataset.

The application can use either dataset by changing the `DATA_FILE` setting in:

```text
GnomadConstraint2/settings.py
```

This also makes the application useful for comparing constraint scores between releases.

---

# Project architecture

This project is intentionally simple and is designed as both a useful utility and an educational example of a small Django application.

Unlike many Django applications, it does **not** use:

- the Django ORM
- a relational database
- Django model classes

Instead, the application loads a CSV file into memory once during application startup and performs all gene searches against this in-memory dataset.

This demonstrates that Django can be used effectively for lightweight applications without requiring a database backend.

The project follows the standard Django Model–View–Template (MVT) architecture:

```text
Browser
    │
    ▼
Project URLs
    │
    ▼
Application URLs
    │
    ▼
Views
    │
    ▼
Models (CSV data layer)
    │
    ▼
Template
    │
    ▼
Browser
```

---

# Installation

The project uses a reproducible Conda environment to ensure consistent behaviour across systems.

## 1. Create the Conda environment

```bash
conda env create -f environment.yml
```

## 2. Activate the environment

```bash
conda activate GnomadConstraint2
```

## 3. Install the project

```bash
pip install -e .
```

The editable installation allows changes made to the source code to be immediately reflected without reinstalling the package.

---

# Running the application

The application is started using Django's management utility.

Start the development server:

```bash
python manage.py runserver
```

By default the application will be available at:

```text
http://127.0.0.1:8000/
```

---

# Project layout

The project follows the standard Django directory structure.

```text
.
├── manage.py
├── GnomadConstraint2
│   ├── settings.py
│   ├── urls.py
│   ├── logger.py
│   └── constraint_app
│       ├── models.py
│       ├── views.py
│       ├── urls.py
│       ├── templates
│       │   └── constraint_app
│       │       └── index.html
│       └── static
│           └── constraint_app
│               └── style.css
├── data
├── tests
├── pyproject.toml
├── environment.yml
└── README.md
```

---

# Development

Useful Django management commands include:

Validate the project configuration:

```bash
python manage.py check
```

Run the development server:

```bash
python manage.py runserver
```

Run the complete unit and UI test suite:

```bash
pytest
```

Run the complete test suite with coverage:

```bash
pytest \
    --cov=GnomadConstraint2 \
    --cov-report=term-missing:skip-covered \
    --cov-report=html \
    --cov-report=xml
```

An interactive HTML coverage report is generated in:

```text
htmlcov/index.html
```

The project currently maintains approximately **90% test coverage** through a combination of unit tests and end-to-end UI tests.

---

# Logging

Logging is configured centrally within:

```text
GnomadConstraint2/settings.py
```

During application startup Django automatically configures the Python logging subsystem using the `LOGGING` configuration dictionary.

Application modules simply create a logger using:

```python
import logging

logger = logging.getLogger(__name__)
```

No manual logging initialisation is required.

---

# Stopping the application

Stop the development server with:

```text
Ctrl+C
```

Deactivate the Conda environment when finished:

```bash
conda deactivate
```

---

# Educational purpose

This project is intentionally written as a teaching example as well as a useful application.

It demonstrates:

- Django project structure
- Django applications
- URL routing
- Model–View–Template (MVT) architecture
- HTML template rendering
- Django's static file framework
- Centralised logging
- Processing HTML form submissions
- Cross-Site Request Forgery (CSRF) protection
- Unit testing with pytest
- End-to-end UI testing
- Measuring test coverage using pytest-cov

while deliberately avoiding unnecessary complexity such as relational databases and the Django ORM.

The codebase is therefore intended to provide a compact, well-documented example of a modern Django application with a strong emphasis on software engineering best practices, reproducibility, and testing.
