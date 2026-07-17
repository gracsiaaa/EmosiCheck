from pathlib import Path
from datetime import datetime
from collections import Counter
from openpyxl import Workbook, load_workbook


class ExcelLogger:
    HEADERS = [
        "No",
        "Waktu",
        "Face ID",
        "Emosi",
        "Confidence (%)",
        "X",
        "Y",
        "Width",
        "Height"
    ]

    def __init__(self, excel_path):
        self.excel_path = Path(excel_path)
        self.excel_path.parent.mkdir(parents=True, exist_ok=True)
        self.ensure_workbook()

    def ensure_workbook(self):
        if self.excel_path.exists():
            return

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Emotion Log"
        sheet.append(self.HEADERS)

        for column in range(1, len(self.HEADERS) + 1):
            sheet.cell(row=1, column=column).style = "Accent1"

        workbook.save(self.excel_path)

    def append_many(self, detections):
        self.ensure_workbook()
        workbook = load_workbook(self.excel_path)
        sheet = workbook.active

        current_row = sheet.max_row
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for detection in detections:
            current_row += 1
            sheet.append([
                current_row - 1,
                timestamp,
                detection.get("face_id"),
                detection.get("emotion_id"),
                detection.get("confidence"),
                detection.get("x"),
                detection.get("y"),
                detection.get("width"),
                detection.get("height"),
            ])

        self._autosize_columns(sheet)
        workbook.save(self.excel_path)

    def get_recent_logs(self, limit=20):
        self.ensure_workbook()
        workbook = load_workbook(self.excel_path, read_only=True)
        sheet = workbook.active

        rows = list(sheet.iter_rows(min_row=2, values_only=True))
        rows = rows[-limit:]
        rows.reverse()

        logs = []
        for row in rows:
            logs.append({
                "no": row[0],
                "waktu": row[1],
                "face_id": row[2],
                "emosi": row[3],
                "confidence": row[4],
                "x": row[5],
                "y": row[6],
                "width": row[7],
                "height": row[8],
            })

        workbook.close()
        return logs

    def get_summary(self):
        self.ensure_workbook()
        workbook = load_workbook(self.excel_path, read_only=True)
        sheet = workbook.active
        rows = list(sheet.iter_rows(min_row=2, values_only=True))
        workbook.close()

        total_records = len(rows)
        emotion_counter = Counter(row[3] for row in rows if row[3])
        dominant_emotion = "-"

        if emotion_counter:
            dominant_emotion = emotion_counter.most_common(1)[0][0]

        return {
            "total_records": total_records,
            "dominant_emotion": dominant_emotion,
            "emotion_counts": dict(emotion_counter)
        }

    def clear(self):
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Emotion Log"
        sheet.append(self.HEADERS)
        self._autosize_columns(sheet)
        workbook.save(self.excel_path)

    def _autosize_columns(self, sheet):
        for column_cells in sheet.columns:
            max_length = 0
            column_letter = column_cells[0].column_letter
            for cell in column_cells:
                if cell.value is not None:
                    max_length = max(max_length, len(str(cell.value)))
            sheet.column_dimensions[column_letter].width = max_length + 3
