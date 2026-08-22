#This file serves to stitch together files that show continuity.
import json
import shutil
from pathlib import Path
import os
# Get the script's directory as a Path object
BASE_DIR = Path(__file__).resolve().parent

load_file = BASE_DIR / "scenicscenes.json"
source_dir = BASE_DIR / "frames"
dest_dir = BASE_DIR / "new_frames"

dest_dir.mkdir(parents=True, exist_ok=True)

def copy_frames():
    with open(load_file, "r", encoding="utf-8") as file:
        data = json.load(file)
        
    for i in range(len(data["scenes"]) - 1):
        current_file_num = data["scenes"][i]["file Number"]
        next_file_num = data["scenes"][i + 1]["file Number"]
        
        if next_file_num - current_file_num == 1:
            print(f"Perfect sequence: {next_file_num} comes right after {current_file_num}")
            
            # Target the specific source file directly instead of iterating through the folder
            target_file = source_dir / f"BMWScenic{current_file_num}.jpg"
            if target_file.is_file():
                shutil.copy2(target_file, dest_dir / target_file.name)
        else:
            gap_size = next_file_num - current_file_num - 1
            print(f"⚠️ Jump cut detected! Frame skipped from {current_file_num} to {next_file_num} (Missing {gap_size} frames)")

async def stitchvideo():
    print("Copying select frames...\n")
    copy_frames()

    print("Sorting frames...\n")
    frames_glob = os.path.join(BASE_DIR, "new_frames", "BMWScenic*.jpg")
    input_file = os.path.join(BASE_DIR, "input.txt")
    output_file = os.path.join(BASE_DIR, "output.mp4")

    # Generate input.txt using shell pipeline
    os.system(f'ls -1 {frames_glob} | sort -V | sed "s/^/file \'/" | sed "s/$/\'/" > "{input_file}"')

    print("Stitching frames...\n")
    os.system(f'ffmpeg -y -r 24 -f concat -safe 0 -i "{input_file}" -c:v libvpx-vp9 -b:v 2000k -crf 31 "{output_file}"')
