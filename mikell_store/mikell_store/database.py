"""
database.py
Mengelola koneksi SQLite dan skema database untuk company profile mikell.store.

Tabel:
- produk           : daftar produk/layanan yang ditampilkan di halaman utama
- testimoni        : ulasan pelanggan
- pesan_kontak     : pesan yang dikirim pengunjung lewat form kontak
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "mikell.db")


def get_db_connection():
    """Membuka koneksi ke database SQLite, hasil query berupa dict-like Row."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Membuat tabel jika belum ada, lalu mengisi data awal (seed) jika kosong."""
    conn = get_db_connection()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS produk (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            kode        TEXT NOT NULL,
            nama        TEXT NOT NULL,
            deskripsi   TEXT NOT NULL,
            harga       INTEGER NOT NULL,
            urutan      INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS testimoni (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nama        TEXT NOT NULL,
            peran       TEXT NOT NULL,
            isi         TEXT NOT NULL,
            urutan      INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS pesan_kontak (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nama        TEXT NOT NULL,
            email       TEXT NOT NULL,
            pesan       TEXT NOT NULL,
            dibuat_pada TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
        );
        """
    )

    # Seed produk hanya jika tabel masih kosong, supaya tidak duplikat tiap restart
    jumlah_produk = cur.execute("SELECT COUNT(*) FROM produk").fetchone()[0]
    if jumlah_produk == 0:
        cur.executemany(
            "INSERT INTO produk (kode, nama, deskripsi, harga, urutan) VALUES (?, ?, ?, ?, ?)",
            [
                ("SVC.01", "Deep Cleaning Laptop", "Pembersihan menyeluruh internal & eksternal, membersihkan kipas dan heatsink dari debu.", 150000, 1),
                ("SVC.02", "Repaste Thermal Paste", "Penggantian thermal paste CPU/GPU untuk performa thermal dan cooling optimal.", 120000, 2),
                ("SVC.03", "Upgrade RAM & SSD", "Upgrade memori RAM atau SSD dengan konsultasi spesifikasi dan kompatibilitas gratis.", 250000, 3),
                ("SVC.04", "Repair & Maintenance", "Perbaikan berbagai masalah hardware: baterai, keyboard, charge port, dan lainnya.", 300000, 4),
                ("SVC.05", "Laptop Gaming Service", "Service khusus laptop gaming: cooling, thermal repaste, dan optimasi performa untuk gaming.", 350000, 5),
            ],
        )

    jumlah_testimoni = cur.execute("SELECT COUNT(*) FROM testimoni").fetchone()[0]
    if jumlah_testimoni == 0:
        cur.executemany(
            "INSERT INTO testimoni (nama, peran, isi, urutan) VALUES (?, ?, ?, ?)",
            [
                ("Budi Santoso", "Freelance Designer", "Setelah repaste dan cleaning, laptop gaming saya kembali dingin dan performa smooth. Harga juga sangat reasonable!", 1),
                ("Sinta Wijaya", "Office Worker", "Laptop lama saya diperbaiki dengan rapi, sekarang tidak panas lagi. Teknisinya ramah dan profesional.", 2),
                ("Raka Hermawan", "Content Creator", "Upgrade SSD di sini cepat dan terpercaya. Layanannya bagus dengan konsultasi mengenai spesifikasi yang tepat.", 3),
            ],
        )

    conn.commit()
    conn.close()
