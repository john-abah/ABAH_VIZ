import json
import cv2 as cv
import os
import shutil
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
async def extract_json(code):
    # Extract the JSON code block from a response while avoiding the surrounding markdown fences.
    # This makes the output easier to understand and debug when updating the workflow.
    if "```json" in code:
        placeholder = "_NEWLINE_"
        new_code = ""
        new_reply = code.replace('\n"', placeholder)
        new_reply = new_reply.split("\n")
        tag1 = len(new_reply) - 1 - new_reply[::-1].index("```json")

        # Find closing tag; if absent due to truncation, read to the end
        if "```" in new_reply[tag1 + 1 :]:
            tag2 = len(new_reply) - 1 - new_reply[::-1].index("```")
            content = new_reply[tag1 + 1 : tag2]
        else:
            content = new_reply[tag1 + 1 :]

        for i in content:
            new_code += i + "\n"

        new_reply = new_code.replace(placeholder, '\\n"').strip()

        # Ensure valid JSON ending if truncated or ending with trailing characters like '?'
        if not new_reply.endswith("}"):
            if new_reply.endswith("?"):
                new_reply = new_reply[:-1].rstrip()
            new_reply += "\n}"

        return new_reply
    else:
        return "{}"
async def add_json(json_file, new_json):
    # Load the existing scene data before adding a scenic result.
    json_file = f"{BASE_DIR}/scenicscenes.json"
    with open(json_file, "r+", encoding="utf-8") as file:
        data = json.load(file)
        is_scenic = new_json.get("is_scenic")
        if is_scenic == "True":
            # Append only responses identified as scenic scenes.
            data["scenes"].append(new_json)
            file.seek(0)
            json.dump(data, file, indent=4)

async def collectFrames(video):
    print("Extracting frames...\n\n")
    video_path = os.path.join(BASE_DIR, video)
    # Read frames from the supplied video until the stream ends.
    cap = cv.VideoCapture(video_path)
    count = 0
    while cap.isOpened():
        ret, frame = cap.read()
 
        # if frame is read correctly ret is True
        if not ret:
            print("Can't receive frame (stream end?). Exiting ...")
            break
        # Save each extracted frame using its sequential frame number.
        frameCount = count
        output_path = os.path.join(BASE_DIR, "frames", f"BMWScenic{frameCount}.jpg")
        cv.imwrite(output_path, frame)
        count += 1
    cap.release()
    cv.destroyAllWindows()



async def fileCreation():
    print("Generating Files...\n")
    # Build absolute paths relative to the script's location
    frames_dir = os.path.join(BASE_DIR, "frames")
    new_frames_dir = os.path.join(BASE_DIR, "new_frames")
    json_file = os.path.join(BASE_DIR, "scenicscenes.json")
    
    os.makedirs(frames_dir, exist_ok=True)
    os.makedirs(new_frames_dir, exist_ok=True)
    
    data = {"scenes": []}
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
async def get_frame_count():
    # Return the number of scenes currently recorded in the JSON file.
    json_path = os.path.join(BASE_DIR, "scenicscenes.json")
    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return len(data["scenes"])