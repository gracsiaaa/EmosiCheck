from flask import Flask, Response, jsonify, render_template, send_file
from pathlib import Path
from utils.camera import EmotionCamera

BASE_DIR = Path(__file__).resolve().parent
EXCEL_PATH = BASE_DIR / "data" / "emotion_log.xlsx"

app = Flask(__name__)
camera = EmotionCamera(excel_path=EXCEL_PATH)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        camera.generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/start_camera", methods=["POST"])
def start_camera():
    success, message = camera.start()
    return jsonify({"success": success, "message": message})


@app.route("/stop_camera", methods=["POST"])
def stop_camera():
    camera.stop()
    return jsonify({"success": True, "message": "Kamera dihentikan."})


@app.route("/logs")
def logs():
    return jsonify({
        "camera_running": camera.running,
        "latest_detections": camera.get_latest_detections(),
        "recent_logs": camera.logger.get_recent_logs(limit=20),
        "summary": camera.logger.get_summary()
    })


@app.route("/clear_logs", methods=["POST"])
def clear_logs():
    camera.logger.clear()
    return jsonify({"success": True, "message": "Log Excel berhasil dibersihkan."})


@app.route("/download_excel")
def download_excel():
    camera.logger.ensure_workbook()
    return send_file(
        EXCEL_PATH,
        as_attachment=True,
        download_name="emotion_log.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


@app.teardown_appcontext
def cleanup(exception=None):
    # Tidak memaksa stop di setiap request. Kamera akan dilepas saat proses Flask berhenti.
    pass


if __name__ == "__main__":
    try:
        app.run(host="127.0.0.1", port=5000, debug=True, threaded=True)
    finally:
        camera.stop()
