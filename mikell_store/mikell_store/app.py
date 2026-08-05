"""
app.py
Aplikasi Flask untuk website company profile mikell.store.

Jalankan dengan:
    python app.py
lalu buka http://127.0.0.1:5000 di browser.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_db_connection, init_db

app = Flask(__name__)
app.secret_key = "ganti-dengan-secret-key-anda-sendiri"  # dipakai untuk flash message


@app.route("/")
def beranda():
    conn = get_db_connection()
    produk = conn.execute("SELECT * FROM produk ORDER BY urutan").fetchall()
    testimoni = conn.execute("SELECT * FROM testimoni ORDER BY urutan").fetchall()
    conn.close()
    return render_template("index.html", produk=produk, testimoni=testimoni)


@app.route("/kontak", methods=["POST"])
def kirim_kontak():
    nama = request.form.get("nama", "").strip()
    email = request.form.get("email", "").strip()
    pesan = request.form.get("pesan", "").strip()

    if not nama or not email or not pesan:
        flash("Semua kolom wajib diisi.", "error")
        return redirect(url_for("beranda") + "#kontak")

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO pesan_kontak (nama, email, pesan) VALUES (?, ?, ?)",
        (nama, email, pesan),
    )
    conn.commit()
    conn.close()

    flash("Pesan Anda berhasil terkirim. Terima kasih!", "success")
    return redirect(url_for("beranda") + "#kontak")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
