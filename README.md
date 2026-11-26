# 🧠 AnxietyCheck — Sistem Pakar Deteksi Tingkat Kecemasan Generasi Z Berbasis SVM & GAD-7

[![Undergraduate Thesis](https://img.shields.io/badge/Thesis-Universitas%20Pamulang-8A2BE2.svg)](#)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3%2B-orange.svg?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-black.svg?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Accuracy](https://img.shields.io/badge/Test%20Accuracy-100%25-brightgreen.svg)](#)
[![F1-Score](https://img.shields.io/badge/F1--Score-99.19%25-success.svg)](#)

> **Tugas Akhir / Skripsi S1 Teknik Informatika — Universitas Pamulang**  
> **Judul**: *Klasifikasi Tingkat Kecemasan Generasi Z Menggunakan Algoritma Support Vector Machine (SVM) Berdasarkan Generalized Anxiety Disorder-7 (GAD-7)*  
> **Oleh**: **Dian Tri Yuniarti** (NIM: 221011401074) | IPK: 3.65  
> **Dosen Pembimbing**: Program Studi Teknik Informatika, Universitas Pamulang.

---

## 📌 Ringkasan Eksekutif

Kesehatan mental pada Generasi Z menjadi isu krusial di era digital. Banyak individu ragu atau terlambat mencari bantuan klinis karena stigma sosial dan keterbatasan akses profesional. 

Proyek **AnxietyCheck** hadir sebagai platform web cerdas berbasis Machine Learning untuk melakukan *early screening* (skrining dini) tingkat kecemasan secara mandiri, objektif, dan konfidensial berdasarkan instrumen medis tervalidasi internasional: **Generalized Anxiety Disorder 7-item (GAD-7)**.

Model kecerdasan buatan dilatih menggunakan algoritma **Support Vector Machine (SVM)** dengan skema *One-vs-One (OvO)* multi-class classification, mencapai:
* **F1-Macro Cross-Validation**: **99.19%**
* **Testing Accuracy**: **100%** (111 data uji independen)
* **Hyperparameter Optimal**: Linear Kernel ($C = 10$)

---

## 📊 Metrik Evaluasi & Pembuktian Matematis

### 1. Performa Model pada Data Uji (111 Sampel Independen)
| Kelas Kecemasan (GAD-7) | Rentang Skor | Precision | Recall | F1-Score | Support |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Minimal (None-Minimal)** | 0 – 4 | 1.00 (100%) | 1.00 (100%) | 1.00 (100%) | 38 |
| **Ringan (Mild)** | 5 – 9 | 1.00 (100%) | 1.00 (100%) | 1.00 (100%) | 42 |
| **Sedang (Moderate)** | 10 – 14 | 1.00 (100%) | 1.00 (100%) | 1.00 (100%) | 18 |
| **Berat (Severe)** | 15 – 21 | 1.00 (100%) | 1.00 (100%) | 1.00 (100%) | 13 |
| **Rata-rata (Macro Avg)** | — | **1.00** | **1.00** | **1.00** | **111** |

### 2. Validasi Perhitungan Matematis (Manual vs Scikit-Learn)
Skripsi ini membuktikan keselarasan antara perhitungan aljabar linier manual (fungsi primal & dual) dengan pustaka komputasi Scikit-Learn:
- **Norma Bobot ($||w||$)**: $1.5889417685$
- **Lebar Margin**: $1.2586993681$
- **Fungsi Primal**: $20.2630048139$
- **Fungsi Dual**: $20.2623571507$ (Konvergen / Strong Duality)
- **Fungsi Keputusan Manual**: $-1.0001737809$
- **Fungsi Keputusan Sklearn**: $-1.0001737809$ (Identik presisi tinggi)

---

## 🖼️ Visualisasi Model & Confusion Matrix

| Confusion Matrix | Hyperplane & Margin Biner |
| :---: | :---: |
| ![Confusion Matrix](docs/evaluation/confusion_matrix_svm.png) | ![Hyperplane](docs/evaluation/hyperplane_svm_biner.png) |

---

## 🌟 Fitur Sistem AnxietyCheck

1. **👥 Portal Pengguna (Generasi Z)**:
   - Pengisian kuesioner GAD-7 interaktif (7 butir gejala tervalidasi klinis).
   - Skrining instan: hasil deteksi langsung muncul beserta rekomendasi tindakan psikologis & self-care.
   - Riwayat tes berkala untuk memantau fluktuasi kecemasan harian/mingguan.
2. **🛡️ Portal Administrator & Praktisi**:
   - Dashboard analitik populasi kecemasan Gen Z.
   - Manajemen master data gejala & bobot skor GAD-7.
   - Manajemen model Machine Learning: inspeksi metrik, support vector, dan retraining model langsung via antarmuka web.
3. **🔒 Keamanan & Kerahasiaan Data**:
   - Enkripsi password (`werkzeug.security` / Bcrypt).
   - Kebijakan privasi ketat untuk menjaga kerahasiaan respon kesehatan mental pengguna.

---

## 💻 Tech Stack & Arsitektur

- **Bahasa Pemrograman**: Python 3.10+
- **Machine Learning Core**: Scikit-Learn, NumPy, Pandas, Joblib
- **Web Backend**: Flask, Flask-Login, Flask-SQLAlchemy / PyMySQL
- **Frontend**: HTML5, Tailwind CSS, Jinja2 Templates, Lucide Icons, Chart.js
- **Database**: MySQL / MariaDB (Produksi) & SQLite (Pengujian Lokal)
- **Deployment**: WSGI, Gunicorn, Railway / Render

---

## 📂 Struktur Direktori

```text
anxietycheck-svm-gad7/
├── database/                   # Skema dan migrasi basis data
├── docs/
│   ├── evaluation/             # Laporan metrik, CSV optimasi, dan plot grafik SVM
│   └── screenshots/            # Tangkapan layar antarmuka pengguna & admin
├── model/
│   ├── model_svm_gad7_produksi.joblib # Model serialisasi siap pakai
│   └── metadata_model_svm.json        # Konfigurasi parameter & scaler
├── static/                     # CSS kustom, JavaScript interaktif, dan gambar
├── templates/                  # Template HTML Jinja2 (Dashboard, Tes GAD-7, Riwayat)
├── app.py                      # Aplikasi Flask utama & routing
├── prediksi_svm.py             # Engine inferensi prediksi SVM real-time
├── latih_model.py              # Script pipeline pelatihan & cross-validation
├── uji_integrasi_svm.py        # Pengujian integrasi fungsional
├── requirements.txt            # Dependensi Python
├── Procfile                    # Konfigurasi deployment server
└── README.md
```

---

## 🚀 Panduan Menjalankan Aplikasi

### 1. Prasyarat:
- Python 3.10 atau versi di atasnya
- Git

### 2. Langkah Instalasi:

```bash
# Clone repository
git clone git@github.com:diantriyuniarti/anxietycheck-svm-gad7.git
cd anxietycheck-svm-gad7

# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependensi
pip install -r requirements.txt

# Jalankan server aplikasi
python app.py
```
Aplikasi akan aktif dan dapat diakses melalui browser di `http://127.0.0.1:5000`.

---

## 👩‍💻 Pengembang

**Dian Tri Yuniarti**  
- Lulusan S1 Teknik Informatika — Universitas Pamulang (IPK: 3.65)  
- Portofolio Resmi: [diantriyuniarti.github.io](https://diantriyuniarti.github.io)  
- LinkedIn: [Dian Tri Yuniarti](https://linkedin.com/in/diantriyuniarti)  
- Email: `diantriyuniarti025@gmail.com`

---

## 📄 Lisensi
Hak Cipta © 2026 Dian Tri Yuniarti. Dirilis di bawah lisensi MIT untuk tujuan riset akademis dan edukasi.
