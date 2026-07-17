import threading
import time
from pathlib import Path

import cv2
import numpy as np

from utils.emotion_detector import EmotionDetector
from utils.excel_logger import ExcelLogger


class EmotionCamera:
    def __init__(self, excel_path):
        self.excel_path = Path(excel_path)
        self.detector = EmotionDetector(analysis_interval=10, min_face_size=60)
        self.logger = ExcelLogger(self.excel_path)

        self.cap = None
        self.running = False
        self.lock = threading.Lock()
        self.latest_detections = []
        self.last_log_time = 0
        self.log_interval_seconds = 3

    def start(self):
        with self.lock:
            if self.running and self.cap is not None and self.cap.isOpened():
                return True, "Kamera sudah berjalan."

            self.cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            self.cap.set(cv2.CAP_PROP_FPS, 30)

            if not self.cap.isOpened():
                self.running = False
                return False, "Kamera tidak dapat dibuka. Pastikan webcam tidak sedang dipakai aplikasi lain."

            self.running = True
            return True, "Kamera berhasil dijalankan."

    def stop(self):
        with self.lock:
            self.running = False
            if self.cap is not None:
                self.cap.release()
                self.cap = None
            self.latest_detections = []

    def get_latest_detections(self):
        with self.lock:
            return list(self.latest_detections)

    def generate_frames(self):
        while True:
            frame = self._read_frame()
            success, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 82])

            if not success:
                continue

            frame_bytes = buffer.tobytes()
            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n"
            )
            time.sleep(0.03)

    def _read_frame(self):
        with self.lock:
            is_running = self.running
            cap = self.cap

        if not is_running or cap is None or not cap.isOpened():
            return self._placeholder_frame("Klik tombol Mulai Kamera")

        ret, frame = cap.read()
        if not ret or frame is None:
            return self._placeholder_frame("Frame kamera tidak terbaca")

        frame = cv2.flip(frame, 1)
        processed_frame, detections = self.detector.process_frame(frame)

        with self.lock:
            self.latest_detections = detections

        if detections and (time.time() - self.last_log_time >= self.log_interval_seconds):
            self.logger.append_many(detections)
            self.last_log_time = time.time()

        return processed_frame

    def _placeholder_frame(self, text):
        frame = np.zeros((720, 1280, 3), dtype=np.uint8)
        frame[:] = (18, 24, 38)

        cv2.putText(
            frame,
            "AI DETEKSI EMOSI WAJAH",
            (330, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.4,
            (235, 240, 255),
            3,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            text,
            (410, 365),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (170, 180, 200),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            "Flask + OpenCV + DeepFace",
            (445, 425),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (120, 210, 255),
            2,
            cv2.LINE_AA
        )

        return frame
