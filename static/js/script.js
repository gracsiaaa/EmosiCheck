const startCameraBtn = document.getElementById("startCameraBtn");
const stopCameraBtn = document.getElementById("stopCameraBtn");
const clearLogBtn = document.getElementById("clearLogBtn");
const cameraStatus = document.getElementById("cameraStatus");
const liveDot = document.getElementById("liveDot");
const totalRecords = document.getElementById("totalRecords");
const faceCount = document.getElementById("faceCount");
const dominantEmotion = document.getElementById("dominantEmotion");
const latestDetections = document.getElementById("latestDetections");
const logTableBody = document.getElementById("logTableBody");

async function postAction(url) {
    const response = await fetch(url, { method: "POST" });
    return await response.json();
}

function setCameraStatus(isRunning) {
    if (isRunning) {
        cameraStatus.textContent = "Kamera aktif";
        cameraStatus.classList.add("active");
        liveDot.classList.add("active");
    } else {
        cameraStatus.textContent = "Kamera belum aktif";
        cameraStatus.classList.remove("active");
        liveDot.classList.remove("active");
    }
}

startCameraBtn.addEventListener("click", async () => {
    const result = await postAction("/start_camera");
    alert(result.message);
    await refreshLogs();
});

stopCameraBtn.addEventListener("click", async () => {
    const result = await postAction("/stop_camera");
    alert(result.message);
    await refreshLogs();
});

clearLogBtn.addEventListener("click", async () => {
    const confirmed = confirm("Bersihkan semua data log Excel?");
    if (!confirmed) return;

    const result = await postAction("/clear_logs");
    alert(result.message);
    await refreshLogs();
});

async function refreshLogs() {
    try {
        const response = await fetch("/logs");
        const data = await response.json();

        setCameraStatus(data.camera_running);
        renderSummary(data.summary, data.latest_detections);
        renderLatestDetections(data.latest_detections);
        renderLogTable(data.recent_logs);
    } catch (error) {
        console.error("Gagal mengambil log:", error);
    }
}

function renderSummary(summary, detections) {
    totalRecords.textContent = summary.total_records ?? 0;
    faceCount.textContent = detections.length ?? 0;
    dominantEmotion.textContent = summary.dominant_emotion || "-";
}

function renderLatestDetections(detections) {
    if (!detections || detections.length === 0) {
        latestDetections.classList.add("empty-state");
        latestDetections.textContent = "Belum ada wajah terdeteksi.";
        return;
    }

    latestDetections.classList.remove("empty-state");
    latestDetections.innerHTML = detections.map((item) => `
        <div class="detection-item">
            <strong>Wajah ${item.face_id}: ${item.emotion_id}</strong>
            <span>Confidence ${Number(item.confidence).toFixed(1)}% • Posisi ${item.x}, ${item.y}</span>
        </div>
    `).join("");
}

function renderLogTable(logs) {
    if (!logs || logs.length === 0) {
        logTableBody.innerHTML = `
            <tr>
                <td colspan="6" class="empty-table">Belum ada data log.</td>
            </tr>
        `;
        return;
    }

    logTableBody.innerHTML = logs.map((log) => `
        <tr>
            <td>${log.no}</td>
            <td>${log.waktu}</td>
            <td>${log.face_id}</td>
            <td>${log.emosi}</td>
            <td>${Number(log.confidence).toFixed(1)}%</td>
            <td>x:${log.x}, y:${log.y}, w:${log.width}, h:${log.height}</td>
        </tr>
    `).join("");
}

refreshLogs();
setInterval(refreshLogs, 1500);
