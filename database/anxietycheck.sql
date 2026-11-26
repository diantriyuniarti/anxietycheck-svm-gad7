-- =========================================================================
-- Nama Database : db_anxietycheck
-- Deskripsi     : Struktur database hasil penyesuaian ERD (Entity Relationship Diagram)
--                Menggunakan MySQL/MariaDB dengan Engine InnoDB
-- =========================================================================

-- =========================================================================
-- PETUNJUK HIERARKI & RELASI (Untuk Pembuatan ERD)
-- =========================================================================
-- [users] 1 -------- 0..* [log_login]       (Relasi: id_user)
-- [users] 1 -------- 0..* [tes_kecemasan]   (Relasi: id_user)
-- [tes_kecemasan] 1 - 0..* [detail_jawaban]  (Relasi: id_tes)
-- [gejala] 1 -------- 0..* [detail_jawaban]  (Relasi: id_gejala)
-- =========================================================================


-- -------------------------------------------------------------------------
-- 1. Tabel: users
-- Deskripsi: Menyimpan kredensial dan profil user (admin & pengguna)
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id_user INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    jenis_kelamin VARCHAR(50) NOT NULL,
    usia INT NOT NULL,
    pendidikan_pekerjaan VARCHAR(100),
    role ENUM('admin', 'pengguna') NOT NULL DEFAULT 'pengguna',
    status ENUM('aktif', 'nonaktif') NOT NULL DEFAULT 'aktif',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;


-- -------------------------------------------------------------------------
-- 2. Tabel: log_login
-- Deskripsi: Mencatat riwayat masuk/keluar sistem dari user
-- Kardinalitas: Many-to-One dengan tabel users
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS log_login (
    id_log_login INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    waktu_login DATETIME NOT NULL,
    waktu_logout DATETIME NULL,
    alamat_ip VARCHAR(100),
    status_login VARCHAR(30) NOT NULL,
    CONSTRAINT fk_log_login_users
        FOREIGN KEY (id_user) REFERENCES users(id_user)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;


-- -------------------------------------------------------------------------
-- 3. Tabel: gejala
-- Deskripsi: Butir gejala kecemasan berdasarkan kuesioner GAD-7
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS gejala (
    id_gejala INT AUTO_INCREMENT PRIMARY KEY,
    kode_gejala VARCHAR(20) NOT NULL UNIQUE,
    nama_gejala VARCHAR(150) NOT NULL,
    pertanyaan TEXT NOT NULL,
    urutan_pertanyaan INT NOT NULL DEFAULT 0,
    status ENUM('aktif', 'nonaktif') NOT NULL DEFAULT 'aktif',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;


-- -------------------------------------------------------------------------
-- 4. Tabel: tes_kecemasan
-- Deskripsi: Satu sesi pengujian kecemasan beserta hasil akhirnya (Skor & Kategori)
-- Kardinalitas: Many-to-One dengan tabel users
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS tes_kecemasan (
    id_tes INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    tanggal_tes DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    total_skor INT NOT NULL DEFAULT 0,
    hasil_svm VARCHAR(100) NOT NULL DEFAULT 'Minimal',
    tingkat_kecemasan VARCHAR(50) NOT NULL DEFAULT 'Minimal',
    rekomendasi TEXT,
    status_tes VARCHAR(30) NOT NULL DEFAULT 'selesai',
    usia INT DEFAULT NULL,
    jenis_kelamin VARCHAR(50) DEFAULT NULL,
    status VARCHAR(100) DEFAULT NULL,
    gad1_gugup INT DEFAULT NULL,
    gad2_kontrol_khawatir INT DEFAULT NULL,
    gad3_banyak_khawatir INT DEFAULT NULL,
    gad4_sulit_rileks INT DEFAULT NULL,
    gad5_gelisah INT DEFAULT NULL,
    gad6_mudah_kesal INT DEFAULT NULL,
    gad7_takut_buruk INT DEFAULT NULL,
    versi_model VARCHAR(100) DEFAULT '1.0.0',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_tes_kecemasan_users
        FOREIGN KEY (id_user) REFERENCES users(id_user)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;


-- -------------------------------------------------------------------------
-- 5. Tabel: detail_jawaban
-- Deskripsi: Butir jawaban (skor 0-3) untuk setiap indikator gejala per tes
-- Kardinalitas: Many-to-One dengan tes_kecemasan dan gejala
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS detail_jawaban (
    id_detail INT AUTO_INCREMENT PRIMARY KEY,
    id_tes INT NOT NULL,
    id_gejala INT NOT NULL,
    jawaban INT NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_detail_jawaban_tes
        FOREIGN KEY (id_tes) REFERENCES tes_kecemasan(id_tes)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_detail_jawaban_gejala
        FOREIGN KEY (id_gejala) REFERENCES gejala(id_gejala)
        ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;


-- -------------------------------------------------------------------------
-- 6. Tabel: model_svm
-- Deskripsi: Menyimpan metadata dan hasil metrik evaluasi model SVM
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS model_svm (
    id_model INT AUTO_INCREMENT PRIMARY KEY,
    nama_model VARCHAR(150) NOT NULL,
    nama_algoritma VARCHAR(100) NOT NULL,
    kernel VARCHAR(50) NOT NULL,
    nama_file_model VARCHAR(255) NOT NULL,
    jumlah_data_latih INT NOT NULL DEFAULT 0,
    jumlah_data_uji INT NOT NULL DEFAULT 0,
    akurasi DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    `precision` DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    recall DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    f1_score DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    status_model ENUM('aktif', 'nonaktif') NOT NULL DEFAULT 'nonaktif',
    tanggal_latih DATETIME NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

