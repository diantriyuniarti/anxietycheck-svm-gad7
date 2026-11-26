# =========================================================
# File: latih_ulang_model_10fitur.py
# Deskripsi: Melatih ulang model SVM produksi dengan 10 fitur
#            (tanpa 4 fitur pendukung: durasi_media_sosial,
#            kualitas_tidur, dampak_aktivitas, riwayat_konsultasi)
# =========================================================

import os
import joblib
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# Path
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "model" / "paket_model_dan_perhitungan_svm_gad7" / "support_vector_model_utama.csv"
MODEL_OUTPUT = BASE_DIR / "model" / "model_svm_gad7_produksi.joblib"
MODEL_EVAL_OUTPUT = BASE_DIR / "model" / "model_svm_gad7_evaluasi.joblib"

print("=" * 60)
print("PELATIHAN ULANG MODEL SVM (10 FITUR)")
print("=" * 60)

# 1. Muat dataset
print("\n[1] Memuat dataset...")
df = pd.read_csv(CSV_PATH)
print(f"    Total baris: {len(df)}")
print(f"    Kolom awal: {list(df.columns)}")

# 2. Hapus 4 kolom pendukung
kolom_hapus = ['durasi_media_sosial', 'kualitas_tidur', 'dampak_aktivitas', 'riwayat_konsultasi']
df = df.drop(columns=kolom_hapus, errors='ignore')
print(f"\n[2] Kolom setelah penghapusan fitur pendukung: {list(df.columns)}")

# 3. Pisahkan fitur dan target
target_col = 'kelas_aktual'
X = df.drop(columns=[target_col])
y = df[target_col]
print(f"\n[3] Fitur (X): {list(X.columns)} ({len(X.columns)} fitur)")
print(f"    Target (y): {target_col}")
print(f"    Distribusi kelas:\n{y.value_counts().to_string()}")

# 4. Definisikan fitur numerik dan kategorikal
fitur_numerik = ['usia', 'gad1_gugup', 'gad2_kontrol_khawatir', 'gad3_banyak_khawatir',
                 'gad4_sulit_rileks', 'gad5_gelisah', 'gad6_mudah_kesal', 'gad7_takut_buruk']
fitur_kategorikal = ['jenis_kelamin', 'status']

print(f"\n[4] Fitur numerik: {fitur_numerik}")
print(f"    Fitur kategorikal: {fitur_kategorikal}")

# 5. Bagi data latih dan data uji (80:20)
print("\n[5] Membagi data latih dan uji (80:20)...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"    Data latih: {len(X_train)}")
print(f"    Data uji: {len(X_test)}")

# 6. Buat pipeline preprocessing + SVM
preprocessor = ColumnTransformer(
    transformers=[
        ('numerik', StandardScaler(), fitur_numerik),
        ('kategorikal', OneHotEncoder(handle_unknown='ignore'), fitur_kategorikal)
    ],
    verbose_feature_names_out=False
)

pipeline = Pipeline([
    ('preprocessing', preprocessor),
    ('model', SVC(decision_function_shape='ovo', class_weight='balanced'))
])

# 7. Grid Search dengan Stratified 5-Fold CV
print("\n[6] Menjalankan GridSearchCV (Stratified 5-Fold)...")
param_grid = {
    'model__C': [1, 10],
    'model__kernel': ['linear']
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
grid_search = GridSearchCV(pipeline, param_grid, cv=cv, scoring='accuracy', n_jobs=-1, verbose=0)
grid_search.fit(X_train, y_train)

print(f"    Parameter terbaik: {grid_search.best_params_}")
print(f"    Akurasi CV terbaik: {round(grid_search.best_score_ * 100, 2)}%")

# 8. Evaluasi pada data uji
print("\n[7] Evaluasi pada data uji...")
model_eval = grid_search.best_estimator_
y_pred = model_eval.predict(X_test)

akurasi = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
recall_val = recall_score(y_test, y_pred, average='weighted', zero_division=0)
f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)

print(f"    Akurasi  : {round(akurasi * 100, 2)}%")
print(f"    Precision: {round(precision * 100, 2)}%")
print(f"    Recall   : {round(recall_val * 100, 2)}%")
print(f"    F1-Score : {round(f1 * 100, 2)}%")
print(f"\n    Classification Report:")
print(classification_report(y_test, y_pred))

# 9. Simpan model evaluasi
print(f"\n[8] Menyimpan model evaluasi ke: {MODEL_EVAL_OUTPUT}")
joblib.dump(model_eval, MODEL_EVAL_OUTPUT)

# 10. Latih ulang dengan 100% data untuk produksi
print("\n[9] Melatih model produksi dengan 100% data...")
best_params = grid_search.best_params_
pipeline_prod = Pipeline([
    ('preprocessing', preprocessor),
    ('model', SVC(
        C=best_params['model__C'],
        kernel=best_params['model__kernel'],
        decision_function_shape='ovo',
        class_weight='balanced'
    ))
])
pipeline_prod.fit(X, y)

# 11. Simpan model produksi
print(f"\n[10] Menyimpan model produksi ke: {MODEL_OUTPUT}")
joblib.dump(pipeline_prod, MODEL_OUTPUT)

print("\n" + "=" * 60)
print("PELATIHAN ULANG SELESAI!")
print(f"Model produksi tersimpan di: {MODEL_OUTPUT}")
print("=" * 60)
