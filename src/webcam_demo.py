import os
import warnings
from typing import Any, Optional, Tuple

# Suppress TensorFlow warnings and logging
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
warnings.filterwarnings('ignore', category=UserWarning)

try:
    import cv2
except Exception:
    cv2: Any = None

from .emotion_detector import EmotionDetepip install -e .ctor


def open_camera(max_index: int = 4) -> Tuple[Optional[Any], Optional[int], Optional[int]]:
    if cv2 is None:
        return None, None, None

    backends = []
    if hasattr(cv2, 'CAP_DSHOW'):
        backends.append(cv2.CAP_DSHOW)
    if hasattr(cv2, 'CAP_ANY'):
        backends.append(cv2.CAP_ANY)

    if not backends:
        backends.append(None)

    for backend in backends:
        for idx in range(max_index):
            cap = cv2.VideoCapture(idx) if backend is None else cv2.VideoCapture(idx, backend)
            if cap is not None and cap.isOpened():
                return cap, idx, backend
            if cap is not None:
                cap.release()
    return None, None, None


def run(mtcnn: bool = True):
    if cv2 is None:
        print("OpenCV is not installed. Install requirements with: pip install -r requirements.txt")
        return

    cap, idx, backend = open_camera()
    if cap is None:
        print("Cannot open webcam. Close other camera apps and ensure camera permissions are enabled.")
        return

    print(f"Using camera index={idx} backend={backend}")
    detector = EmotionDetector(mtcnn=mtcnn)

    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            print("Failed to grab frame — stopping.")
            break

        detections = detector.detect_emotions(frame)
        for face in detections:
            x, y, w, h = face.get("box", (0, 0, 0, 0))
            emotions = face.get("emotions", {})
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            if emotions:
                top = max(emotions.items(), key=lambda kv: kv[1])
                label = f"{top[0]}: {top[1]:.2f}"
                cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

        cv2.imshow("Emotion Recognition", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            cv2.imwrite("snapshot.jpg", frame)
            print("Saved snapshot.jpg")

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
