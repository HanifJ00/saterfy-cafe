# Saterfy Cafe

Website kafe full stack dengan pemesanan online, dibuat untuk belajar dan portofolio. Nama kafe, menu, dan teks hanyalah contoh. Pembayaran adalah simulasi, tidak ada uang asli.

## Fitur
- Banner slider otomatis
- Daftar menu dari database, lengkap dengan foto
- Keranjang: tambah, kurangi, hapus
- Pemesanan dengan nama dan nomor meja
- Pembayaran simulasi dengan status lunas
- Halaman admin untuk mengelola menu dan pesanan

## Teknologi
Python, Django, SQLite, HTML, Tailwind CSS, JavaScript

## Cara menjalankan (Windows)
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install django pillow python-dotenv`
4. `python manage.py migrate`
5. `python manage.py createsuperuser`
6. `python manage.py runserver`
7. Buka `http://127.0.0.1:8000/admin`, tambahkan menu, lalu buka halaman utama