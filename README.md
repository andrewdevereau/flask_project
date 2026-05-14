# FLASK PROJECT

## gnomAD constraint data app

This Flask app is designed to provide clinical scientists with a tool to look up missense and LoF constraint scores for genes. 
It holds a local download of gnomAD constraint data ("Constraint metrics TSV") taken from here: https://gnomad.broadinstitute.org/data. This has been converted to a csv and limited to MANE Ensembl transcript entries so there should only be one entry per gene symbol.

Users enter a gene symbol (e.g. BRCA2) and the app displays the missense Z and LoF LOEUF scores. 

The original file downloaded from gnomad was 'gnomad_constraint_1.csv', however this was updated to 'gnomad_constraint_1.1.csv' recently, which corresponds to the data currently shown in live gnomAD. This updated file has also been dowloaded and the app can be set to either file by changing the settings.py file.

Choose the file in app.py
