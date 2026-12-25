# WEEK 01 – Dataset Collection and Annotation

## 1. Project Title

**Human Behaviour Recognition and Abnormal Activity Detection Using Video Analytics**

## 2. Objective

The objective of Week 01 was to collect labeled human activity videos, define observable activity categories, prepare video annotations, and create a structured dataset manifest for future model development.

## 3. Dataset Collection

Two datasets were selected for the initial implementation.

### 3.1 KTH Human Action Dataset

- Total downloaded videos: 400
- Video format: AVI
- Selected activities:
  - Boxing
  - Handwaving
  - Running
  - Walking
- Each selected category contains 100 videos.
- Official frame-level annotations were obtained from `00sequences.txt`.

### 3.2 HUMOLS Dataset

- Total available local videos: 92
- Video format: MP4
- Selected activities:
  - Sitting: 81 videos
  - Lying: 7 videos
  - Standing: 4 videos
- HUMOLS annotations are represented at video level.

## 4. Combined Dataset Summary

| Activity | Dataset | Manifest Records |
|---|---|---:|
| Boxing | KTH | 397 |
| Handwaving | KTH | 398 |
| Running | KTH | 400 |
| Walking | KTH | 400 |
| Sitting | HUMOLS | 81 |
| Lying | HUMOLS | 7 |
| Standing | HUMOLS | 4 |
| **Total** | | **1,687** |

**Total unique videos: 492**

Note: KTH counts represent annotated clip records, not unique videos. HUMOLS counts represent video-level records.

## 5. Annotation and Manifest Preparation

A combined CSV manifest was generated using Python.

**File location:** `outputs/clip_manifest.csv`

The manifest includes:

- Dataset source
- Annotation level
- Clip ID
- Video ID
- Video path
- Subject ID
- Activity label
- Recording condition
- Start frame
- End frame
- Dataset split
- Annotation type

KTH uses official frame-level interval annotations. HUMOLS uses video-level activity labels.

## 6. Dataset Splitting

### 6.1 KTH Dataset

KTH was divided using official subject-independent splits.

| Split | Clip Records |
|---|---:|
| Training | 508 |
| Validation | 512 |
| Testing | 575 |
| **Total** | **1,595** |

### 6.2 HUMOLS Dataset

HUMOLS videos were split independently within each activity category using a reproducible random seed (`42`).

| Activity | Training | Validation | Testing | Total |
|---|---:|---:|---:|---:|
| Sitting | 48 | 16 | 17 | 81 |
| Lying | 4 | 1 | 2 | 7 |
| Standing | 2 | 1 | 1 | 4 |
| **Total** | **54** | **18** | **20** | **92** |

HUMOLS uses video-level splitting because verified subject IDs are unavailable.

### 6.3 Combined Dataset Splits

| Split | Manifest Records |
|---|---:|
| Training | 562 |
| Validation | 530 |
| Testing | 595 |
| **Total** | **1,687** |

## 7. Dataset Verification

The following integrity checks were completed on the combined manifest.

| Verification | Result |
|---|---:|
| Total manifest records | 1,687 |
| Unique videos | 492 |
| Duplicate clip IDs | 0 |
| Videos appearing in multiple splits | 0 |
| Missing video files | 0 |
| Unassigned records | 0 |

All 492 video paths were verified successfully.

The manifest was also regenerated twice and produced identical SHA256 hashes, confirming reproducible output.

## 8. Dataset Limitations and Ambiguous Categories

1. Only four of the six KTH activity categories were downloaded.
2. There are 199 KTH annotation records without matching local videos because the corresponding categories were not downloaded.
3. HUMOLS has an imbalanced distribution, with significantly more sitting videos than lying and standing videos.
4. HUMOLS contains video-level annotations rather than frame-level intervals.
5. Subject IDs are not assigned to HUMOLS records because verified subject metadata is unavailable.
6. HUMOLS splitting is video-independent, not subject-independent. The dataset's small standing category also limits the reliability of its evaluation results.
7. KTH and HUMOLS contain different activity types and annotation formats. These differences must be considered during model training.
8. KTH annotations contain different numbers of intervals for some videos. The original annotations were retained without creating artificial intervals.
9. Activity labels were preserved from the dataset annotations. Mixed activities, transitions, and uncertain frame-level boundaries were not manually relabeled or assigned unsupported annotations.

## 9. Conclusion

Week 01 successfully completed the initial dataset collection, activity categorization, annotation preparation, dataset splitting, and combined manifest verification.

A total of 492 unique videos were collected from KTH and HUMOLS, producing 1,687 manifest records.

The dataset is organized, split, and verified for the next stage of the project: video preprocessing and frame extraction.

---

**Project:** Human Behaviour Recognition and Abnormal Activity Detection Using Video Analytics

**Milestone:** Week 01 – Completed