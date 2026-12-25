
from pathlib import Path

# Dataset folder
dataset_path = Path("datasets")

# Supported video formats
video_extensions = {".avi", ".mp4", ".mov", ".mkv"}

print("VIDEO COUNT BY ACTIVITY")
print("------------------------")

for folder in dataset_path.iterdir():

    if folder.is_dir():

        videos = [
            file for file in folder.rglob("*")
            if file.is_file() and file.suffix.lower() in video_extensions
        ]

        print(f"{folder.name}: {len(videos)} videos")

print("------------------------")
print("Video counting completed!")
