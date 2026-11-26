-- =========================================================================
-- File: data_awal.sql
-- Deskripsi: Data awal (seeding data) untuk database db_anxietycheck
-- =========================================================================

-- -------------------------------------------------------------------------
-- 1. Data Admin Default (Produksi)
-- Password Admin: AdminAnxiety2026!
-- -------------------------------------------------------------------------
INSERT INTO users (nama, username, email, password_hash, jenis_kelamin, usia, pendidikan_pekerjaan, role, status, created_at, updated_at)
VALUES (
    'Administrator', 'admin', 'admin@anxietycheck.com',
    'scrypt:32768:8:1$boKAoV6qqMdRXBv1$3d24fdd3fa1afaa9722642ed72c799386bb902a714b02468e1bf666b71ce40cb66e71a07de01d61b22afdb795822e4611c84c3f34daadab3d5db407c96416351',
    'Laki-laki', 25, 'Admin Sistem',
    'admin', 'aktif', NOW(), NOW()
);

-- -------------------------------------------------------------------------
-- 3. Data Gejala (Pertanyaan GAD-7)
-- -------------------------------------------------------------------------
INSERT INTO gejala (kode_gejala, nama_gejala, pertanyaan, urutan_pertanyaan, status, created_at, updated_at)
VALUES 
('G01', 'Gugup/Cemas', 'Merasa gugup, cemas, atau tegang.', 1, 'aktif', NOW(), NOW()),
('G02', 'Khawatir Berlebihan', 'Tidak mampu menghentikan atau mengendalikan rasa khawatir.', 2, 'aktif', NOW(), NOW()),
('G03', 'Khawatir Banyak Hal', 'Terlalu banyak mengkhawatirkan berbagai hal.', 3, 'aktif', NOW(), NOW()),
('G04', 'Sulit Rileks', 'Sulit untuk rileks.', 4, 'aktif', NOW(), NOW()),
('G05', 'Gelisah', 'Sangat gelisah sehingga sulit untuk duduk diam.', 5, 'aktif', NOW(), NOW()),
('G06', 'Mudah Kesal', 'Mudah merasa kesal atau mudah marah.', 6, 'aktif', NOW(), NOW()),
('G07', 'Takut', 'Merasa takut seolah-olah sesuatu yang buruk akan terjadi.', 7, 'aktif', NOW(), NOW());

-- -------------------------------------------------------------------------
-- 4. Data Model SVM Awal
-- -------------------------------------------------------------------------
INSERT INTO model_svm (nama_model, nama_algoritma, kernel, nama_file_model, jumlah_data_latih, jumlah_data_uji, akurasi, `precision`, recall, f1_score, status_model, tanggal_latih, created_at, updated_at)
VALUES (
    'SVM klasifikasi kategori skor GAD-7', 'Support Vector Machine', 'linear', 'model_svm_gad7_produksi.joblib',
    444, 112, 100.00, 100.00, 100.00, 100.00,
    'aktif', NOW(), NOW(), NOW()
);

-- -------------------------------------------------------------------------
-- 5. Data Contoh Sesi Tes dan Hasil Tes
-- -------------------------------------------------------------------------

-- Tes untuk Andi (id_user = 2) - Skor: 3 (Minimal)
INSERT INTO tes_kecemasan (id_user, tanggal_tes, total_skor, hasil_svm, tingkat_kecemasan, rekomendasi, status_tes, created_at, updated_at)
VALUES (2, '2024-12-01 10:00:00', 3, 'Minimal', 'Minimal', 'Tetap jaga pola tidur, makan, aktivitas, dan kesehatan mental Anda.', 'selesai', '2024-12-01 10:00:00', '2024-12-01 10:00:00');

-- Jawaban detail tes Andi (id_tes = 1)
INSERT INTO detail_jawaban (id_tes, id_gejala, jawaban, created_at) VALUES
(1, 1, 1, '2024-12-01 10:00:00'),
(1, 2, 0, '2024-12-01 10:00:00'),
(1, 3, 1, '2024-12-01 10:00:00'),
(1, 4, 0, '2024-12-01 10:00:00'),
(1, 5, 0, '2024-12-01 10:00:00'),
(1, 6, 1, '2024-12-01 10:00:00'),
(1, 7, 0, '2024-12-01 10:00:00');

-- Tes untuk Siti (id_user = 3) - Skor: 8 (Ringan)
INSERT INTO tes_kecemasan (id_user, tanggal_tes, total_skor, hasil_svm, tingkat_kecemasan, rekomendasi, status_tes, created_at, updated_at)
VALUES (3, '2024-12-02 14:00:00', 8, 'Ringan', 'Ringan', 'Lakukan manajemen stres dan pastikan istirahat yang cukup.', 'selesai', '2024-12-02 14:00:00', '2024-12-02 14:00:00');

-- Jawaban detail tes Siti (id_tes = 2)
INSERT INTO detail_jawaban (id_tes, id_gejala, jawaban, created_at) VALUES
(2, 1, 1, '2024-12-02 14:00:00'),
(2, 2, 1, '2024-12-02 14:00:00'),
(2, 3, 2, '2024-12-02 14:00:00'),
(2, 4, 1, '2024-12-02 14:00:00'),
(2, 5, 1, '2024-12-02 14:00:00'),
(2, 6, 1, '2024-12-02 14:00:00'),
(2, 7, 1, '2024-12-02 14:00:00');

-- Tes kedua Andi (id_user = 2) - Skor: 12 (Sedang)
INSERT INTO tes_kecemasan (id_user, tanggal_tes, total_skor, hasil_svm, tingkat_kecemasan, rekomendasi, status_tes, created_at, updated_at)
VALUES (2, '2024-12-05 09:00:00', 12, 'Sedang', 'Sedang', 'Pertimbangkan untuk bercerita dengan orang terpercaya atau konsultasi dengan tenaga profesional.', 'selesai', '2024-12-05 09:00:00', '2024-12-05 09:00:00');

-- Jawaban detail tes kedua Andi (id_tes = 3)
INSERT INTO detail_jawaban (id_tes, id_gejala, jawaban, created_at) VALUES
(3, 1, 2, '2024-12-05 09:00:00'),
(3, 2, 2, '2024-12-05 09:00:00'),
(3, 3, 2, '2024-12-05 09:00:00'),
(3, 4, 1, '2024-12-05 09:00:00'),
(3, 5, 2, '2024-12-05 09:00:00'),
(3, 6, 1, '2024-12-05 09:00:00'),
(3, 7, 2, '2024-12-05 09:00:00');

-- Tes Budi (id_user = 4) - Skor: 17 (Berat)
INSERT INTO tes_kecemasan (id_user, tanggal_tes, total_skor, hasil_svm, tingkat_kecemasan, rekomendasi, status_tes, created_at, updated_at)
VALUES (4, '2024-12-03 11:00:00', 17, 'Berat', 'Berat', 'Disarankan segera berkonsultasi kepada psikolog, konselor, atau tenaga kesehatan profesional.', 'selesai', '2024-12-03 11:00:00', '2024-12-03 11:00:00');

-- Jawaban detail tes Budi (id_tes = 4)
INSERT INTO detail_jawaban (id_tes, id_gejala, jawaban, created_at) VALUES
(4, 1, 3, '2024-12-03 11:00:00'),
(4, 2, 2, '2024-12-03 11:00:00'),
(4, 3, 3, '2024-12-03 11:00:00'),
(4, 4, 2, '2024-12-03 11:00:00'),
(4, 5, 3, '2024-12-03 11:00:00'),
(4, 6, 2, '2024-12-03 11:00:00'),
(4, 7, 2, '2024-12-03 11:00:00');
