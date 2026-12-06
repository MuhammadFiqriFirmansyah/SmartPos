"""Membuat schema dan mengisi data awal tanpa mengganggu data yang sudah ada."""
import sqlite3
from datetime import datetime
from pathlib import Path
from database import DATABASE_PATH, DATABASE_DIR
from product_codes import migrate_product_codes, next_product_code, product_code_prefix

CATEGORIES = ["Makanan", "Minuman", "Alat Tulis", "Elektronik", "Kebutuhan Harian"]
PRODUCTS = [
    ("Kopi Susu", "Minuman", 15000, 30),
    ("Americano", "Minuman", 12000, 25),
    ("Air Mineral", "Minuman", 5000, 50),
    ("Roti Cokelat", "Makanan", 8000, 20),
    ("Pulpen", "Alat Tulis", 3000, 100),
    ("Buku Tulis", "Alat Tulis", 7000, 60),
    ("Pensil 2B", "Alat Tulis", 2500, 80),
    ("Penghapus", "Alat Tulis", 2000, 70),
    ("Keyboard USB", "Elektronik", 85000, 12),
    ("Mouse Wireless", "Elektronik", 120000, 8),
    ("Flashdisk 32GB", "Elektronik", 75000, 15),
    ("Mi Instan", "Kebutuhan Harian", 3500, 45),
    ("Tisu Wajah", "Kebutuhan Harian", 11000, 18),
    ("Sabun Mandi", "Kebutuhan Harian", 6000, 35),
    ("Keripik Kentang", "Makanan", 10000, 5),
]


def initialize_database():
    DATABASE_DIR.mkdir(exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
        # MATERI 3: INSERT data
        connection.executescript(schema)
        product_columns = {
            row["name"] for row in connection.execute("PRAGMA table_info(produk)")
        }
        if "stok_minimum" not in product_columns:
            connection.execute(
                "ALTER TABLE produk ADD COLUMN stok_minimum INTEGER NOT NULL DEFAULT 5 CHECK (stok_minimum >= 0)"
            )
        for category in CATEGORIES:
            connection.execute("INSERT OR IGNORE INTO kategori (nama_kategori) VALUES (?)", (category,))
        migrate_product_codes(connection)
        for name, category, price, stock in PRODUCTS:
            category_row = connection.execute(
                "SELECT id FROM kategori WHERE nama_kategori = ?",
                (category,),
            ).fetchone()
            if not category_row:
                raise RuntimeError(f"Kategori seed tidak ditemukan: {category}")
            existing = connection.execute(
                "SELECT id FROM produk WHERE kategori_id = ? AND nama_produk = ?",
                (category_row["id"], name),
            ).fetchone()
            if existing:
                continue
            code = next_product_code(connection, product_code_prefix(category))
            connection.execute(
                """INSERT INTO produk
                (kode_produk, nama_produk, kategori_id, harga, stok)
                VALUES (?, ?, ?, ?, ?)""",
                (code, name, category_row["id"], price, stock),
            )
        baseline_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        existing_products = connection.execute(
            """SELECT p.id, p.kode_produk, p.nama_produk, p.stok FROM produk p
            WHERE NOT EXISTS (
                SELECT 1 FROM riwayat_stok r WHERE r.produk_id = p.id
            )"""
        ).fetchall()
        for product in existing_products:
            connection.execute(
                """INSERT INTO riwayat_stok
                (produk_id, kode_produk, nama_produk, jenis, perubahan, stok_sebelum, stok_sesudah, catatan, tanggal)
                VALUES (?, ?, ?, 'saldo_awal', 0, 0, ?, ?, ?)""",
                (
                    product["id"],
                    product["kode_produk"],
                    product["nama_produk"],
                    product["stok"],
                    "Saldo awal saat riwayat stok diaktifkan",
                    baseline_time,
                ),
            )
        # commit() menyimpan seluruh perubahan secara permanen.
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
    print(f"Database siap: {DATABASE_PATH}")


if __name__ == "__main__":
    initialize_database()
