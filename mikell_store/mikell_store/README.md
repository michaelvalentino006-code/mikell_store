# mikell.store — Company Profile Website

Website company profile sederhana dibangun dengan **Flask (Python)**, **SQLite (database)**,
dan **CSS custom**.

## Struktur Project

```
mikell_store/
├── app.py                  # Aplikasi Flask (routing)
├── database.py             # Koneksi & skema SQLite + data awal
├── requirements.txt        # Dependency Python
├── mikell.db                # dibuat otomatis saat pertama dijalankan
├── templates/
│   ├── base.html            # Layout dasar (header, footer)
│   └── index.html           # Halaman utama
└── static/
    └── css/
        └── style.css         # Semua styling
```

## Cara Menjalankan

1. **Buat virtual environment (opsional tapi disarankan)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependency**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi**
   ```bash
   python app.py
   ```

4. Buka browser ke **http://127.0.0.1:5000**

Database `mikell.db` akan otomatis dibuat dan diisi data contoh (produk & testimoni)
saat pertama kali dijalankan.

## Fitur

- **Beranda**: hero, tentang kami, daftar produk (dari database), testimoni (dari database).
- **Form kontak**: pesan pengunjung tersimpan ke tabel `pesan_kontak` di SQLite.
- Desain responsif (mobile-friendly).

## Mengubah Konten

- **Produk / testimoni**: edit langsung di tabel `produk` dan `testimoni` pada database,
  atau ubah data awal (seed) di `database.py` lalu hapus file `mikell.db` supaya dibuat ulang.
- **Info kontak (email, WhatsApp, jam operasional)**: edit langsung di `templates/index.html`
  pada bagian `<div class="kontak-info">`.
- **Warna & font**: seluruh token desain ada di bagian atas `static/css/style.css` (`:root`).

## Melihat Pesan Masuk

Karena belum ada halaman admin, pesan dari form kontak bisa dicek langsung lewat SQLite:

```bash
python3 -c "
from database import get_db_connection
conn = get_db_connection()
for row in conn.execute('SELECT * FROM pesan_kontak'):
    print(dict(row))
"
```

Jika nanti dibutuhkan, halaman admin sederhana untuk melihat pesan bisa ditambahkan.
