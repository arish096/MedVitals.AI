import cv2
import os

FRAME_DIR = "outputs/frames"

os.makedirs(FRAME_DIR, exist_ok=True)


def extract_frames(video_path, interval=60):
    """
    Extract one frame every 'interval' frames.
    """

    cap = cv2.VideoCapture(video_path)

    frames = []

    count = 0
    saved = 0

    while True:

        success, frame = cap.read()

        if not success:
            break

        if count % interval == 0:

            filename = os.path.join(
                FRAME_DIR,
                f"frame_{saved}.jpg"
            )

            cv2.imwrite(filename, frame)

            frames.append(filename)

            saved += 1

        count += 1

    cap.release()

    return frames