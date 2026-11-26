import sys
import os

# Menambahkan parent directory ke system path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import koneksi

def bersihkan_data_dummy():
    print("=== Skrip Pembersihan Data Pengguna Dummy AnxietyCheck ===")
    conn = koneksi.buat_koneksi()
    if not conn:
        print("[ERROR] Gagal terhubung ke database. Pastikan servis MySQL Laragon aktif.")
        return False

    try:
        cursor = conn.cursor()

        # Hitung jumlah pengguna role 'pengguna' sebelum pembersihan
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'pengguna'")
        total_pengguna = cursor.fetchone()[0]
        print(f"[INFO] Jumlah pengguna dummy (role='pengguna') saat ini: {total_pengguna}")

        if total_pengguna > 0:
            # 1. Hapus log login pengguna dummy
            cursor.execute("""
                DELETE FROM log_login 
                WHERE id_user IN (SELECT id_user FROM users WHERE role = 'pengguna')
            """)
            print(f"[INFO] Log login pengguna dummy berhasil dibersihkan.")

            # 2. Hapus tes kecemasan pengguna dummy
            cursor.execute("""
                DELETE FROM tes_kecemasan 
                WHERE id_user IN (SELECT id_user FROM users WHERE role = 'pengguna')
            """)
            print(f"[INFO] Riwayat tes kecemasan pengguna dummy berhasil dibersihkan.")

            # 3. Hapus pengguna dummy (role = 'pengguna')
            cursor.execute("DELETE FROM users WHERE role = 'pengguna'")
            conn.commit()
            print(f"[SUCCESS] Berhasil menghapus {total_pengguna} akun pengguna dummy dari database!")
        else:
            print("[INFO] Tidak ada data pengguna dummy yang perlu dihapus.")

        # Cek sisa pengguna (Admin)
        cursor.execute("SELECT id_user, nama, username, role FROM users")
        sisa_users = cursor.fetchall()
        print("\n=== Daftar Akun Pengguna yang Tersedia Saat Ini ===")
        for u in sisa_users:
            print(f"- ID: {u[0]} | Nama: {u[1]} | Username: {u[2]} | Role: {u[3]}")

        print("========================================================\n")
        return True

    except Exception as e:
        conn.rollback()
        print(f"[ERROR] Gagal membersihkan data: {e}")
        return False
    finally:
        koneksi.tutup_koneksi(conn, cursor)

if __name__ == '__main__':
    bersihkan_data_dummy()
