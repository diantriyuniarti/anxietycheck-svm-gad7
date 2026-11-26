# =========================================================
# File: wsgi.py
# Deskripsi: Berkas entri utama WSGI untuk server hosting produksi
#            (Gunicorn, Waitress, PythonAnywhere, Railway, Render)
# =========================================================

from app import app

if __name__ == "__main__":
    app.run()
