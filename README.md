# Human Behaviour Recognition and Abnormal Activity Detection Using Video Analytics

## Project Overview

A Python-based video analytics project focused on human activity recognition and abnormal activity detection.

The project uses video datasets and computer vision techniques to prepare and process human activity videos for future model development.

## Project Progress

### Week 01 – Dataset Collection and Annotation
**Status: Completed**

- Selected and organized KTH and HUMOLS datasets.
- Collected 400 KTH videos across four activity categories.
- Collected 92 HUMOLS videos across three activity categories.
- Total: 492 unique source videos.
- Created a combined manifest containing 1,687 annotation records.
- Defined subject-independent splits for KTH.
- Defined video-level splits for HUMOLS.
- Completed dataset integrity and split verification.

### Week 02 – Video Clip Extraction and Frame Preprocessing
**Status: Completed**

- Extracted 1,687 fixed-length clips successfully.
- KTH clips: 25 frames at 25 FPS.
- HUMOLS clips: 6 frames at 3 FPS.
- Verified extracted clips for missing files, readability, frame counts and frame rates.
- Inspected 14 selected samples for activity visibility, lighting, blur and possible occlusion.
- Compared original pixel values, [0,1] scaling and standardization.
- Implemented frame resizing with aspect-ratio-preserving padding.
- Tested preprocessing on representative clips from all seven original resolution groups.

## Dataset Information

| Dataset | Activities | Videos |
|---|---|---:|
| KTH | Boxing, Handwaving, Running, Walking | 400 |
| HUMOLS | Sitting, Lying, Standing | 92 |
| **Total** | **7 activities** | **492** |

## Technology Stack

- Python 3.11.9
- Streamlit 1.69.0
- OpenCV 5.1.0.95
- NumPy 2.4.6
- Visual Studio Code
- Jupyter Notebook

## Project Structure

```text
Human_Behaviour_Recognition/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── Scripts/
│   ├── check_kth_matching.py
│   ├── count_videos.py
│   ├── create_manifest.py
│   ├── inspect_videos.py
│   ├── verify_manifest.py
│   ├── prepare_clips.py
│   └── frame_preprocessing.py
│
├── annotations/
│
├── datasets/
│
├── outputs/
│   ├── clip_manifest.csv
│   ├── week_02_clip_manifest.csv
│   └── week_02_clips/
│
└── docs/
    ├── Week_01_Report.md
    └── Week_02_Report.md
```

*Note: Raw datasets, original annotation files and extracted video clips are maintained locally and excluded from Git where appropriate. The structure above shows the main project organization.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Keyurrr23/Human_Behaviour_Recognition.git
cd Human_Behaviour_Recognition
```

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

## Dataset Preparation and Verification

Generate the combined Week 01 manifest:

```bash
python .\Scripts\create_manifest.py
```

Verify the manifest:

```bash
python .\Scripts\verify_manifest.py
```

Extract Week 02 fixed-length clips:

```bash
python .\Scripts\prepare_clips.py
```

## Frame Preprocessing

The `Scripts/frame_preprocessing.py` module provides reusable functions for:

- Resizing video frames to 160 × 120.
- Preserving the original aspect ratio using padding.
- Converting pixel values to the [0,1] range.
- Reading and preprocessing individual video frames.

## Current Application Status

The current Streamlit application supports video uploading and previewing.

Human activity recognition, trained model integration and abnormal activity detection are planned for subsequent development stages.

## Documentation

Detailed weekly reports are available in the `docs/` directory:

- `Week_01_Report.md` – Dataset collection, activity annotation and dataset splitting.
- `Week_02_Report.md` – Fixed-length clip extraction, verification, visual inspection and frame preprocessing.

## Dataset and Licensing Note

The raw datasets are excluded from the Git repository because of their size and licensing conditions.

Obtain the datasets separately and place them in the expected local project folders before running the dataset preparation scripts.

Check the original dataset licenses and usage conditions before redistributing any dataset files or using them for commercial purposes.