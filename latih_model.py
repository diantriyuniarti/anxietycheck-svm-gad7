# =========================================================
# File: latih_model.py
# Deskripsi: Proses pelatihan model Support Vector Machine
#            untuk klasifikasi tingkat kecemasan
# =========================================================

import os
import joblib
import numpy as np
from datetime import datetime
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from koneksi import buat_koneksi, tutup_koneksi


def buat_dataset():
    """
    Membuat dataset pelatihan. Mencoba memuat data dari dataset_riil.csv,
    jika tidak ditemukan akan melakukan fallback ke dataset sintetis.
    """
    path_csv = os.path.join(os.path.dirname(__file__), 'database', 'dataset_riil.csv')
    
    if os.path.exists(path_csv):
        print(f"    -> Memuat dataset riil dari: {path_csv}")
        data = []
        label = []
        try:
            import csv
            with open(path_csv, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    jawaban = [
                        int(row['gad1']),
                        int(row['gad2']),
                        int(row['gad3']),
                        int(row['gad4']),
                        int(row['gad5']),
                        int(row['gad6']),
                        int(row['gad7'])
                    ]
                    data.append(jawaban)
                    label.append(row['kategori'])
            return np.array(data), np.array(label)
        except Exception as e:
            print(f"    [WARNING] Gagal membaca dataset riil: {e}. Menggunakan data sintetis.")

    print("    -> Membuat dataset sintetis (fallback)...")
    data = []
    label = []

    np.random.seed(42)

    # Kategori Minimal (skor 0-4)
    for _ in range(100):
        jawaban = np.random.randint(0, 2, size=7)
        while sum(jawaban) > 4:
            jawaban = np.random.randint(0, 2, size=7)
        data.append(jawaban)
        label.append('Minimal')

    # Kategori Ringan (skor 5-9)
    for _ in range(100):
        jawaban = np.random.randint(0, 3, size=7)
        while sum(jawaban) < 5 or sum(jawaban) > 9:
            jawaban = np.random.randint(0, 3, size=7)
        data.append(jawaban)
        label.append('Ringan')

    # Kategori Sedang (skor 10-14)
    for _ in range(100):
        jawaban = np.random.randint(1, 4, size=7)
        while sum(jawaban) < 10 or sum(jawaban) > 14:
            jawaban = np.random.randint(1, 4, size=7)
        data.append(jawaban)
        label.append('Sedang')

    # Kategori Berat (skor 15-21)
    for _ in range(100):
        jawaban = np.random.randint(1, 4, size=7)
        while sum(jawaban) < 15 or sum(jawaban) > 21:
            jawaban = np.random.randint(1, 4, size=7)
        data.append(jawaban)
        label.append('Berat')

    return np.array(data), np.array(label)


def latih_dan_simpan():
    """Melatih model SVM dan menyimpan ke file .pkl serta database."""
    print("=" * 50)
    print("PELATIHAN MODEL SUPPORT VECTOR MACHINE")
    print("=" * 50)

    # Buat dataset
    print("\n[1] Membuat dataset pelatihan...")
    X, y = buat_dataset()
    print(f"    Total data: {len(X)}")

    # Bagi data latih dan data uji
    print("\n[2] Membagi data latih dan data uji (80:20)...")
    X_latih, X_uji, y_latih, y_uji = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"    Data latih: {len(X_latih)}")
    print(f"    Data uji: {len(X_uji)}")

    # Latih model SVM dengan GridSearchCV
    print("\n[3] Melatih model SVM dengan GridSearchCV...")
    param_grid = {
        'C': [0.1, 1, 10, 100],
        'gamma': ['scale', 'auto', 0.001, 0.01, 0.1, 1],
        'kernel': ['linear', 'rbf', 'poly']
    }
    
    # Buat pencarian cross-validation 5-fold
    grid = GridSearchCV(SVC(random_state=42), param_grid, cv=5, scoring='accuracy', n_jobs=-1)
    grid.fit(X_latih, y_latih)
    
    model = grid.best_estimator_
    best_params = grid.best_params_
    print(f"    Model berhasil dilatih dengan parameter optimal:")
    print(f"    - Kernel: {best_params['kernel']}")
    print(f"    - C: {best_params['C']}")
    print(f"    - Gamma: {best_params['gamma']}")
    print(f"    - Akurasi CV Terbaik: {round(grid.best_score_ * 100, 2)}%")

    # Evaluasi model pada data uji
    print("\n[4] Mengevaluasi model pada data uji...")
    y_prediksi = model.predict(X_uji)
    akurasi = round(accuracy_score(y_uji, y_prediksi) * 100, 2)
    presisi = round(precision_score(y_uji, y_prediksi, average='weighted') * 100, 2)
    recall = round(recall_score(y_uji, y_prediksi, average='weighted') * 100, 2)
    f1 = round(f1_score(y_uji, y_prediksi, average='weighted') * 100, 2)

    print(f"    Akurasi  : {akurasi}%")
    print(f"    Precision: {presisi}%")
    print(f"    Recall   : {recall}%")
    print(f"    F1-Score : {f1}%")

    # Melatih ulang model menggunakan 100% dataset (seluruh X dan y) untuk rilis
    print("\n[5] Melatih ulang model dengan 100% dataset untuk versi live...")
    model_final = SVC(
        C=best_params['C'],
        gamma=best_params['gamma'],
        kernel=best_params['kernel'],
        random_state=42
    )
    model_final.fit(X, y)

    # Simpan model final ke file .pkl
    print("\n[6] Menyimpan model final ke file .pkl...")
    folder_model = os.path.join(os.path.dirname(__file__), 'model')
    os.makedirs(folder_model, exist_ok=True)
    path_model = os.path.join(folder_model, 'model_svm.pkl')
    joblib.dump(model_final, path_model)
    print(f"    Model final disimpan di: {path_model}")

    # Simpan info model ke database
    print("\n[7] Menyimpan informasi model ke database...")
    try:
        koneksi = buat_koneksi()
        if koneksi:
            cursor = koneksi.cursor()
            sekarang = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            # Nonaktifkan model lama
            cursor.execute("UPDATE model_svm SET status_model = 'nonaktif', updated_at = %s", (sekarang,))

            # Simpan model baru beserta parameter terbaiknya
            nama_model_dinamis = f"Model SVM (C={best_params['C']}, gamma={best_params['gamma']})"
            query = """
                INSERT INTO model_svm 
                (nama_model, nama_algoritma, kernel, nama_file_model, 
                 jumlah_data_latih, jumlah_data_uji, akurasi, `precision`, 
                 recall, f1_score, status_model, tanggal_latih, created_at, updated_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            nilai = (
                nama_model_dinamis, 'Support Vector Machine', best_params['kernel'], 'model_svm.pkl',
                len(X_latih), len(X_uji), akurasi, presisi,
                recall, f1, 'aktif', sekarang, sekarang, sekarang
            )
            cursor.execute(query, nilai)
            koneksi.commit()
            print("    Informasi model berhasil disimpan ke database.")
            tutup_koneksi(koneksi, cursor)
    except Exception as e:
        print(f"    [WARNING] Gagal menyimpan ke database: {e}")
        print("    Model tetap tersimpan di file .pkl")

    print("\n" + "=" * 50)
    print("PELATIHAN SELESAI")
    print("=" * 50)


if __name__ == '__main__':
    latih_dan_simpan()
