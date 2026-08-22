import cv2 as cv
 
# Open the source video for frame-by-frame reading.
cap = cv.VideoCapture('BMW_scenic.mp4')
# Track the sequential number for each extracted frame.
count = 0
while cap.isOpened():
    # Read the next frame from the video.
    ret, frame = cap.read()
 
    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...\n\n")
        break
    # Save the current frame with its sequential index.
    frameCount = count
    cv.imwrite(f'frames/BMWScenic{frameCount}.jpg', frame)
    count += 1
# Release the video resource after processing.
cap.release()
# Close any OpenCV windows.
cv.destroyAllWindows()