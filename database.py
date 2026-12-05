import sqlite3

koneksi = sqlite3.connect("warung.db")
cur = koneksi.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS barang (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kode TEXT,
    nama TEXT,
    harga INTEGER,
    stok INTEGER
)
""")
koneksi.commit()

def lihat_semua():
    cur.execute("SELECT * FROM barang")
    return cur.fetchall()

def input_data(kode, nama, harga, stok):
    cur.execute("INSERT INTO barang (kode, nama, harga, stok) VALUES (?, ?, ?, ?)", (kode, nama, harga, stok))
    koneksi.commit()

def update_data(id_nya, kode, nama, harga, stok):
    cur.execute("UPDATE barang SET kode=?, nama=?, harga=?, stok=? WHERE id=?", (kode, nama, harga, stok, id_nya))
    koneksi.commit()

def delete_data(id_nya):
    cur.execute("DELETE FROM barang WHERE id=?", (id_nya,))
    koneksi.commit()

def search_data(keyword):
    query = "SELECT * FROM barang WHERE kode LIKE ? OR nama LIKE ?"
    cur.execute(query, ('%' + keyword + '%', '%' + keyword + '%'))
   
def cari_kode(kd):
    cur.execute("SELECT * FROM barang WHERE kode=?", (kd,))
    return cur.fetchone()