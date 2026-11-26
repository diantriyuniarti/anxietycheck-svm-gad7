# =========================================================
# File: prediksi_svm.py
# Deskripsi: Fungsi pembungkus (wrapper) untuk memuat model SVM
#            dan memprediksi tingkat kecemasan.
#            Mendelegasikan panggilan ke services/svm_service.py.
# =========================================================

import os
from pathlib import Path
from services import svm_service

def muat_model(path_model=None):
    """Memuat model SVM dari file .joblib menggunakan service."""
    try:
        return svm_service.load_model()
    except Exception as e:
        print(f"[ERROR] Gagal memuat model: {e}")
        return None

def tentukan_kategori(skor):
    """Menentukan kategori kecemasan berdasarkan skor GAD-7."""
    return svm_service.tentukan_kategori_skor(skor)

def tentukan_rekomendasi(kategori):
    """
    Mengembalikan rekomendasi berdasarkan kategori kecemasan yang telah divalidasi
    oleh Validator Instrumen dan Rekomendasi: Syafira Putri Ekayani, M.Psi., Psikolog.
    """
    rekomendasi = {
        'Minimal': 'Pertahankan kebiasaan yang mendukung kesehatan mental, seperti tidur cukup, aktivitas fisik teratur, pengaturan waktu, dan dukungan sosial. Pantau perubahan keluhan dan lakukan pemeriksaan profesional apabila keluhan meningkat atau mengganggu aktivitas.',
        'Ringan': 'Lakukan pengelolaan stres melalui relaksasi, tidur yang cukup, aktivitas fisik, pengurangan pemicu stres, serta berbicara dengan orang yang dipercaya. Pertimbangkan berkonsultasi dengan tenaga kesehatan apabila keluhan menetap, memburuk, atau mengganggu kegiatan sehari-hari. Apabila keluhan berlangsung selama beberapa minggu, semakin berat, atau mulai mengganggu aktivitas sehari-hari, disarankan untuk berkonsultasi dengan psikolog, dokter, atau psikiater untuk memperoleh penilaian lebih lanjut.',
        'Sedang': 'Kelola stres dengan teknik relaksasi, tidur cukup, olahraga teratur, dan berbicara dengan orang terpercaya atau profesional. Disarankan melakukan konsultasi dengan psikolog klinis, dokter, atau psikiater agar memperoleh evaluasi professional dan penanganan yang sesuai.',
        'Berat': 'Disarankan segera mencari penilaian dari tenaga kesehatan profesional, seperti psikiater, psikolog klinis, atau dokter. Apabila merasa tidak aman, mengalami krisis, atau muncul pikiran untuk menyakiti diri, segera hubungi layanan darurat atau fasilitas kesehatan terdekat dan jangan menghadapi kondisi tersebut sendirian.'
    }
    return rekomendasi.get(kategori, 'Tidak ada rekomendasi.')

def prediksi(jawaban_list):
    """
    Memprediksi tingkat kecemasan dari jawaban pengguna.
    
    Parameter:
        jawaban_list: list berisi 7 nilai jawaban (0-3)
    
    Return:
        dict berisi skor, hasil_svm, kategori, dan rekomendasi
    """
    if len(jawaban_list) == 7:
        data_dict = {
            'gad1_gugup': jawaban_list[0],
            'gad2_kontrol_khawatir': jawaban_list[1],
            'gad3_banyak_khawatir': jawaban_list[2],
            'gad4_sulit_rileks': jawaban_list[3],
            'gad5_gelisah': jawaban_list[4],
            'gad6_mudah_kesal': jawaban_list[5],
            'gad7_takut_buruk': jawaban_list[6]
        }
        hasil_svm = svm_service.prediksi_kecemasan(data_dict)
    else:
        skor_gad7 = sum(jawaban_list)
        hasil_svm = tentukan_kategori(skor_gad7)

    skor_gad7 = sum(jawaban_list)
    kategori = tentukan_kategori(skor_gad7)
    rekomendasi = tentukan_rekomendasi(hasil_svm)
    
    return {
        'skor_gad7': skor_gad7,
        'hasil_svm': hasil_svm,
        'kategori_kecemasan': kategori,
        'rekomendasi': rekomendasi
    }
