# 🤖 AI Emotion Detection Realtime Using Flask

![Project
Banner](<https://img.shields.io/badge/Project-AI%20Emotion%20Detection-blue>)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Framework](https://img.shields.io/badge/Framework-Flask-green)

## 📌 Deskripsi Proyek

**AI Emotion Detection Realtime** adalah aplikasi berbasis Artificial
Intelligence yang mampu mendeteksi ekspresi wajah secara langsung
melalui kamera webcam. Sistem menggunakan computer vision dan deep
learning untuk mengenali ekspresi wajah pengguna kemudian menampilkan
hasil klasifikasi emosi pada dashboard berbasis website lokal.

Proyek ini dikembangkan sebagai implementasi penerapan **Computer
Vision, Deep Learning, dan Web Application** dalam sistem pengenalan
ekspresi wajah.

---

# 💻 Bahasa Pemrograman yang Digunakan

---

  Bahasa                              Penggunaan

---

  Python                              Bahasa utama untuk pengembangan
                                      aplikasi AI, backend, pengolahan
                                      kamera, dan analisis emosi

  HTML                                Membuat struktur halaman website
                                      dashboard

  CSS                                 Mengatur tampilan antarmuka
                                      aplikasi

JavaScript                          Mengatur interaksi pengguna pada
                                      halaman web
-------------------------------------------------

---

# 🛠 Framework, Library, API, dan Teknologi

## Framework

### Flask

Digunakan sebagai framework backend untuk: - Menjalankan server lokal. -
Membuat routing halaman website. - Menyediakan API komunikasi antara
frontend dan backend.

## Library

---

  Library                             Fungsi

---

  OpenCV                              Mengakses kamera, mendeteksi wajah,
                                      dan melakukan pemrosesan citra

  DeepFace                            Model AI untuk analisis ekspresi
                                      wajah

  TensorFlow                          Backend deep learning yang
                                      digunakan oleh model AI

  OpenPyXL                            Membaca dan menulis data log ke
                                      file Excel

  NumPy                               Mendukung operasi data numerik

Pathlib                             Pengelolaan direktori dan file
------------------------------------------------------------------

## Teknologi Pendukung

- Webcam / Kamera Laptop
- Haar Cascade Face Detection
- Deep Learning Emotion Recognition
- Excel Logging System

---

# 🚀 Fungsi dan Fitur Proyek

## 1. Realtime Face Detection

Sistem dapat: - Mengakses kamera secara langsung. - Mendeteksi satu atau
beberapa wajah dalam satu frame. - Memberikan bounding box pada wajah.

## 2. Emotion Recognition

Sistem melakukan klasifikasi ekspresi menjadi:

- 😊 Senang (Happy)
- 😢 Sedih (Sad)
- 😡 Marah (Angry)
- 😨 Takut (Fear)
- 😲 Terkejut (Surprise)
- 😐 Netral (Neutral)

## 3. Dashboard Website Lokal

Fitur dashboard:

- Tampilan kamera realtime.
- Informasi emosi yang terdeteksi.
- Status kamera.
- Riwayat hasil deteksi.

## 4. Penyimpanan Data Otomatis

Hasil deteksi dapat: - Dicatat otomatis. - Disimpan dalam format
Excel. - Diunduh melalui website.

## 5. API Endpoint

Endpoint utama:

  Endpoint            Fungsi

---

  `/`                 Menampilkan dashboard
  `/video_feed`       Streaming kamera
  `/start_camera`     Menyalakan kamera
  `/stop_camera`      Menghentikan kamera
  `/logs`             Mengambil data hasil deteksi
  `/download_excel`   Mengunduh laporan Excel

---

# ⭐ Kelebihan Proyek

✅ Menggunakan AI Deep Learning untuk pengenalan ekspresi wajah.

✅ Dapat melakukan deteksi secara realtime menggunakan webcam.

✅ Mendukung pendeteksian beberapa wajah sekaligus.

✅ Memiliki dashboard berbasis web sehingga mudah digunakan.

✅ Data hasil analisis dapat disimpan untuk kebutuhan evaluasi.

✅ Struktur program modular sehingga mudah dikembangkan.

---

# ⚠️ Kekurangan Proyek (Bug / Warning)

## 1. Akurasi Bergantung Kondisi Kamera

Hasil deteksi dapat menurun apabila: - Pencahayaan kurang. - Wajah
tertutup masker atau objek lain. - Sudut wajah terlalu miring.

## 2. Penggunaan Resource Tinggi

Model DeepFace membutuhkan: - RAM cukup besar. - Prosesor yang
memadai. - Waktu proses analisis lebih lama pada perangkat rendah.

## 3. Belum Memiliki Database User

Sistem hanya melakukan deteksi emosi tanpa menyimpan: - Identitas
pengguna. - Profil pengguna. - Riwayat berdasarkan akun.

---

# 📊 Dataset

## Dataset yang Digunakan

Project ini menggunakan model pretrained dari **DeepFace** yang telah
dilatih menggunakan berbagai dataset ekspresi wajah publik.

Link Dataset Referensi:

- FER2013 Datasethttps://www.kaggle.com/datasets/msambare/fer2013
- DeepFace Framework
  https://github.com/serengil/deepface

---

# 📖 Penjelasan Dataset

Dataset FER2013 merupakan dataset pengenalan ekspresi wajah yang banyak
digunakan dalam penelitian bidang computer vision.

Dataset terdiri dari:

  Komponen          Penjelasan

---

  Jenis Data        Citra wajah manusia
  Format            Gambar grayscale
  Ukuran Gambar     48 x 48 pixel
  Jumlah Kategori   7 kelas emosi
  Label             Angry, Disgust, Fear, Happy, Sad, Surprise, Neutral

Pada proyek ini kategori emosi yang digunakan disesuaikan menjadi:

- Happy
- Sad
- Angry
- Fear
- Surprise
- Neutral

---

# 📂 Struktur Folder

```text
Emosi/
│
├── app.py
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   └── js/
│
├── utils/
│   ├── camera.py
│   ├── emotion_detector.py
│   └── excel_logger.py
│
└── data/
    └── emotion_log.xlsx
```

---

# ▶️ Cara Menjalankan

Install library:

```bash
pip install flask opencv-python deepface tensorflow openpyxl
```

Jalankan aplikasi:

```bash
python app.py
```

Buka browser:

    http://127.0.0.1:5000
