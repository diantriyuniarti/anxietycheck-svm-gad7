# =========================================================
# File: koneksi.py
# Deskripsi: Fungsi koneksi ke database MySQL
# =========================================================

import mysql.connector
from mysql.connector import pooling
from konfigurasi import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

# Inisialisasi Connection Pool
try:
    koneksi_pool = pooling.MySQLConnectionPool(
        pool_name="anxietycheck_pool",
        pool_size=5,
        pool_reset_session=True,
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    print("[INFO] MySQL Connection Pool berhasil diinisialisasi.")
except Exception as e:
    print(f"[WARNING] Gagal menginisialisasi MySQL Connection Pool: {e}")
    koneksi_pool = None


def buat_koneksi():
    """Membuat dan mengembalikan koneksi ke database MySQL menggunakan pooling."""
    if koneksi_pool:
        try:
            return koneksi_pool.get_connection()
        except Exception as e:
            print(f"[WARNING] Gagal mengambil koneksi dari pool: {e}. Mencoba koneksi langsung...")
            
    # Fallback jika pool gagal atau tidak tersedia
    try:
        koneksi = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return koneksi
    except mysql.connector.Error as err:
        print(f"[ERROR] Gagal terhubung ke database (Direct Connection): {err}")
        return None


def tutup_koneksi(koneksi, cursor=None):
    """Menutup/mengembalikan cursor dan koneksi ke pool."""
    try:
        if cursor:
            cursor.close()
        if koneksi:
            # Jika koneksi dari pool, close() sebenarnya hanya mengembalikan koneksi ke pool
            koneksi.close()
    except Exception as e:
        print(f"[ERROR] Gagal menutup/mengembalikan koneksi: {e}")
