# FLASK PROJECT

## gnomAD constraint data app

This Flask app is designed to provide clinical scientists with a tool to look up missense and LoF constraint scores for genes, this being relevant to pathogenicity assessment.

Users enter a gene symbol (e.g. BRCA2) and the app displays the missense Z and LoF LOEUF scores. 

The app holds a local download of gnomAD constraint data ('gnomad.v4.1.constraint_metrics.tsv') taken from here: https://gnomad.broadinstitute.org/data. This has been converted to a CSV and limited to MANE Ensembl transcript entries so there should only be one entry per gene symbol. It is renamed 'gnomad_constraint_1.csv'.

Testing of the app showed inconsistencies with the data on the live gnomAD website. We found that the constraint datafile has been updated to 'gnomad.v4.1.1.constraint_metrics.tsv'. We have therefore downloaded and converted the new file as 'gnomad_constraint_1.1.csv' which now corresponds to the live data. The app can be set to use either CSV file by setting the DATA_FILE variable at the bottom of the settings.py file to the chosen file name. There may be significant differences between the constraint scores between versions 4.1 and 4.1.1, so an additional use case may be to present both scores or analyse the data for significant changes.


## Installation and Running
### Installation

This application uses a fully controlled and reproducible environment.  
Follow the steps below to install correctly.

#### 1. Create the Conda environment

```bash
conda env create -f environment.yml
```

#### 2. Activate the environment

```bash
conda activate GnomadConstraint2
```

#### 3. Install the package

```bash
pip install .
```

This installs the application and all pinned dependencies into the environment.

---

### Running the application

You can run the application in two ways.

#### Option 1: Run as an installed module (recommended)

```bash
python -m GnomadConstraint2.app
```

#### Option 2: Run directly from source

```bash
python GnomadConstraint2/app.py
```

---

### Shutting down

When finished, deactivate the environment:

```bash
conda deactivate
```

---

### Notes on reproducibility

- The Conda environment fixes the Python interpreter version.
- All Python dependencies are pinned for deterministic behaviour.
- Installation ensures a consistent and reproducible execution environment.
