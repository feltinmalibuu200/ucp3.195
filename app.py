# Robin adalah seorang pengembang perangkat lunak pemula yang baru bergabung di perusahaan teknologi Creative Media Solution yang berlokasi di Yogyakarta.
# Pada suatu hari, manajernya memberikan tugas khusus: Robin di minta untuk mengembangkan sebuah sistem manajemen internal untuk platform Streaming Musik milik salah satu klien perusahaan.
# dengan tujuan utama mempermudahkan admin dalam mengelola data lagu dan penyanyi secara cepat, aman, dan terstruktur.
# Sistem ini harus mampu menyimpan informasi ditail mengenai lagu yang tersedia, identitas penyanyi, gendre musik, dan catatan tanggal rilis secara akurat.
# Untuk mewujudkan hal ini, mahasiswa diminta membantu robin dalam merancang database SQLite yang terdiri dari duatabel utama, masing-masing memiliki tiga kolom, agar data tersimpan dengan rapi dan mudah diakses.
# Tabel pertama adalah tabel Lagu, yang memuat kolom ID Lagu (primary key yang dibuat otomatis), Judul lagu, dan Tanggal rilis, sedangkan tabel kedua adalah tabel penyanyi, yang terdiri dari kolom ID penyanyi
# (primary key otomatis), Nama Penyanyi, dan Gendre Musik


import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = 'books.db'

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS songs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        lagu VARCHAR(100) NOT NULL,
        penyanyi VARCHAR(100) NOT NULL
    )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    books = conn.execute("SELECT * FROM songs").fetchall()
    conn.close()
    return render_template('index.html', books= books)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        lagu = request.form['lagu']
        penyanyi = request.form['penyanyi']
        conn = connectdb()
        conn.execute(
            "INSERT INTO books (lagu, penyanyi) VALUES (?, ?)",
            (lagu, penyanyi)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    book = conn.execute (
        "SELECT * FROM books WHERE id = ?", (id,)
    ).fetchone()

    if not book:
        return "lagu tidak ditemukan", 550

    if request.method == 'POST':
        lagu = request.form['lagu']
        penyanyi = request.form['penyanyi']
        conn.execute(
            "UPDATE books SET lagu = ?, penyanyi = ? WHERE id = ?",
            (lagu, penyanyi, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', book=book)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM books WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))
    
if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=6003, debug=True)