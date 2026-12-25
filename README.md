# Human Behaviour Recognition and Abnormal Activity Detection Using Video Analytics

## Project Overview
A Python-based project for human activity recognition and abnormal activity detection from video footage.

## Current Progress
Week 01 - Dataset Collection and Annotation: Completed.

- 400 KTH videos across four activities.
- 92 HUMOLS videos across three activities.
- 492 unique videos in total.
- 1,687 manifest records.
- Subject-independent KTH splits.
- Video-level HUMOLS splits.
- Dataset integrity checks completed.

## Technology
- Python 3.11.9
- Streamlit 1.69.0

## Project Structure
- app.py: Streamlit application
- Scripts/: Dataset preparation and verification
- annotations/: Original KTH annotations
- datasets/: Local video datasets
- outputs/: Combined clip manifest
- docs/: Project documentation

## Setup
Install dependencies:

python -m pip install -r requirements.txt

Run the application:

streamlit run app.py

Generate the manifest:

python .\Scripts\create_manifest.py

Verify the manifest:

python .\Scripts\verify_manifest.py

## Current Application Status
The current application supports video upload and preview. Human activity recognition and abnormal activity detection are planned for later development stages.

## Documentation
See docs/Week_01_Report.md for the Week 01 report.

## Dataset Note
Raw datasets are excluded from Git because of their size and licensing conditions. Obtain the datasets separately and place them in the expected local folders.
