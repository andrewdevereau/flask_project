# FLASK PROJECT

## gnomAD Constraint Lookup

This Flask project is designed to provide clinical scientists with a simple web application for querying gnomAD gene constraint metrics relevant to clinical variant interpretation.

Users enter a gene symbol (for example, `BRCA2`) and the application displays the corresponding:

- Missense Z score
- Loss-of-function (LoF) LOEUF score

These metrics are commonly used during variant pathogenicity assessment to evaluate how tolerant a gene is to missense and loss-of-function variation.

---

# Data source

The application uses locally stored copies of the gnomAD constraint datasets available from the Broad Institute:

https://gnomad.broadinstitute.org/data

The original TSV files have been converted to CSV format and restricted to MANE Ensembl transcripts, resulting in a single entry per gene.

Two datasets are included with the project:

| File | Source |
|------|--------|
| `gnomad_constraint_1.csv` | Converted from `gnomad.v4.1.constraint_metrics.tsv` |
| `gnomad_constraint_1.1.csv` | Converted from `gnomad.v4.1.1.constraint_metrics.tsv` |

Testing revealed differences between the original v4.1 dataset and the values presented on the live gnomAD website. Investigation showed that the website had been updated to use the **v4.1.1** constraint dataset.

The application can use either dataset by modifying the `DATA_FILE` setting in:

```text
GnomadConstraint/settings.py
```

This also makes the application useful for comparing constraint scores between releases or investigating genes whose constraint metrics have changed.

---

# Project architecture

This project is intentionally lightweight and is intended both as a useful application and as a teaching example of a small Flask application.

Unlike larger Flask projects, the application does not use a database or ORM. Instead, the selected CSV dataset is loaded into memory during application startup and all searches are performed against the in-memory data.

The request flow is straightforward:

```text
Browser
    │
    ▼
Flask Routes
    │
    ▼
View Functions
    │
    ▼
Model Layer (CSV data access)
    │
    ▼
Jinja Template
    │
    ▼
Browser
```

---

# Installation

This project uses a fully controlled and reproducible Conda environment.

## 1. Create the Conda environment

```bash
conda env create -f environment.yml
```

## 2. Activate the environment

```bash
conda activate GnomadConstraint
```

## 3. Install the project

```bash
pip install -e .
```

The editable installation allows changes made to the source code to be immediately reflected without reinstalling the package.

---

# Running the application

Start the Flask development server with:

```bash
python -m GnomadConstraint.app
```

Alternatively, the application can be run directly from the source file:

```bash
python GnomadConstraint/app.py
```

The application will be available at:

```text
http://127.0.0.1:5000/
```

---

# Testing

Run the complete unit and UI test suite:

```bash
pytest
```

Run the test suite with coverage:

```bash
pytest \
    --cov=GnomadConstraint \
    --cov-report=term-missing:skip-covered \
    --cov-report=html \
    --cov-report=xml
```

An interactive HTML coverage report is generated in:

```text
htmlcov/index.html
```

---

# Shutting down

Stop the Flask development server using:

```text
Ctrl+C
```

Deactivate the Conda environment when finished:

```bash
conda deactivate
```

---

# Notes on reproducibility

This project is intended for clinical and educational use and therefore prioritises reproducibility.

- The Conda environment fixes the Python interpreter version.
- All Python dependencies are pinned.
- Installation is deterministic across systems.
- Templates and static assets are packaged with the application.
- The complete test suite can be executed using pytest to verify correct installation and behaviour.
