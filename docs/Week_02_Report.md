# Week 02 Report: Video Clip Extraction and Frame Preprocessing

## 1. Objective

The objective of Week 02 was to extract fixed-length video clips, maintain consistent frame sampling, compare frame normalization methods, and inspect video samples for variations in lighting, blur, occlusion, and visibility.

## 2. Dataset Overview

The Week 01 dataset was used for preprocessing.

| Dataset | Activity Categories | Source Videos |
|---|---|---:|
| KTH | Boxing, Handwaving, Running, Walking | 400 |
| HUMOLS | Sitting, Lying, Standing | 92 |
| **Total** | **7 categories** | **492** |

The combined Week 01 manifest contained 1,687 annotation records:

- KTH: 1,595 interval-level records.
- HUMOLS: 92 video-level records.

The original training, validation, and testing assignments were preserved to prevent data leakage between splits.

## 3. Fixed-Length Clip Extraction

A Python script, `Scripts/prepare_clips.py`, was developed to extract fixed-length clips from the source videos using OpenCV.

### KTH Dataset

- Source videos: 400.
- Sampling rate: 25 FPS.
- Extracted frames per clip: 25.
- Clip duration: 1 second.
- Extraction: one centered clip from each annotated activity interval.
- Total extracted clips: 1,595.

The original annotation intervals were preserved. A readable alternative window was selected for one KTH source video that encountered a decoding error in another portion of the video.

### HUMOLS Dataset

- Source videos: 92.
- Sampling rate: 3 FPS.
- Extracted frames per clip: 6.
- Clip duration: 2 seconds.
- Extraction: one centered window per source video.
- Total extracted clips: 92.

Videos recorded at higher frame rates were sampled at 3 FPS. The original frame dimensions were preserved during extraction.

### Combined Extraction Results

| Dataset | Input Records | Successful Clips | Failed Clips |
|---|---:|---:|---:|
| KTH | 1,595 | 1,595 | 0 |
| HUMOLS | 92 | 92 | 0 |
| **Total** | **1,687** | **1,687** | **0** |

All extracted clips were saved under `outputs/week_02_clips/`, and their details were recorded in `outputs/week_02_clip_manifest.csv`.

## 4. Extraction Verification

The extracted clips were verified using automated checks.

The following results were obtained:

- Total manifest records: 1,687.
- Unique output clip IDs: 1,687.
- Duplicate output IDs: 0.
- Missing output files: 0.
- Unreadable output clips: 0.
- Incorrect frame counts: 0.
- Incorrect frame rates: 0.

The KTH clips contained exactly 25 frames at 25 FPS, while the HUMOLS clips contained exactly 6 frames at 3 FPS.

These checks confirmed that all 1,687 records were successfully extracted with their intended frame counts and sampling rates.

## 5. Visual Quality Inspection

A total of 14 selected samples were visually inspected, with two samples from each of the seven activity categories.

The inspection focused on activity visibility, person visibility, lighting conditions, blur, and possible occlusion.

### KTH Observations

- **Boxing:** Both samples showed one person with the full body visible. The activity was recognizable. Both videos appeared dark and blurry.
- **Handwaving:** Both samples showed one person with the full body visible. The activity was recognizable, but the videos appeared dark and blurry.
- **Running:** Both samples showed one person with the full body visible. The running activity was recognizable, although the videos appeared dark and blurry.
- **Walking:** Both samples showed one person with the full body visible. The walking activity was recognizable, but the videos appeared dark and blurry.

### HUMOLS Observations

- **Sitting:** Both samples clearly showed a sitting person. One sample showed a person reading a newspaper, while the other showed a person sitting without reading. Lighting and visibility were generally good.
- **Lying:** Both samples showed a person lying down with the full body visible. Lighting was good. One sample was slightly blurrier than the other.
- **Standing:** One sample showed a person from the back, with the activity still recognizable. The other showed only the upper body, making the standing activity less certain.

### Occlusion and Visibility Assessment

During the inspection of the 14 selected samples:

- No definite object-based or person-based occlusion was identified in the inspected samples.
- One Standing sample showed only the upper body, indicating limited visibility or camera framing.
- Another Standing sample showed the person from the back, representing a viewpoint limitation rather than confirmed occlusion.
- KTH samples showed noticeable darkness and blur, while the inspected HUMOLS samples generally had better lighting.

This was a qualitative sample-based assessment. It does not establish that the complete dataset is free from occlusion or visibility issues.

## 6. Resolution Analysis

The extracted clips contained different original resolutions.

| Resolution | Number of Clips |
|---|---:|
| 160 × 120 | 1,595 |
| 320 × 240 | 1 |
| 640 × 480 | 66 |
| 720 × 1280 | 16 |
| 1080 × 1920 | 1 |
| 1280 × 720 | 2 |
| 1920 × 1080 | 6 |
| **Total** | **1,687** |

A target resolution of 160 × 120 was selected as an initial preprocessing configuration.

To avoid changing the original aspect ratio, resizing with padding was implemented instead of directly stretching frames.

The extracted source clips were kept unchanged. Resizing is performed during frame preprocessing rather than generating another complete set of resized video files.

## 7. Pixel Normalization Experiment

A small normalization experiment was performed using one representative KTH frame and one representative HUMOLS frame.

Three pixel representations were compared:

1. Original pixel values: `uint8`, range 0–255.
2. Min-max scaling: `float32`, range 0–1, using division by 255.
3. Standardization: subtracting the frame mean and dividing by its standard deviation.

### Experimental Results

| Method | KTH Result | HUMOLS Result |
|---|---|---|
| Original | Min 9, Max 200 | Min 0, Max 255 |
| Scaling [0,1] | Min 0.0353, Max 0.7843 | Min 0.0000, Max 1.0000 |
| Standardization | Mean 0.0, Std 1.0 | Mean 0.0, Std 1.0 |

Scaling pixel values to the range [0,1] was selected as the initial preprocessing approach.

Standardization was also examined, but its effect on model performance has not yet been evaluated.

This experiment demonstrates the numerical differences between the methods; it does not establish which method provides better recognition accuracy.

## 8. Frame Preprocessing Implementation

A reusable preprocessing module, `Scripts/frame_preprocessing.py`, was developed.

It contains the following functions:

- `resize_with_padding()`: resizes a frame to the target dimensions while preserving its aspect ratio.
- `preprocess_frame()`: resizes the frame and converts pixel values to `float32` in the range [0,1].
- `read_preprocessed_frame()`: reads a specified frame from a video and applies preprocessing.

### Preprocessing Verification

One representative clip from each of the seven original resolution groups was tested.

All seven tests passed.

| Original Resolution | Preprocessing Result |
|---|---|
| 160 × 120 | PASS |
| 320 × 240 | PASS |
| 640 × 480 | PASS |
| 720 × 1280 | PASS |
| 1080 × 1920 | PASS |
| 1280 × 720 | PASS |
| 1920 × 1080 | PASS |

For all tested samples:

- Output frame shape: `(120, 160, 3)`.
- Data type: `float32`.
- Pixel value range: [0,1].
- Aspect ratio preserved using padding.

This confirms that the preprocessing function works with the tested resolution groups. It is not a complete frame-by-frame preprocessing audit of all 1,687 clips.

## 9. Limitations

- Visual quality inspection was performed on 14 selected samples, not every extracted clip.
- No definite occlusion was identified in the inspected samples, but the entire dataset has not been verified as occlusion-free.
- Some KTH samples showed noticeable darkness and blur.
- One Standing sample had limited body visibility, and another showed a rear viewpoint.
- The normalization comparison used one representative frame from each dataset.
- Preprocessing was tested using one representative clip from each of the seven resolution groups.
- The selected 160 × 120 target resolution and [0,1] scaling are initial preprocessing choices. Their effect on model accuracy will need to be evaluated during model development.

## 10. Conclusion

Week 02 preprocessing work was completed using the KTH and HUMOLS datasets.

A total of 1,687 fixed-length clips were successfully extracted with the intended frame counts and sampling rates. Automated verification confirmed that there were no missing or unreadable output clips, incorrect frame counts, incorrect frame rates, or duplicate output IDs.

Visual inspection was performed on 14 selected samples to assess activity visibility, lighting, blur, and possible occlusion. Resolution analysis and a pixel normalization experiment were also completed.

A reusable frame preprocessing module was implemented and tested on representative clips from all seven original resolution groups. It resizes frames to 160 × 120 while preserving aspect ratio and scales pixel values to [0,1].

The extracted clips, preprocessing scripts, updated manifest, and this report form the Week 02 deliverables.