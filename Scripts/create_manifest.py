
from pathlib import Path
import csv
import re
from collections import Counter
import random
# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_DIR / "datasets"
ANNOTATION_FILE = PROJECT_DIR / "annotations" / "00sequences.txt"
OUTPUT_DIR = PROJECT_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# ==========================================
# 2. KTH SUBJECT SPLITS
# ==========================================

train_subjects = {
    "person11", "person12", "person13", "person14",
    "person15", "person16", "person17", "person18"
}

validation_subjects = {
    "person19", "person20", "person21", "person23",
    "person24", "person25", "person01", "person04"
}

test_subjects = {
    "person22", "person02", "person03", "person05",
    "person06", "person07", "person08", "person09",
    "person10"
}


def get_split(subject_id):
    if subject_id in train_subjects:
        return "train"
    elif subject_id in validation_subjects:
        return "validation"
    elif subject_id in test_subjects:
        return "test"
    return "unknown"


# ==========================================
# 3. COMMON MANIFEST COLUMNS
# ==========================================

fieldnames = [
    "dataset_source",
    "annotation_level",
    "clip_id",
    "video_id",
    "video_path",
    "subject_id",
    "activity_label",
    "recording_condition",
    "start_frame",
    "end_frame_inclusive",
    "split",
    "annotation_type"
]

manifest = []

# ==========================================
# 4. PROCESS KTH DATASET
# ==========================================

kth_activities = [
    "Boxing", "Handwaving", "Running", "Walking"
]

kth_video_lookup = {}

for activity in kth_activities:
    folder = DATASET_DIR / activity

    for video in folder.rglob("*.avi"):
        video_id = video.stem.removesuffix("_uncomp")
        kth_video_lookup[video_id] = video

matched_videos = set()
unmatched_annotations = []

with open(ANNOTATION_FILE, "r", encoding="utf-8") as file:

    for line in file:
        parts = line.split()

        if len(parts) < 3 or parts[1] != "frames":
            continue

        video_id = parts[0]

        if video_id not in kth_video_lookup:
            unmatched_annotations.append(video_id)
            continue

        matched_videos.add(video_id)

        match = re.match(
            r"^(person\d+)_(.+)_(d\d+)$",
            video_id
        )

        if not match:
            continue

        subject_id, activity, condition = match.groups()

        intervals = re.findall(
            r"(\d+)-(\d+)",
            " ".join(parts[2:])
        )

        for index, interval in enumerate(intervals, start=1):

            start_frame = int(interval[0])
            end_frame = int(interval[1])

            manifest.append({
                "dataset_source": "KTH",
                "annotation_level": "clip",
                "clip_id": f"{video_id}_clip{index:02d}",
                "video_id": video_id,
                "video_path": str(
                    kth_video_lookup[video_id].relative_to(PROJECT_DIR)
                ),
                "subject_id": subject_id,
                "activity_label": activity,
                "recording_condition": condition,
                "start_frame": start_frame,
                "end_frame_inclusive": end_frame,
                "split": get_split(subject_id),
                "annotation_type": "official_KTH_frame_interval"
            })


# ==========================================
# 5. PROCESS HUMOLS DATASET
# ==========================================

# 5. PROCESS HUMOLS DATASET

humols_activities = ["Sitting", "Lying", "Standing"]
humols_counts = Counter()

rng = random.Random(42)

for activity in humols_activities:
    folder = DATASET_DIR / "HUMOLS" / activity
    videos = sorted(folder.glob("*.mp4"))

    if len(videos) < 3:
        raise ValueError(
            f"Not enough videos to split HUMOLS activity: {activity}"
        )

    rng.shuffle(videos)

    total = len(videos)

    train_count = int(total * 0.60)
    validation_count = int(total * 0.20)
    test_count = total - train_count - validation_count

    # Ensure every activity appears in all three splits.
    if validation_count == 0:
        validation_count = 1
        test_count -= 1

    if test_count == 0:
        test_count = 1
        train_count -= 1

    video_splits = (
        ["train"] * train_count
        + ["validation"] * validation_count
        + ["test"] * test_count
    )

    for video, split in zip(videos, video_splits):
        video_id = f"humols_{video.stem}"

        manifest.append({
            "dataset_source": "HUMOLS",
            "annotation_level": "video",
            "clip_id": video_id,
            "video_id": video_id,
            "video_path": str(video.relative_to(PROJECT_DIR)),
            "subject_id": "",
            "activity_label": activity.lower(),
            "recording_condition": "",
            "start_frame": "",
            "end_frame_inclusive": "",
            "split": split,
            "annotation_type": "official_HuMoLS_video_level_label"
        })

        humols_counts[activity.lower()] += 1
# ==========================================
# 6. SAVE COMBINED MANIFEST
# ==========================================

output_file = OUTPUT_DIR / "clip_manifest.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(manifest)


# ==========================================
# 7. DISPLAY RESULTS
# ==========================================

kth_records = [
    row for row in manifest
    if row["dataset_source"] == "KTH"
]

humols_records = [
    row for row in manifest
    if row["dataset_source"] == "HUMOLS"
]

print("\nWEEK 01 - COMBINED MANIFEST RESULTS")
print("=" * 45)

print("\nKTH DATASET")
print("Videos found:", len(kth_video_lookup))
print("Videos matched:", len(matched_videos))
print("Unmatched annotation records:", len(unmatched_annotations))
print("KTH clip records:", len(kth_records))

print("\nHUMOLS DATASET")
print("Sitting:", humols_counts["sitting"])
print("Lying:", humols_counts["lying"])
print("Standing:", humols_counts["standing"])
print("Total HUMOLS videos:", len(humols_records))

print("\nCOMBINED DATASET")
print("Total unique videos:",
      len(kth_video_lookup) + len(humols_records))
print("Total manifest records:", len(manifest))

print("\nActivity-wise records:")

activity_counts = Counter(
    row["activity_label"] for row in manifest
)

for activity, count in sorted(activity_counts.items()):
    print(f"{activity}: {count}")

print("\nSplit-wise records:")

split_counts = Counter(row["split"] for row in manifest)

for split in ["train", "validation", "test", "unknown", "unassigned"]:
    print(f"{split}: {split_counts[split]}")

print("\nManifest saved at:")
print(output_file)
