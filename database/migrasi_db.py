import sys
import os

# Menambahkan parent directory ke system path agar bisa mengimpor koneksi.py
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import koneksi

def run_migration():
    print("[INFO] Memulai migrasi database untuk tabel tes_kecemasan...")
    conn = koneksi.buat_koneksi()
    if not conn:
        print("[ERROR] Gagal terhubung ke database.")
        sys.exit(1)
        
    try:
        cursor = conn.cursor()
        
        # Mengambil daftar kolom yang sudah ada pada tabel tes_kecemasan
        cursor.execute("DESCRIBE tes_kecemasan")
        columns = [row[0] for row in cursor.fetchall()]
        
        # Daftar kolom baru beserta tipe datanya
        columns_to_add = {
            'usia': 'INT DEFAULT NULL',
            'jenis_kelamin': 'VARCHAR(50) DEFAULT NULL',
            'status': 'VARCHAR(100) DEFAULT NULL',
            'gad1_gugup': 'INT DEFAULT NULL',
            'gad2_kontrol_khawatir': 'INT DEFAULT NULL',
            'gad3_banyak_khawatir': 'INT DEFAULT NULL',
            'gad4_sulit_rileks': 'INT DEFAULT NULL',
            'gad5_gelisah': 'INT DEFAULT NULL',
            'gad6_mudah_kesal': 'INT DEFAULT NULL',
            'gad7_takut_buruk': 'INT DEFAULT NULL',
            'versi_model': "VARCHAR(100) DEFAULT '1.0.0'"
        }
        
        # Melakukan ALTER TABLE jika kolom belum terdaftar
        for col_name, col_type in columns_to_add.items():
            if col_name not in columns:
                alter_query = f"ALTER TABLE tes_kecemasan ADD COLUMN {col_name} {col_type}"
                cursor.execute(alter_query)
                print(f"[INFO] Kolom '{col_name}' berhasil ditambahkan.")
            else:
                print(f"[INFO] Kolom '{col_name}' sudah ada.")
        
        conn.commit()
        print("[SUCCESS] Migrasi database selesai dengan sukses.")
        
    except Exception as e:
        conn.rollback()
        print(f"[ERROR] Gagal melakukan migrasi database: {e}")
    finally:
        koneksi.tutup_koneksi(conn, cursor)

if __name__ == '__main__':
    run_migration()
