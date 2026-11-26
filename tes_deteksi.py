from services import svm_service
svm_service.load_model()

kasus = [
    {"label": "Minimal (skor 2)", "data": {"usia": 20, "gad1_gugup": 0, "gad2_kontrol_khawatir": 1, "gad3_banyak_khawatir": 0, "gad4_sulit_rileks": 0, "gad5_gelisah": 1, "gad6_mudah_kesal": 0, "gad7_takut_buruk": 0, "jenis_kelamin": "Perempuan", "status": "Mahasiswa"}},
    {"label": "Ringan (skor 7)", "data": {"usia": 22, "gad1_gugup": 1, "gad2_kontrol_khawatir": 1, "gad3_banyak_khawatir": 1, "gad4_sulit_rileks": 1, "gad5_gelisah": 1, "gad6_mudah_kesal": 1, "gad7_takut_buruk": 1, "jenis_kelamin": "Laki-laki", "status": "Mahasiswa"}},
    {"label": "Sedang (skor 12)", "data": {"usia": 25, "gad1_gugup": 2, "gad2_kontrol_khawatir": 2, "gad3_banyak_khawatir": 2, "gad4_sulit_rileks": 1, "gad5_gelisah": 2, "gad6_mudah_kesal": 2, "gad7_takut_buruk": 1, "jenis_kelamin": "Perempuan", "status": "Belum bekerja"}},
    {"label": "Berat (skor 19)", "data": {"usia": 19, "gad1_gugup": 3, "gad2_kontrol_khawatir": 3, "gad3_banyak_khawatir": 3, "gad4_sulit_rileks": 2, "gad5_gelisah": 3, "gad6_mudah_kesal": 3, "gad7_takut_buruk": 2, "jenis_kelamin": "Laki-laki", "status": "Mahasiswa"}},
]

print("=" * 60)
print("PENGUJIAN DETEKSI DINI ANXIETY (4 SKENARIO)")
print("=" * 60)

cocok_semua = 0
for k in kasus:
    data = k["data"]
    skor = svm_service.hitung_skor_gad7(data)
    kategori_gad7 = svm_service.tentukan_kategori_skor(skor)
    hasil_svm = svm_service.prediksi_kecemasan(data)
    cocok = kategori_gad7 == hasil_svm
    if cocok:
        cocok_semua += 1
    status = "COCOK" if cocok else "BEDA"
    print("")
    print("  Skenario  : " + k["label"])
    print("  Skor GAD-7: " + str(skor) + "/21 -> Kategori: " + kategori_gad7)
    print("  Hasil SVM : " + hasil_svm)
    print("  Status    : " + status)

print("")
print("=" * 60)
print("HASIL: " + str(cocok_semua) + "/4 skenario berhasil terdeteksi dengan benar")
print("=" * 60)
