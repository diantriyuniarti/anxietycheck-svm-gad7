import os
import mysql.connector

def import_sql_file(cursor, filepath):
    print(f"[INFO] Membaca dan mengeksekusi file: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        sql_content = f.read()

    # Split statements by semicolon
    statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]
    for stmt in statements:
        # Skip USE statement if database is already selected
        if stmt.upper().startswith("USE "):
            continue
        try:
            cursor.execute(stmt)
        except Exception as e:
            print(f"[WARN] Error executing statement: {e}")

def run_import():
    host = os.getenv('MYSQLHOST', 'mysql.railway.internal')
    user = os.getenv('MYSQLUSER', 'root')
    password = os.getenv('MYSQLPASSWORD', 'BsJaHPhxQFsWzLsWyESrcnutcsuyyHaE')
    database = os.getenv('MYSQLDATABASE', 'railway')
    port = int(os.getenv('MYSQLPORT', 3306))

    print(f"[INFO] Connecting to MySQL on {host}:{port} ({database})...")
    conn = mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database,
        port=port
    )
    cursor = conn.cursor()

    base_dir = os.path.dirname(__file__)
    schema_path = os.path.join(base_dir, 'anxietycheck.sql')
    data_path = os.path.join(base_dir, 'data_awal.sql')

    import_sql_file(cursor, schema_path)
    import_sql_file(cursor, data_path)

    # Clean dummy users
    cursor.execute("DELETE FROM log_login WHERE id_user IN (SELECT id_user FROM users WHERE role = 'pengguna')")
    cursor.execute("DELETE FROM tes_kecemasan WHERE id_user IN (SELECT id_user FROM users WHERE role = 'pengguna')")
    cursor.execute("DELETE FROM users WHERE role = 'pengguna'")

    conn.commit()
    cursor.close()
    conn.close()
    print("[SUCCESS] Import skema & data awal ke Railway MySQL berhasil!")

if __name__ == '__main__':
    run_import()
