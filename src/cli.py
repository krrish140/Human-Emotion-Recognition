import argparse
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

from .emotion_detector import EmotionDetector


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Human Emotion Recognition System",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("image", nargs="?", help="Path to an image file when no subcommand is provided.")
    parser.add_argument("--no-show", action="store_true", help="Do not display the annotated image")
    parser.add_argument("--no-mtcnn", action="store_true", help="Disable MTCNN face detection for faster startup")

    subparsers = parser.add_subparsers(dest="command", help="Select a mode")

    image_parser = subparsers.add_parser("image", help="Detect emotions in a local image file")
    image_parser.add_argument("path", help="Path to the image file")
    image_parser.add_argument("--no-show", action="store_true", help="Do not display the annotated image")
    image_parser.add_argument("--no-mtcnn", action="store_true", help="Disable MTCNN face detection for faster startup")

    webcam_parser = subparsers.add_parser("webcam", help="Run real-time webcam emotion detection")
    webcam_parser.add_argument("--no-mtcnn", action="store_true", help="Disable MTCNN face detection")

    gui_parser = subparsers.add_parser("gui", help="Open the desktop GUI application")

    return parser


def process_image(path: str, show: bool = True, mtcnn: bool = True) -> None:
    if cv2 is None:
        print("OpenCV is required for image display and webcam support. Install requirements with: pip install -r requirements.txt")
        return

    image = cv2.imread(path)
    if image is None:
        print(f"Failed to read image: {path}")
        return

    detector = EmotionDetector(mtcnn=mtcnn)
    detections = detector.detect_emotions(image)

    if not detections:
        print("No faces detected.")
    else:
        for index, face in enumerate(detections, start=1):
            box = face.get("box", (0, 0, 0, 0))
            emotions = face.get("emotions", {})
            top = max(emotions.items(), key=lambda item: item[1]) if emotions else (None, 0.0)
            print(f"Face {index}: {top[0]} ({top[1]:.2f}) box={box}")
            x, y, w, h = box
            cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
            if top[0] is not None:
                cv2.putText(image, f"{top[0]}: {top[1]:.2f}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

    if show:
        cv2.imshow("Emotion Recognition", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


def run_webcam(mtcnn: bool = True) -> None:
    from .webcam_demo import run

    run(mtcnn=mtcnn)


def run_gui() -> None:
    from .ui import EmotionApp

    app = EmotionApp()
    app.mainloop()


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "image":
        process_image(args.path, show=not args.no_show, mtcnn=not args.no_mtcnn)
    elif args.command == "webcam":
        run_webcam(mtcnn=not args.no_mtcnn)
    elif args.command == "gui":
        run_gui()
    elif args.image:
        process_image(args.image, show=not args.no_show, mtcnn=not args.no_mtcnn)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
