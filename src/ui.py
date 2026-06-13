import os
import threading
import time
import warnings
import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser

# Suppress TensorFlow warnings and logging
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
warnings.filterwarnings('ignore', category=UserWarning)

import cv2
from PIL import Image, ImageDraw, ImageTk

from .emotion_detector import EmotionDetector

DEFAULT_CREDENTIALS = {
    "admin": "password123",
    "user": "emotion",
}

SUPPORT_INFO = {
    "email": "support@emotiondetector.com",
    "phone": "+1-800-EMOTION",
    "website": "https://emotiondetector.example.com",
    "hours": "Mon-Fri: 9 AM - 6 PM EST",
}


class ModernButton(tk.Button):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.config(
            relief=tk.FLAT,
            bd=0,
            padx=12,
            pady=8,
            font=("Segoe UI", 10, "bold"),
            bg="#0078D4",
            fg="white",
            cursor="hand2",
            activebackground="#005A9E",
            activeforeground="white",
            highlightthickness=0,
            borderwidth=0,
        )


class ContactUsFrame(tk.Frame):
    def __init__(self, parent, on_back, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.on_back = on_back
        self.config(bg="#F0F0F0")

        header = tk.Frame(self, bg="#0078D4")
        header.pack(fill=tk.X)
        tk.Label(header, text="Contact Us & Support", font=("Segoe UI", 16, "bold"), fg="white", bg="#0078D4").pack(pady=12)

        content = tk.Frame(self, bg="#F0F0F0")
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(content, text="Get in Touch", font=("Segoe UI", 14, "bold"), bg="#F0F0F0").pack(anchor="w", pady=(0, 10))

        for label, value in [
            ("Email:", SUPPORT_INFO["email"]),
            ("Phone:", SUPPORT_INFO["phone"]),
            ("Website:", SUPPORT_INFO["website"]),
            ("Support Hours:", SUPPORT_INFO["hours"]),
        ]:
            frame = tk.Frame(content, bg="#F0F0F0")
            frame.pack(anchor="w", pady=6)
            tk.Label(frame, text=label, font=("Segoe UI", 11, "bold"), bg="#F0F0F0", width=15, anchor="w").pack(side=tk.LEFT)
            tk.Label(frame, text=value, font=("Segoe UI", 11), bg="#F0F0F0", fg="#0078D4").pack(side=tk.LEFT)

        tk.Label(content, text="", bg="#F0F0F0").pack(pady=10)

        tk.Label(content, text="FAQ", font=("Segoe UI", 14, "bold"), bg="#F0F0F0").pack(anchor="w", pady=(0, 10))

        faqs = [
            "Q: How do I start emotion detection?\nA: Click 'Start Webcam' or 'Open Image' after login.",
            "Q: What emotions can be detected?\nA: Happy, Sad, Angry, Surprised, Fearful, Disgusted, Neutral.",
            "Q: How do I save snapshots?\nA: Press 's' while in webcam mode to save snapshot.jpg.",
        ]

        for faq in faqs:
            tk.Label(content, text=faq, font=("Segoe UI", 10), bg="#F0F0F0", justify=tk.LEFT, wraplength=500).pack(anchor="w", pady=6)

        button_frame = tk.Frame(self, bg="#F0F0F0")
        button_frame.pack(fill=tk.X, padx=20, pady=20)

        ModernButton(button_frame, text="← Back", command=self.on_back).pack(side=tk.LEFT, padx=4)
        ModernButton(button_frame, text="Visit Website", bg="#50B83C", activebackground="#408030", command=self._visit_website).pack(side=tk.LEFT, padx=4)

    def _visit_website(self):
        webbrowser.open(SUPPORT_INFO["website"])


class LoginFrame(tk.Frame):
    def __init__(self, parent, on_login, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.on_login = on_login
        self.config(bg="#F0F0F0")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

        header = tk.Frame(self, bg="#0078D4")
        header.grid(row=0, column=0, columnspan=2, sticky="ew")
        tk.Label(header, text="🎭 Emotion Detector", font=("Segoe UI", 24, "bold"), fg="white", bg="#0078D4").pack(pady=20)

        content = tk.Frame(self, bg="white")
        content.grid(row=1, column=0, columnspan=2, sticky="ew", padx=40, pady=20)
        content.config(highlightbackground="#E1E1E1", highlightthickness=1)

        tk.Label(content, text="Sign In", font=("Segoe UI", 18, "bold"), bg="white", fg="#0078D4").pack(anchor="w", pady=(0, 5))
        tk.Label(content, text="Enter your credentials to continue", font=("Segoe UI", 11), bg="white", fg="#666").pack(anchor="w", pady=(0, 20))

        tk.Label(content, text="Username:", anchor="w", font=("Segoe UI", 10, "bold"), bg="white").pack(fill=tk.X, pady=(0, 4))
        self.username_entry = tk.Entry(content, font=("Segoe UI", 11), relief=tk.FLAT, bd=1, bg="#F8F8F8")
        self.username_entry.pack(fill=tk.X, pady=(0, 12), ipady=8)

        tk.Label(content, text="Password:", anchor="w", font=("Segoe UI", 10, "bold"), bg="white").pack(fill=tk.X, pady=(0, 4))
        self.password_entry = tk.Entry(content, show="•", font=("Segoe UI", 11), relief=tk.FLAT, bd=1, bg="#F8F8F8")
        self.password_entry.pack(fill=tk.X, pady=(0, 12), ipady=8)

        self.message_label = tk.Label(content, text="", fg="#D13438", font=("Segoe UI", 10), bg="white")
        self.message_label.pack(anchor="w", pady=(0, 12))

        ModernButton(content, text="Login", command=self.login).pack(fill=tk.X, pady=8, ipady=10)

        self.username_entry.focus()

    def login(self) -> None:
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            self.message_label.config(text="✗ Enter both username and password.")
            return

        expected = DEFAULT_CREDENTIALS.get(username)
        if expected and expected == password:
            self.message_label.config(text="")
            self.on_login(username)
        else:
            self.message_label.config(text="✗ Invalid username or password.")


class EmotionApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Emotion Detector")
        self.geometry("900x680")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self.quit)
        self.config(bg="#F0F0F0")

        self.detector = None
        self.running = False
        self.cap = None
        self.photo = None
        self.current_user = None

        self.login_frame = LoginFrame(self, on_login=self.on_login)
        self.login_frame.pack(fill=tk.BOTH, expand=True)

        self.main_frame = tk.Frame(self, bg="#F0F0F0")
        self.contact_frame = ContactUsFrame(self, on_back=self.show_main)

    def on_login(self, username: str) -> None:
        self.current_user = username
        self.detector = EmotionDetector()
        self.login_frame.pack_forget()
        self.title(f"Emotion Detector — {username}")
        self.show_main()

    def show_main(self) -> None:
        self.contact_frame.pack_forget()
        self.main_frame.pack_forget()
        self.main_frame = tk.Frame(self, bg="#F0F0F0")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        header = tk.Frame(self.main_frame, bg="#0078D4")
        header.pack(fill=tk.X)
        tk.Label(header, text="🎬 Emotion Recognition Dashboard", font=("Segoe UI", 16, "bold"), fg="white", bg="#0078D4").pack(side=tk.LEFT, padx=12, pady=12)
        tk.Label(header, text=f"👤 {self.current_user}", font=("Segoe UI", 10), fg="white", bg="#0078D4").pack(side=tk.RIGHT, padx=12, pady=12)

        btn_frame = tk.Frame(self.main_frame, bg="white")
        btn_frame.pack(fill=tk.X, padx=12, pady=12)
        btn_frame.config(highlightbackground="#E1E1E1", highlightthickness=1)

        ModernButton(btn_frame, text="📁 Open Image", command=self.open_image).pack(side=tk.LEFT, padx=4, pady=8)
        ModernButton(btn_frame, text="📷 Start Webcam", command=self.start_webcam).pack(side=tk.LEFT, padx=4, pady=8)
        ModernButton(btn_frame, text="⏹️  Stop Webcam", command=self.stop_webcam).pack(side=tk.LEFT, padx=4, pady=8)
        ModernButton(btn_frame, text="❓ Support", bg="#50B83C", activebackground="#408030", command=self.show_contact).pack(side=tk.LEFT, padx=4, pady=8)
        ModernButton(btn_frame, text="🚪 Logout", bg="#E81123", activebackground="#A4373A", command=self.logout).pack(side=tk.RIGHT, padx=4, pady=8)

        self.panel = tk.Label(self.main_frame, bg="black")
        self.panel.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))

    def show_contact(self) -> None:
        self.main_frame.pack_forget()
        self.contact_frame.pack(fill=tk.BOTH, expand=True)

    def logout(self) -> None:
        self.stop_webcam()
        self.main_frame.pack_forget()
        self.current_user = None
        self.title("Emotion Detector")
        self.login_frame.pack(fill=tk.BOTH, expand=True)
        self.login_frame.username_entry.delete(0, tk.END)
        self.login_frame.password_entry.delete(0, tk.END)
        self.login_frame.message_label.config(text="")
        self.login_frame.username_entry.focus()

    def open_image(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")])
        if not path:
            return

        frame = cv2.imread(path)
        if frame is None:
            messagebox.showerror("Open Image", "Could not open the image file.")
            return

        self._show_frame(frame, annotate=True)

    def start_webcam(self) -> None:
        if self.running:
            return
        self.running = True
        thread = threading.Thread(target=self._webcam_loop, daemon=True)
        thread.start()

    def stop_webcam(self) -> None:
        self.running = False
        if self.cap is not None:
            self.cap.release()
            self.cap = None

    def _webcam_loop(self) -> None:
        backend = cv2.CAP_DSHOW if hasattr(cv2, "CAP_DSHOW") else cv2.CAP_ANY
        for index in range(0, 4):
            cap = cv2.VideoCapture(index, backend)
            if cap is not None and cap.isOpened():
                self.cap = cap
                break
            if cap is not None:
                cap.release()

        if self.cap is None or not self.cap.isOpened():
            messagebox.showerror("Camera Error", "Could not open a camera. Check permissions and close other camera apps.")
            self.running = False
            return

        while self.running:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                time.sleep(0.05)
                continue
            self._show_frame(frame, annotate=True)
            time.sleep(0.03)

    def _show_frame(self, frame, annotate: bool = False) -> None:
        if self.detector is None:
            messagebox.showerror("Error", "Please log in first.")
            return

        display = frame
        label_text = None
        if annotate:
            try:
                top = self.detector.top_emotion(frame)
                if top is not None:
                    label_text = f"{top[0]} ({top[1]:.2f})"
            except Exception:
                label_text = None
            display = self._draw_detections(frame)

        rgb_image = cv2.cvtColor(display, cv2.COLOR_BGR2RGB)
        image = Image.fromarray(rgb_image)

        if label_text:
            draw = ImageDraw.Draw(image, 'RGBA')
            draw.rectangle([(0, 0), (260, 26)], fill=(0, 0, 0, 200))
            draw.text((8, 4), label_text, fill=(255, 255, 255), font=None)

        self.photo = ImageTk.PhotoImage(image=image)
        self.panel.config(image=self.photo)

    def _draw_detections(self, frame):
        annotated = frame.copy()
        if self.detector is None:
            return annotated

        try:
            detections = self.detector.detect_emotions(frame)
            for face in detections:
                x, y, w, h = face.get("box", (0, 0, 0, 0))
                emotions = face.get("emotions", {})
                if emotions:
                    top = max(emotions.items(), key=lambda item: item[1])
                    label = f"{top[0]} {top[1]:.2f}"
                else:
                    label = ""

                cv2.rectangle(annotated, (x, y), (x + w, y + h), (0, 255, 0), 2)
                if label:
                    cv2.putText(annotated, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        except Exception:
            pass

        return annotated


def main() -> None:
    app = EmotionApp()
    app.mainloop()


if __name__ == "__main__":
    main()
