# =========================================================
# File: services/svm_service.py
# Deskripsi: Layanan/Service khusus untuk memuat model SVM,
#            melakukan validasi data input, membentuk DataFrame,
#            dan melakukan prediksi kecemasan.
# =========================================================

import os
from pathlib import Path
import joblib
import pandas as pd

# Variabel global untuk menyimpan model agar hanya dimuat 1 kali
MODEL_SVM = None

def load_model():
    """
    Memuat model produksi SVM satu kali saat aplikasi berjalan.
    Menggunakan pathlib agar lokasi aman dari current working directory.
    """
    global MODEL_SVM
    if MODEL_SVM is not None:
        return MODEL_SVM
    
    # Path ke file model_svm_gad7_produksi.joblib di folder model/
    base_dir = Path(__file__).resolve().parent.parent
    model_path = base_dir / "model" / "model_svm_gad7_produksi.joblib"
    
    if not model_path.exists():
        raise FileNotFoundError(
            "Model SVM tidak ditemukan. Pastikan file model_svm_gad7_produksi.joblib tersedia pada folder model."
        )
        
    try:
        # Load model pipeline SVM
        MODEL_SVM = joblib.load(model_path)
        print("[INFO] Model SVM produksi berhasil dimuat.")
        return MODEL_SVM
    except Exception as e:
        print(f"[ERROR] Gagal memuat model SVM: {e}")
        raise RuntimeError(f"Gagal memuat model SVM: {e}")


def validasi_data_prediksi(data):
    """
    Memvalidasi data input sebelum dikirim ke model.
    """
    if not data:
        return False, "Data input kosong."
        
    # =====================================================
    # A. VALIDASI 7 PERTANYAAN GAD-7 (Pertanyaan 1-7)
    # =====================================================
    gad_fields = [
        'gad1_gugup', 'gad2_kontrol_khawatir', 'gad3_banyak_khawatir',
        'gad4_sulit_rileks', 'gad5_gelisah', 'gad6_mudah_kesal', 'gad7_takut_buruk'
    ]
    for field in gad_fields:
        val = data.get(field)
        if val is None or str(val).strip() == '':
            return False, "Semua pertanyaan instrumen GAD-7 wajib dijawab."
        try:
            val_int = int(val)
        except (ValueError, TypeError):
            return False, "Jawaban pertanyaan GAD-7 harus berupa angka."
        if val_int not in [0, 1, 2, 3]:
            return False, "Jawaban kuesioner GAD-7 harus bernilai 0, 1, 2, atau 3."

    # Validasi usia jika ada
    usia = data.get('usia')
    if usia is not None and str(usia).strip() != '':
        try:
            usia_int = int(usia)
            if usia_int < 14 or usia_int > 29:
                return False, "Usia harus berada pada rentang penelitian Generasi Z, yaitu 14 sampai 29 tahun."
        except (ValueError, TypeError):
            return False, "Usia harus berupa angka."

    return True, "Validasi sukses."


def bersihkan_kategori(field, nilai):
    """
    Memastikan teks fitur kategorikal yang dikirim ke model sama dengan teks saat training.
    """
    if not nilai:
        return ""
    
    # Hapus spasi luar
    nilai = str(nilai).strip()
        
    return nilai


def bentuk_dataframe_model(data):
    """
    Menyusun pandas DataFrame dengan 7 fitur GAD-7 berurutan sesuai model training.
    """
    # Kolom Fitur SVM (Total 7 fitut GAD-7)
    fitur_berurutan = [
        'gad1_gugup',            # Fitur 1 (GAD-7)
        'gad2_kontrol_khawatir', # Fitur 2 (GAD-7)
        'gad3_banyak_khawatir',  # Fitur 3 (GAD-7)
        'gad4_sulit_rileks',     # Fitur 4 (GAD-7)
        'gad5_gelisah',          # Fitur 5 (GAD-7)
        'gad6_mudah_kesal',      # Fitur 6 (GAD-7)
        'gad7_takut_buruk'       # Fitur 7 (GAD-7)
    ]
    
    row_data = {
        'gad1_gugup': int(data['gad1_gugup']),
        'gad2_kontrol_khawatir': int(data['gad2_kontrol_khawatir']),
        'gad3_banyak_khawatir': int(data['gad3_banyak_khawatir']),
        'gad4_sulit_rileks': int(data['gad4_sulit_rileks']),
        'gad5_gelisah': int(data['gad5_gelisah']),
        'gad6_mudah_kesal': int(data['gad6_mudah_kesal']),
        'gad7_takut_buruk': int(data['gad7_takut_buruk'])
    }
    
    df = pd.DataFrame([row_data], columns=fitur_berurutan)
    return df


def prediksi_kecemasan(data):
    """
    Melakukan klasifikasi tingkat kecemasan menggunakan model SVM.
    """
    model = load_model()
    df = bentuk_dataframe_model(data)
    hasil = model.predict(df)[0]
    return str(hasil)


def hitung_skor_gad7(data):
    """
    Menghitung skor total GAD-7 (rentang 0-21).
    """
    gad_fields = [
        'gad1_gugup', 'gad2_kontrol_khawatir', 'gad3_banyak_khawatir',
        'gad4_sulit_rileks', 'gad5_gelisah', 'gad6_mudah_kesal', 'gad7_takut_buruk'
    ]
    return sum(int(data[field]) for field in gad_fields)


def tentukan_kategori_skor(skor):
    """
    Menentukan kategori kecemasan berdasarkan total skor GAD-7.
    """
    if skor <= 4:
        return 'Minimal'
    elif skor <= 9:
        return 'Ringan'
    elif skor <= 14:
        return 'Sedang'
    else:
        return 'Berat'
