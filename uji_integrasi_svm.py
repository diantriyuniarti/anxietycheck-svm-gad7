# =========================================================
# File: uji_integrasi_svm.py
# Deskripsi: Script unit test untuk menguji integrasi model SVM.
#            Menguji pemuatan model, validasi batas input,
#            koneksi database, dan kesamaan hasil dengan Colab.
# =========================================================

import os
import unittest
import pandas as pd
from pathlib import Path
from services import svm_service
import koneksi

class TestSVMIntegration(unittest.TestCase):
    
    def setUp(self):
        # Pastikan model berhasil dimuat
        try:
            self.model = svm_service.load_model()
        except Exception as e:
            self.fail(f"Gagal memuat model: {e}")
            
    def test_model_loaded(self):
        # 1. Model berhasil dimuat
        self.assertIsNotNone(self.model, "Model tidak boleh None")
        
    def test_model_features(self):
        # 2. Model menerima 7 fitur GAD-7
        data_valid = {
            "gad1_gugup": 2,
            "gad2_kontrol_khawatir": 2,
            "gad3_banyak_khawatir": 3,
            "gad4_sulit_rileks": 2,
            "gad5_gelisah": 1,
            "gad6_mudah_kesal": 2,
            "gad7_takut_buruk": 1
        }
        df = svm_service.bentuk_dataframe_model(data_valid)
        self.assertEqual(len(df.columns), 7, "DataFrame model harus memiliki 7 kolom")
        
        # Jalankan prediksi, tidak boleh melempar error
        try:
            hasil = svm_service.prediksi_kecemasan(data_valid)
            self.assertIn(hasil, ["Minimal", "Ringan", "Sedang", "Berat"])
        except Exception as e:
            self.fail(f"Prediksi gagal untuk data valid: {e}")
            
    def test_validation_rules(self):
        # 3. Nilai GAD-7 0–3 diterima
        data_valid = {
            "gad1_gugup": 0, "gad2_kontrol_khawatir": 1, "gad3_banyak_khawatir": 2,
            "gad4_sulit_rileks": 3, "gad5_gelisah": 2, "gad6_mudah_kesal": 1, "gad7_takut_buruk": 0
        }
        sukses, pesan = svm_service.validasi_data_prediksi(data_valid)
        self.assertTrue(sukses, f"Harus sukses untuk GAD-7 valid: {pesan}")
        
        # 4. Nilai GAD-7 di luar 0–3 ditolak
        data_invalid_gad = data_valid.copy()
        data_invalid_gad["gad1_gugup"] = 4
        sukses, pesan = svm_service.validasi_data_prediksi(data_invalid_gad)
        self.assertFalse(sukses, "GAD-7 bernilai 4 harus ditolak")
        self.assertIn("GAD-7", pesan)
        
        # 5. Data kosong ditolak
        sukses, pesan = svm_service.validasi_data_prediksi({})
        self.assertFalse(sukses, "Data kosong harus ditolak")
        
    def test_database_connection(self):
        # 6. Memastikan koneksi database bisa dibuat
        conn = koneksi.buat_koneksi()
        self.assertIsNotNone(conn, "Koneksi database gagal dibuat")
        if conn:
            conn.close()
            
    def test_compare_colab_predictions(self):
        # Membandingkan minimal 5 baris dari data testing Colab dengan backend
        base_dir = Path(__file__).resolve().parent
        csv_path = base_dir / "model" / "data latih" / "paket_model_svm_gad7" / "hasil_prediksi_data_testing.csv"
        
        self.assertTrue(csv_path.exists(), "File hasil_prediksi_data_testing.csv tidak ditemukan")
        
        df = pd.read_csv(csv_path)
        # Ambil 5 baris pertama
        rows = df.head(5)
        
        print("\n--- Membandingkan Hasil Prediksi Colab vs Backend ---")
        for idx, row in rows.iterrows():
            # Bentuk input data
            input_data = {
                "gad1_gugup": int(row["gad1_gugup"]),
                "gad2_kontrol_khawatir": int(row["gad2_kontrol_khawatir"]),
                "gad3_banyak_khawatir": int(row["gad3_banyak_khawatir"]),
                "gad4_sulit_rileks": int(row["gad4_sulit_rileks"]),
                "gad5_gelisah": int(row["gad5_gelisah"]),
                "gad6_mudah_kesal": int(row["gad6_mudah_kesal"]),
                "gad7_takut_buruk": int(row["gad7_takut_buruk"])
            }
            
            # Prediksi backend
            pred_backend = svm_service.prediksi_kecemasan(input_data)
            pred_colab = row["kategori_prediksi"]
            
            # Bandingkan hasil
            self.assertEqual(
                pred_backend, pred_colab, 
                f"Hasil berbeda pada index {idx}. Colab: {pred_colab}, Backend: {pred_backend}"
            )
            print(f"[VERIFIED] Data ke-{idx+1}: Colab={pred_colab} | Backend={pred_backend} (SAMA/VALID)")
        print("----------------------------------------------------\n")

if __name__ == '__main__':
    unittest.main()
