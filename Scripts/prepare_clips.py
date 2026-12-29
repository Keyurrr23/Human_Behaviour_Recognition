
from pathlib import Path
import csv
import cv2

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

MANIFEST_FILE = PROJECT_DIR / "outputs" / "clip_manifest.csv"

OUTPUT_DIR = PROJECT_DIR / "outputs" / "week_02_clips"
OUTPUT_MANIFEST = PROJECT_DIR / "outputs" / "week_02_clip_manifest.csv"


# --------------------------------------------------
# EXTRACTION SETTINGS
# --------------------------------------------------

# KTH: one second at the original 25 FPS
KTH_FPS = 25
KTH_FRAMES = 25

# HUMOLS: two seconds sampled at 3 FPS
HUMOLS_FPS = 3
HUMOLS_FRAMES = 6
HUMOLS_DURATION = 2

FOURCC = cv2.VideoWriter_fourcc(*"mp4v")


# --------------------------------------------------
# OUTPUT MANIFEST COLUMNS
# --------------------------------------------------

fieldnames = [
    "dataset_source",
    "source_clip_id",
    "output_clip_id",
    "source_video_id",
    "video_path",
    "activity_label",
    "split",
    "annotation_level",
    "annotation_type",
    "window_start_sec",
    "window_duration_sec",
    "source_start_frame",
    "source_end_frame_inclusive",
    "source_fps",
    "output_fps",
    "output_frame_count",
    "width",
    "height"
]


# --------------------------------------------------
# READ WEEK 01 MANIFEST
# --------------------------------------------------

with MANIFEST_FILE.open(
    "r",
    newline="",
    encoding="utf-8-sig"
) as file:

    reader = csv.DictReader(file)
    records = list(reader)


# --------------------------------------------------
# CREATE OUTPUT DIRECTORY
# --------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_records = []
errors = []


# --------------------------------------------------
# FUNCTION: SAVE VIDEO CLIP
# --------------------------------------------------

def save_clip(
    source_path,
    output_path,
    frame_indices,
    output_fps,
    width,
    height
):

    cap = cv2.VideoCapture(str(source_path))

    if not cap.isOpened():
        raise ValueError("Unable to open source video")

    writer = cv2.VideoWriter(
        str(output_path),
        FOURCC,
        output_fps,
        (width, height)
    )

    if not writer.isOpened():
        cap.release()
        raise ValueError("Unable to create output video")

    written = 0

    try:

        # Seek once to the first required frame.
        first_index = frame_indices[0]

        cap.set(cv2.CAP_PROP_POS_FRAMES, first_index)

        current_index = first_index

        # Read frames sequentially.
        for target_index in frame_indices:

            while current_index <= target_index:

                success, frame = cap.read()

                if not success:
                    raise ValueError(
                        f"Unable to read frame {current_index}"
                    )

                if current_index == target_index:

                    if (
                        frame.shape[1] != width
                        or frame.shape[0] != height
                    ):
                        raise ValueError(
                            "Unexpected frame dimensions"
                        )

                    writer.write(frame)
                    written += 1

                current_index += 1

    except Exception:

        writer.release()
        cap.release()

        if output_path.exists():
            output_path.unlink()

        raise

    writer.release()
    cap.release()

    if written != len(frame_indices):
        raise ValueError("Incorrect output frame count")


# --------------------------------------------------
# PROCESS ALL MANIFEST RECORDS
# --------------------------------------------------

for index, row in enumerate(records, start=1):

    dataset = row["dataset_source"]

    source_path = PROJECT_DIR / row["video_path"]

    output_clip_id = f'{row["clip_id"]}_w01'

    dataset_output_dir = OUTPUT_DIR / dataset
    dataset_output_dir.mkdir(parents=True, exist_ok=True)

    output_path = (
        dataset_output_dir / f"{output_clip_id}.mp4"
    )

    try:

        # ------------------------------------------
        # READ SOURCE VIDEO PROPERTIES
        # ------------------------------------------

        cap = cv2.VideoCapture(str(source_path))

        if not cap.isOpened():
            raise ValueError("Unable to open source video")

        source_fps = cap.get(cv2.CAP_PROP_FPS)

        total_frames = int(
            cap.get(cv2.CAP_PROP_FRAME_COUNT)
        )

        width = int(
            cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        )

        height = int(
            cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        )

        cap.release()

        if (
            source_fps <= 0
            or total_frames <= 0
            or width <= 0
            or height <= 0
        ):
            raise ValueError("Invalid video properties")

        video_duration = total_frames / source_fps


        # ------------------------------------------
        # KTH DATASET
        # ------------------------------------------

        if dataset == "KTH":

            # KTH annotations use 1-based inclusive
            # frame numbering.
            start = int(row["start_frame"]) - 1

            end = int(row["end_frame_inclusive"])

            interval_length = end - start

            if interval_length < KTH_FRAMES:
                raise ValueError(
                    "KTH interval shorter than one second"
                )

            # Normally select a centered one-second window.
            centered_start = (
                start
                + (interval_length - KTH_FRAMES) // 2
            )

            # Verified alternative window for the damaged
            # source interval. All 25 frames were tested.
            if (
                row["clip_id"]
                == "person01_boxing_d4_clip04"
            ):
                centered_start = 270

            # Ensure the selected window remains inside
            # the original annotated interval.
            if (
                centered_start < start
                or centered_start + KTH_FRAMES > end
            ):
                raise ValueError(
                    "Selected KTH window outside annotation"
                )

            frame_indices = list(
                range(
                    centered_start,
                    centered_start + KTH_FRAMES
                )
            )

            output_fps = KTH_FPS

            window_start_sec = (
                centered_start / source_fps
            )

            window_duration = 1.0

            # Convert selected indices back to
            # 1-based inclusive frame numbering.
            source_start_frame = centered_start + 1

            source_end_frame = (
                centered_start + KTH_FRAMES
            )


        # ------------------------------------------
        # HUMOLS DATASET
        # ------------------------------------------

        elif dataset == "HUMOLS":

            if video_duration < HUMOLS_DURATION:
                raise ValueError(
                    "HUMOLS video shorter than two seconds"
                )

            # Find the beginning of the centered
            # two-second window in source-frame coordinates.
            start_frame = int(
                (
                    (video_duration - HUMOLS_DURATION) / 2
                ) * source_fps
            )

            # Sample six distinct frames at approximately
            # three frames per second.
            frame_indices = [
                start_frame
                + round(sample * source_fps / HUMOLS_FPS)
                for sample in range(HUMOLS_FRAMES)
            ]

            if len(set(frame_indices)) != HUMOLS_FRAMES:
                raise ValueError(
                    "Duplicate sampled frame indices"
                )

            if min(frame_indices) < 0:
                raise ValueError(
                    "Sampled frame is before video start"
                )

            if max(frame_indices) >= total_frames:
                raise ValueError(
                    "Sampled frame exceeds video length"
                )

            output_fps = HUMOLS_FPS

            window_start_sec = (
                start_frame / source_fps
            )

            window_duration = HUMOLS_DURATION

            # HUMOLS samples are non-contiguous.
            # Therefore, these interval fields remain blank.
            source_start_frame = ""
            source_end_frame = ""


        else:

            raise ValueError(
                f"Unknown dataset: {dataset}"
            )


        # ------------------------------------------
        # SAVE EXTRACTED CLIP
        # ------------------------------------------

        save_clip(
            source_path,
            output_path,
            frame_indices,
            output_fps,
            width,
            height
        )


        # ------------------------------------------
        # RECORD SUCCESSFUL EXTRACTION
        # ------------------------------------------

        output_records.append({

            "dataset_source": dataset,

            "source_clip_id": row["clip_id"],

            "output_clip_id": output_clip_id,

            "source_video_id": row["video_id"],

            "video_path": str(
                output_path.relative_to(PROJECT_DIR)
            ),

            "activity_label": row["activity_label"],

            "split": row["split"],

            "annotation_level": row["annotation_level"],

            "annotation_type": row["annotation_type"],

            "window_start_sec": round(
                window_start_sec, 4
            ),

            "window_duration_sec": window_duration,

            "source_start_frame": source_start_frame,

            "source_end_frame_inclusive": source_end_frame,

            "source_fps": round(source_fps, 4),

            "output_fps": output_fps,

            "output_frame_count": len(frame_indices),

            "width": width,

            "height": height
        })


    except Exception as error:

        errors.append({

            "source_clip_id": row["clip_id"],

            "error": str(error)

        })


    # Progress display
    if index % 100 == 0:

        print(
            f"Processed {index}/{len(records)} records"
        )


# --------------------------------------------------
# SAVE WEEK 02 MANIFEST
# --------------------------------------------------

with OUTPUT_MANIFEST.open(
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(output_records)


# --------------------------------------------------
# EXTRACTION SUMMARY
# --------------------------------------------------

print("\nWEEK 02 EXTRACTION SUMMARY")
print("=" * 40)

print("Input records:", len(records))

print(
    "Successfully extracted:",
    len(output_records)
)

print(
    "Failed records:",
    len(errors)
)

for dataset in ("KTH", "HUMOLS"):

    count = sum(
        row["dataset_source"] == dataset
        for row in output_records
    )

    print(f"{dataset} clips:", count)


print("\nOutput manifest:")
print(OUTPUT_MANIFEST)


# --------------------------------------------------
# DISPLAY ERRORS
# --------------------------------------------------

if errors:

    print("\nEXTRACTION ERRORS:")

    for error in errors[:20]:
        print(error)

    print("\nTotal errors:", len(errors))

else:

    print("\nAll clips extracted successfully.")
