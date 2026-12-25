
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_DIR / "datasets"
ANNOTATION_FILE = PROJECT_DIR / "annotations" / "00sequences.txt"

# KTH activity folders
activities = ["Boxing", "Handwaving", "Running", "Walking"]

# Read annotation records
annotation_ids = set()

with open(ANNOTATION_FILE, "r", encoding="utf-8") as file:
    for line in file:
        parts = line.split()

        if len(parts) >= 3 and parts[1] == "frames":
            annotation_ids.add(parts[0])

print("KTH VIDEO-ANNOTATION VERIFICATION")
print("=" * 45)

total_videos = 0
matched_videos = 0

for activity in activities:

    folder = DATASET_DIR / activity

    videos = list(folder.rglob("*.avi"))

    matched = 0
    unmatched = []

    for video in videos:

        # Remove _uncomp from filename
        video_id = video.stem.removesuffix("_uncomp")

        if video_id in annotation_ids:
            matched += 1
        else:
            unmatched.append(video.name)

    total_videos += len(videos)
    matched_videos += matched

    print(f"\n{activity}")
    print("Total videos:", len(videos))
    print("Matched:", matched)
    print("Unmatched:", len(unmatched))

    if unmatched:
        print("Unmatched examples:", unmatched[:5])

print("\n" + "=" * 45)
print("TOTAL VIDEOS:", total_videos)
print("TOTAL MATCHED:", matched_videos)
print("TOTAL UNMATCHED:", total_videos - matched_videos)
