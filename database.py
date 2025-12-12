import sqlite3

DB_NAME = "bengkel.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS motor (
            plat TEXT PRIMARY KEY,
            nama TEXT,
            kerusakan TEXT,
            tingkat INTEGER
        )
    """)
    conn.commit()
    conn.close()


def insert_motor(motor):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO motor (plat, nama, kerusakan, tingkat)
        VALUES (?, ?, ?, ?)
    """, (motor.plat, motor.nama, motor.kerusakan, motor.tingkat))
    conn.commit()
    conn.close()


def get_all_motor():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT plat, nama, kerusakan, tingkat FROM motor")
    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_motor_by_plat(plat):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM motor WHERE plat = ?", (plat,))
    conn.commit()
    conn.close()