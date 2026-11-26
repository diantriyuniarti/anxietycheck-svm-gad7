# =========================================================
# File: konfigurasi.py
# Deskripsi: Konfigurasi aplikasi dan pengambilan data dari .env
# =========================================================

import os
from dotenv import load_dotenv

# Muat file .env jika ada
load_dotenv()

# Konfigurasi Aplikasi
SECRET_KEY = os.getenv('SECRET_KEY', 'anxietycheck_prod_secret_key_2026_99a8b7c6d5e4f321')

# Konfigurasi Database MySQL
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'db_anxietycheck')
