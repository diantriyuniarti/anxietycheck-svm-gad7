# AnxietyCheck: Sistem Klasifikasi Tingkat Kecemasan Generasi Z Berbasis SVM dan GAD-7

Tugas Akhir / Skripsi Program Studi S1 Teknik Informatika  
Fakultas Ilmu Komputer, Universitas Pamulang  
Penulis: Dian Tri Yuniarti (NIM: 221011401074)

---

## Deskripsi Sistem

AnxietyCheck adalah aplikasi web skrining awal tingkat kecemasan yang memanfaatkan instrumen baku Generalized Anxiety Disorder-7 (GAD-7) dan algoritma Machine Learning Support Vector Machine (SVM). Sistem ini dirancang untuk membantu proses evaluasi awal kondisi kecemasan secara mandiri dan terstruktur.

Model klasifikasi dilatih menggunakan algoritma SVM dengan pendekatan One-vs-One (OvO) untuk membedakan empat kategori kecemasan: Minimal, Ringan, Sedang, dan Berat.

---

## Ringkasan Metodologi dan Data

* Jumlah Data: 554 responden (populasi Generasi Z)
* Pembagian Data: 443 data latih (80%) dan 111 data uji (20%) secara stratified sampling
* Skalasi Fitur: StandardScaler (Z-score normalization)
* Optimasi Parameter: Grid Search dengan 5-Fold Stratified Cross-Validation
* Parameter Terbaik: Kernel Linear, parameter penalti C = 10
* Metrik Cross-Validation: F1-score Macro 0.9918 (99.19%)

---

## Hasil Pengujian pada Data Uji

Evaluasi pada 111 data uji independen menghasilkan metrik performa sebagai berikut:

| Kategori Kecemasan | Rentang Skor GAD-7 | Precision | Recall | F1-Score | Jumlah Data Uji |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Minimal | 0 - 4 | 1.00 | 1.00 | 1.00 | 38 |
| Ringan | 5 - 9 | 1.00 | 1.00 | 1.00 | 42 |
| Sedang | 10 - 14 | 1.00 | 1.00 | 1.00 | 18 |
| Berat | 15 - 21 | 1.00 | 1.00 | 1.00 | 13 |
| **Rata-rata (Macro)** | - | **1.00** | **1.00** | **1.00** | **111** |

Hasil akurasi pengujian mencapai 100% pada data uji, selaras dengan batasan cut-off deterministik instrumen klinis GAD-7. Pembuktian matematis antara optimasi fungsi primal dan dual menghasilkan nilai fungsi objektif yang identik dengan implementasi Scikit-Learn.

---

## Fitur Aplikasi

1. Modul Pengguna
   * Pengisian 7 butir kuesioner GAD-7
   * Hasil kalkulasi skor dan klasifikasi tingkat kecemasan
   * Rekomendasi mandiri dan catatan edukasi kesehatan mental
   * Riwayat pencatatan hasil tes berkala

2. Modul Administrator
   * Dashboard rekapitulasi data pengujian
   * Manajemen master data butir pertanyaan dan bobot gejala
   * Monitoring metrik performa model SVM dan parameter pembobotan

---

## Arsitektur Teknologi

* Bahasa: Python 3.10+
* Machine Learning: Scikit-Learn, NumPy, Pandas, Joblib
* Web Framework: Flask, Jinja2
* Basis Data: MySQL (produksi) / SQLite (pengembangan lokal)
* Frontend: HTML5, CSS3, Bootstrap, JavaScript

---

## Struktur Direktori

```text
anxietycheck-svm-gad7/
├── database/                   # Skema dan script migrasi database
├── docs/
│   ├── evaluation/             # CSV metrik evaluasi, hasil grid search, dan grafik
│   └── screenshots/            # Tangkapan layar antarmuka aplikasi
├── model/
│   ├── model_svm_gad7_produksi.joblib # File binary model serialisasi
│   └── metadata_model_svm.json        # Parameter konfigurasi scaler dan model
├── static/                     # Aset CSS, JS, dan gambar
├── templates/                  # Template HTML Flask
├── app.py                      # File utama aplikasi web Flask
├── prediksi_svm.py             # Modul inferensi prediksi model
├── latih_model.py              # Script pelatihan dan validasi model
├── requirements.txt            # Daftar dependensi Python
└── README.md
```

---

## Panduan Menjalankan Sistem

1. Clone repositori:
   ```bash
   git clone git@github.com:diantriyuniarti/anxietycheck-svm-gad7.git
   cd anxietycheck-svm-gad7
   ```

2. Buat dan aktifkan virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. Pasang dependensi:
   ```bash
   pip install -r requirements.txt
   ```

4. Jalankan aplikasi:
   ```bash
   python app.py
   ```
   Aplikasi dapat diakses melalui browser di alamat `http://127.0.0.1:5000`.

---

## Publikasi Terkait

* Naskah artikel ilmiah: *Web-Based Early Anxiety Disorder Screening for Generation Z Using Support Vector Machine and GAD-7*, Dian Tri Yuniarti, Sofa Sofiana (Universitas Pamulang).
