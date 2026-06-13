import os
import warnings

# Suppress TensorFlow warnings and logging
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
warnings.filterwarnings('ignore', category=UserWarning)

try:
    import cv2
except Exception:
    cv2 = None

_FER_AVAILABLE = True
try:
    try:
        from fer import FER
    except Exception:
        from fer.fer import FER
except Exception:
    FER = None
    _FER_AVAILABLE = False


class EmotionDetector:
    """Detect emotions in faces from OpenCV frames."""

    def __init__(self, mtcnn: bool = True) -> None:
        if not _FER_AVAILABLE:
            raise RuntimeError(
                "The 'fer' package is not installed. Activate the virtualenv and run: pip install -r requirements.txt"
            )
        self.detector = FER(mtcnn=mtcnn)

    @staticmethod
    def _to_rgb(frame):
        if cv2 is None:
            return frame
        try:
            return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        except Exception:
            return frame

    def top_emotion(self, frame):
        rgb = self._to_rgb(frame)
        return self.detector.top_emotion(rgb)

    def detect_emotions(self, frame):
        rgb = self._to_rgb(frame)
        return self.detector.detect_emotions(rgb)
