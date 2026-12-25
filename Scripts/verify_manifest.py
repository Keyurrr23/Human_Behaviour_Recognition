
import csv
from pathlib import Path
from collections import Counter

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = PROJECT_ROOT / "outputs" / "clip_manifest.csv"
ANNOTATION_PATH = PROJECT_ROOT / "annotations" / "00sequences.txt"

# Read manifest
with open(MANIFEST_PATH, "r", newline="", encoding="utf-8") as file:
    clips = list(csv.DictReader(file))

# Basic verification
activity_counts = Counter(row["activity_label"] for row in clips)
video_counts = Counter(row["video_id"] for row in clips)

print("\n========== MANIFEST VERIFICATION ==========")

print("\nActivity-wise clip records:")
for activity, count in sorted(activity_counts.items()):
    print(f"{activity}: {count}")

print("\nTotal unique videos:", len(video_counts))
print("Total clip records:", len(clips))

print("\nNumber of clips per video:")
for count, videos in sorted(Counter(video_counts.values()).items()):
    print(f"{count} clips: {videos} videos")

# Find videos with fewer than 4 annotation intervals
three_clip_videos = [
    video_id for video_id, count in video_counts.items()
    if count == 3
]

print("\nVideos with exactly 3 clips:")
for video_id in sorted(three_clip_videos):
    print(video_id)

# Compare with original KTH annotations
manifest_video_ids = set(video_counts.keys())
annotation_lines = []

with open(ANNOTATION_PATH, "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()
        if len(parts) >= 3 and parts[1] == "frames":
            annotation_lines.append((parts[0], line.strip()))

unmatched = [
    video_id for video_id, _ in annotation_lines
    if video_id not in manifest_video_ids
]

print("\nAnnotation records without downloaded videos:", len(unmatched))
print("These may belong to activity categories not downloaded.")

# Display original annotation lines for the 3-clip videos
print("\n========== ORIGINAL ANNOTATION CHECK ==========")

three_clip_ids = set(three_clip_videos)

for video_id, original_line in annotation_lines:
    if video_id in three_clip_ids:
        print(original_line)

print("\n========== VERIFICATION COMPLETE ==========")
