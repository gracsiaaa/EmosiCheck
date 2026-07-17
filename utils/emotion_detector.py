import cv2
from deepface import DeepFace


class EmotionDetector:
    """
    Detektor ekspresi wajah berbasis OpenCV + DeepFace.

    Catatan akademik:
    Sistem ini mendeteksi ekspresi wajah visual, bukan memastikan keadaan emosi internal seseorang.
    Label yang digunakan dibatasi sesuai kebutuhan project: senang, sedih, marah, takut, dan terkejut.
    """

    EMOTION_LABELS = {
        "neutral": "Netral",
        "happy": "Senang",
        "sad": "Sedih",
        "angry": "Marah",
        "fear": "Takut",
        "surprise": "Terkejut",
    }

    BOX_COLORS = {
        "happy": (80, 220, 120),
        "sad": (255, 180, 80),
        "angry": (80, 80, 255),
        "fear": (200, 120, 255),
        "surprise": (90, 220, 255),
        "unknown": (180, 180, 180),
        "neutral": (210, 210, 210)
    }

    def __init__(self, analysis_interval=10, min_face_size=60):
        self.analysis_interval = analysis_interval
        self.min_face_size = min_face_size
        self.frame_index = 0
        self.last_results = []

        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.face_cascade = cv2.CascadeClassifier(cascade_path)

    def detect_faces(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.15,
            minNeighbors=5,
            minSize=(self.min_face_size, self.min_face_size)
        )
        return faces

    def analyze_face(self, face_roi):
        if face_roi is None or face_roi.size == 0:
            return self._unknown_result()

        try:
            rgb_face = cv2.cvtColor(face_roi, cv2.COLOR_BGR2RGB)
            result = DeepFace.analyze(
                img_path=rgb_face,
                actions=["emotion"],
                enforce_detection=False,
                detector_backend="skip",
                silent=True
            )

            if isinstance(result, list):
                result = result[0]

            emotions = result.get("emotion", {}) or {}

            # Ambil skor tertinggi hanya dari 5 kategori yang diminta pengguna.
            allowed_scores = {
                key: float(emotions.get(key, 0.0))
                for key in self.EMOTION_LABELS.keys()
            }

            best_emotion = max(allowed_scores, key=allowed_scores.get)
            confidence = round(allowed_scores[best_emotion], 2)

            return {
                "emotion_en": best_emotion,
                "emotion_id": self.EMOTION_LABELS[best_emotion],
                "confidence": confidence,
                "status": "detected"
            }

        except Exception as error:
            return {
                "emotion_en": "unknown",
                "emotion_id": "Menganalisis",
                "confidence": 0.0,
                "status": "error",
                "error": str(error)
            }

    def process_frame(self, frame):
        faces = self.detect_faces(frame)
        annotated_frame = frame.copy()

        should_analyze = (
            self.frame_index % self.analysis_interval == 0
            or len(faces) != len(self.last_results)
        )

        detections = []

        for index, (x, y, w, h) in enumerate(faces):
            x, y, w, h = int(x), int(y), int(w), int(h)
            face_roi = frame[y:y + h, x:x + w]

            if should_analyze or index >= len(self.last_results):
                emotion_result = self.analyze_face(face_roi)
            else:
                emotion_result = self.last_results[index].copy()

            detection = {
                "face_id": index + 1,
                "x": x,
                "y": y,
                "width": w,
                "height": h,
                "emotion_en": emotion_result.get("emotion_en", "unknown"),
                "emotion_id": emotion_result.get("emotion_id", "Menganalisis"),
                "confidence": float(emotion_result.get("confidence", 0.0)),
                "status": emotion_result.get("status", "detected")
            }

            detections.append(detection)
            self._draw_detection(annotated_frame, detection)

        self.last_results = detections
        self.frame_index += 1
        return annotated_frame, detections

    def _draw_detection(self, frame, detection):
        x = detection["x"]
        y = detection["y"]
        w = detection["width"]
        h = detection["height"]
        emotion_en = detection.get("emotion_en", "unknown")
        emotion_id = detection.get("emotion_id", "Menganalisis")
        confidence = detection.get("confidence", 0.0)

        color = self.BOX_COLORS.get(emotion_en, self.BOX_COLORS["unknown"])
        label = f"{emotion_id} {confidence:.1f}%" if confidence > 0 else emotion_id

        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

        label_y = max(y - 10, 25)
        (text_width, text_height), baseline = cv2.getTextSize(
            label,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            2
        )

        cv2.rectangle(
            frame,
            (x, label_y - text_height - 10),
            (x + text_width + 12, label_y + baseline),
            color,
            -1
        )

        cv2.putText(
            frame,
            label,
            (x + 6, label_y - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (20, 20, 20),
            2,
            cv2.LINE_AA
        )

    def _unknown_result(self):
        return {
            "emotion_en": "unknown",
            "emotion_id": "Menganalisis",
            "confidence": 0.0,
            "status": "unknown"
        }
