# FLASK PROJECT

## gnomAD constraint data app

This Flask app is designed to provide clinical scientists with a tool to look up missense and LoF constraint scores for genes, this being relevant to pathogenicity assessment.

Users enter a gene symbol (e.g. BRCA2) and the app displays the missense Z and LoF LOEUF scores. 

The app holds a local download of gnomAD constraint data ('gnomad.v4.1.constraint_metrics.tsv') taken from here: https://gnomad.broadinstitute.org/data. This has been converted to a CSV and limited to MANE Ensembl transcript entries so there should only be one entry per gene symbol. It is renamed 'gnomad_constraint_1.csv'.

Testing of the app showed inconsistencies with the data on the live gnomAD website. We found that the constraint datafile has been updated to 'gnomad.v4.1.1.constraint_metrics.tsv'. We have therefore downloaded and converted the new file as 'gnomad_constraint_1.1.csv' which now corresponds to the live data. The app can be set to use either CSV file by setting the DATA_FILE variable at the bottom of the settings.py file to the chosen file name. There may be significant differences between the constraint scores between versions 4.1 and 4.1.1, so an additional use case may be to present both scores or analyse the data for significant changes.


