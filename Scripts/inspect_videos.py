
from pathlib import Path

dataset_path = Path("datasets")

for folder in sorted(dataset_path.iterdir()):

    if folder.is_dir():

        print("\nACTIVITY:", folder.name)
        print("-" * 40)

        videos = sorted(
            file for file in folder.rglob("*")
            if file.is_file()
            and file.suffix.lower() in {".avi", ".mp4", ".mov", ".mkv"}
        )

        for video in videos[:5]:
            print(video.name)
