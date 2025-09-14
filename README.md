# 📚 Proyek Akhir Semester 2 Ken - Mata Kuliah Basis Data  
### Aplikasi Pemesanan Sederhana Kafe Rekopi

## 📖 Deskripsi
Proyek ini adalah aplikasi pemesanan sederhana untuk **Kafe Rekopi**, dibuat sebagai tugas akhir mata kuliah **Basis Data**.  
Aplikasi dibangun menggunakan **PostgreSQL** sebagai sistem basis data dan **Python** sebagai bahasa pemrograman utama.  
Koneksi antara Python dan PostgreSQL dilakukan dengan library **psycopg2**.  

## 🐈‍⬛ Fitur utama
### 👨‍💼 Admin
Admin bertanggung jawab atas pengelolaan sistem kafe Rekopi. Fitur yang tersedia:
- **Login & Logout** untuk masuk/keluar dari sistem.  
- **Manajemen katalog**: tambah produk baru, ubah harga, ubah status ketersediaan, hapus produk.  
- **Monitoring katalog**: cek daftar produk yang tersedia.  
- **Manajemen pesanan**: cek pesanan pelanggan, ubah status (in queue, in process, finished).  
- **Pengelolaan pelanggan**: lihat data pelanggan yang terdaftar.  
- **Keuangan**: input pengeluaran, cek laporan keuangan, lihat laba, cek struk pesanan.  

### 🧑‍🤝‍🧑 Pelanggan
Pelanggan adalah pengguna yang melakukan pemesanan. Fitur yang tersedia:
- **Register & Login** untuk membuat dan masuk ke akun pelanggan.  
- **Pemesanan**: lakukan pesanan produk dari katalog.  
- **Monitoring pesanan**: cek status pesanan yang sedang berlangsung.  
- **Transaksi**: lihat struk/invoice dari pesanan, cek riwayat transaksi.  
- **Logout** untuk keluar dari sistem.  

---

## 🛠️ Teknologi yang Digunakan
- **PostgreSQL** → Database utama  
- **Python 3.x** → Bahasa pemrograman  
- **psycopg2** → Library koneksi database PostgreSQL  
