import psycopg2 
import pandas as pd
from tabulate import tabulate
from datetime import datetime
import time
import pyfiglet
import os
# from pyfiglet import Figlet

def font_keren():
    font = 'Small'
    text = 'ReKopi'
    ascii_art = pyfiglet.figlet_format(text, font=font)
    print(ascii_art)

def clear_screen():
    os.system('cls')

def connectDB():
    try :
        conn = psycopg2.connect( #function bawaan, untuk koneksi ke database
            host = "localhost",
            database = "rekopi chp 2",
            user = "postgres",
            password = "123",
            port = "5432"
        )
        cur = conn.cursor() #untuk eksekusi query
        # print("berhasil koneksi")
        return conn, cur
    except Exception:
        # print("")
        return None

def getAllMenu():
    conn, cur = connectDB()
    query_select = "SELECT * FROM menu"
    cur.execute(query_select)
    data = cur.fetchall()
    for row in data:
        print(row)
    data = pd.DataFrame(data, columns = ["id", "nama", "harga", "id jenis"])
    data.index += 1
    print(data)
    conn.close()

# login ✅ udah cek
# register ✅ udah cek

def register():
    print("Register User")
    print("=============")
    conn, cur = connectDB()

    nama = input("Masukkan nama: ").title()
    while True :
        email = input("Masukkan email: ").lower()
        cur.execute("SELECT * FROM pelanggan WHERE email_pelanggan = %s;", (email,))
        cek_email = cur.fetchone()
        if cek_email:
            print("Email sudah terdaftar. Gunakan email lain.")
            continue
        else:
            break
    print("\nPassword berisi maksimal 8 karakter.")
    while True:
        password = str(input("Masukkan password: "))
        if len(password) > 8:
            print("Password tidak valid. Maksimal 8 karakter.")
            continue
        elif len(password) <= 8:
            break
        

    print("\nKonfirmasi Password")
    while True:
        konfirmasi_password = str(input("Masukkan password kembali: "))
        if konfirmasi_password == password:
            break
        else:
            print("Password tidak sesuai.")
            continue

    while True:
        print(f'''\nKonfirmasi Pendaftaran
Nama      : {nama}
Email     : {email}
Password  : {password}''')
    
        konfirmasi_akun = str(input("\nApakah anda yakin ingin membuat akun dengan detail berikut?(y/n)\n")).lower()
        if konfirmasi_akun == "y":
            query = "INSERT INTO pelanggan (nama_pelanggan, email_pelanggan, password_pelanggan) VALUES (%s, %s, %s);"
            cur.execute(query, (nama, email, password))
            conn.commit()
            print("Akun berhasil dibuat.")
            break
        elif konfirmasi_akun == "n":
            print("Akun tidak jadi dibuat.")
            break
        else :
            print("Pilihan tidak valid.")
            continue

def login():
    print("Login")
    print("=====")
    conn, cur = connectDB()

    global email_global
    email_global = input("Masukkan email: ").lower()
    password = str(input("Masukkan password: "))

    query = "SELECT * FROM pelanggan WHERE email_pelanggan = %s AND password_pelanggan = %s;"
    cur.execute(query, (email_global, password))
    pelanggan = cur.fetchone()

    if pelanggan:
        clear_screen()
        print("Login berhasil.")
        return "pelanggan", pelanggan
    
    query_admin = "SELECT * FROM admin WHERE email_admin = %s AND password_admin = %s;"
    cur.execute(query_admin, (email_global, password))
    admin = cur.fetchone()

    if admin:
        print("Login berhasil.\n")
        # email_dari_login = hasil_login[2]
        
        return "admin", admin
    else:
        print("Email atau password salah.\n")
        return None

def pagination_edit_katalog(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = total_halaman  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Menu", "Nama Menu", "Harga", "ID Jenis Menu", "Status Terhapus"]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")
def pagination_cek_katalog(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = total_halaman  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Menu", "Nama Menu", "Harga", "Jenis Menu"]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")

def pagination_hapus_katalog(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = total_halaman  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Menu", "Nama Menu", "Harga", "Jenis Menu"]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")


def kelola_katalog():
    print("Kelola Katalog")
    print("==============")
    conn, cur = connectDB()
    print("1. Tambah katalog")
    print("2. Edit katalog")
    print("3. Cek katalog")
    print("4. Hapus katalog")
    
    while True: 
        input_menu = str(input("\nMasukkan menu yang ingin diakses: "))
        if input_menu == "1":
            print("Tambah Katalog")
            print("==============")
            conn, cur = connectDB()

            nama_menu = input("Masukkan nama menu: ")
            harga = int(input("Masukkan harga menu: "))
            id_jenis_menu = int(input("Masukkan id jenis menu: "))
            query = "INSERT INTO menu (nama_menu, harga, id_jenis_menu) VALUES (%s, %s, %s);"
            cur.execute(query, (nama_menu, harga, id_jenis_menu))
            conn.commit()
            print("Data berhasil ditambahkan.")
            break
        elif input_menu == "2":
            print("Edit Katalog")
            print("==============")
            conn, cur = connectDB()

            query1 = "SELECT * FROM menu;"
            cur.execute(query1)
            menus = cur.fetchall()

            if menus:
                # headers = ["ID Menu", "Nama Menu", "Harga", "ID Jenis Menu", "Status Terhapus"]
                # print(tabulate(menus, headers=headers, tablefmt="grid"))
                pagination_edit_katalog(menus)
            id_menu = int(input("Masukkan id menu yang ingin diubah: "))

            query = "SELECT * FROM menu WHERE id_menu = %s;"
            cur.execute(query, (id_menu,))
            menu = cur.fetchone()
            while True:
                if menu:
                    print("Menu yang akan diubah")
                    print("=====================")
                    print("ID Menu:", menu[0])
                    print("Nama Menu:", menu[1])
                    print("Harga:", menu[2])
                    print("ID Jenis Menu:", menu[3])
                    nama_menu = input("Masukkan nama menu baru (jika tidak ingin diubah, tekan Enter): ")
                    harga = input("Masukkan harga baru (jika tidak ingin diubah, tekan Enter): ")
                    print("\nID Jenis Menu 1 : Kopi")
                    print("ID Jenis Menu 2 : Milk Based")
                    print("ID Jenis Menu 3 : Signature")
                    print("ID Jenis Menu 4 : Sprinkle")
                    id_jenis_menu = input("\nMasukkan ID Jenis Menu baru (jika tidak ingin diubah, tekan Enter): ")

                    if nama_menu:
                        query = "UPDATE menu SET nama_menu = %s WHERE id_menu = %s;"
                        cur.execute(query, (nama_menu, id_menu))

                    if harga:
                        query = "UPDATE menu SET harga = %s WHERE id_menu = %s;"
                        cur.execute(query, (harga, id_menu))

                    if id_jenis_menu:
                        query = "UPDATE menu SET id_jenis_menu = %s WHERE id_menu = %s;"
                        cur.execute(query, (id_jenis_menu, id_menu))

                    conn.commit()
                    print("Data berhasil diubah.")
                    break
                else:
                    print("Menu tidak ditemukan.")
                    continue
            break
        elif input_menu == "3":
            print("Cek Katalog")
            print("==============")
            conn, cur = connectDB()

            query = "SELECT * FROM menu;"
            q = '''SELECT menu.id_menu, menu.nama_menu, menu.harga, menu.id_jenis_menu ,jenis_menu.nama_jenis_menu
            FROM menu
            join jenis_menu 
            on menu.id_jenis_menu = jenis_menu.id_jenis_menu'''
            cur.execute(q)
            menus = cur.fetchall()

            if menus:
                # headers = ["ID Menu", "Nama Menu", "Harga", "ID Jenis Menu", "Jenis Menu"]
                # print(tabulate(menus, headers=headers, tablefmt="grid"))
                pagination_cek_katalog(menus)
            else:
                print("Tidak ada menu yang tersedia.")
            break
            
        elif input_menu == "4":
            print("Hapus Katalog")
            print("==============")
            conn, cur = connectDB()
            
            q = '''SELECT menu.id_menu, menu.nama_menu, menu.harga, menu.id_jenis_menu ,jenis_menu.nama_jenis_menu
            FROM menu
            join jenis_menu 
            on menu.id_jenis_menu = jenis_menu.id_jenis_menu'''
            cur.execute(q)
            menus = cur.fetchall()
            if menus:
                # headers = ["ID Menu", "Nama Menu", "Harga", "Jenis Menu"]
                # print(tabulate(menus, headers=headers, tablefmt="grid"))
                pagination_hapus_katalog(menus)
            id_menu = int(input("Masukkan id menu yang ingin dihapus: "))

            query = "SELECT * FROM menu WHERE id_menu = %s;"
            cur.execute(query, (id_menu,))
            menu = cur.fetchone()
            while True:
                if menu:
                    print("Menu yang akan dihapus")
                    print("=====================")
                    print("ID Menu:", menu[0])
                    print("Nama Menu:", menu[1])
                    print("Harga:", menu[2])
                    print("ID Jenis Menu:", menu[3])
                    break
                else:
                    print("Menu tidak ditemukan.")
                    continue

            konfirmasi = str(input("Apakah anda yakin ingin menghapus data berikut? [y/t]\n")).lower()
            if konfirmasi == "y":
                query = "DELETE FROM menu WHERE id_menu = %s;"
                cur.execute(query, (id_menu,))
                conn.commit()   
                print("Data berhasil dihapus.")
            else:
                print("Data tidak jadi dihapus.")
            break
        else:
            print("Inputan tidak valid.")
            continue

# kelola_katalog()

# email_atmin = email_global
def kelola_biodata_admin(email_atmin):
    print("Kelola Biodata Admin")
    print("=====================")
    conn, cur = connectDB()

    query = "SELECT * FROM admin;"
    cur.execute(query)
    admins = cur.fetchall()
    
    while True:
        # print("Dashboard Kelola Biodata Admin")
        # print("==============================")
        print("1. Cek Biodata Admin")
        print("2. Ubah Biodata Admin")
        pilihan_dashboard = str(input("\nMasukkan pilihan dashboard : "))
        if pilihan_dashboard == "1":
            print("Cek Biodata Admin")
            print("=================")
            query = "SELECT * FROM admin WHERE email_admin = %s;"
            cur.execute(query, (email_atmin,))
            admins = cur.fetchone()
            if admins:
                headers = ["ID Admin", "Nama Admin", "No Telp Admin", "Email Admin", "Password Admin"]
                print(tabulate([admins], headers=headers, tablefmt="simple"))
            break
        elif pilihan_dashboard == "2":
            print("Ubah Biodata Admin")
            print("==================")
            query = "SELECT * FROM admin WHERE email_admin = %s;"
            cur.execute(query, (email_atmin,))
            admins = cur.fetchone()
            if admins:
                headers = ["ID Admin", "Nama Admin", "No Telp Admin", "Email Admin", "Password Admin"]
                print(tabulate([admins], headers=headers, tablefmt="simple"))
                str(input("\nLanjutkan...\n"))
            nama_admin_baru = input("Masukkan nama baru (jika tidak ingin diubah, tekan Enter): ")
            no_telp_admin_baru = input("Masukkan no. telp baru (jika tidak ingin diubah, tekan Enter): ")
            email_admin_baru = input("Masukkan email baru (jika tidak ingin diubah, tekan Enter): ")
            password_admin_baru = input("Masukkan password baru (jika tidak ingin diubah, tekan Enter): ")

            if nama_admin_baru:
                query = "UPDATE admin SET nama_admin = %s WHERE email_admin = %s;"
                cur.execute(query, (nama_admin_baru, email_atmin))

            if no_telp_admin_baru:
                query = "UPDATE admin SET no_telp_admin = %s WHERE email_admin = %s;"
                cur.execute(query, (no_telp_admin_baru, email_atmin))

            if email_admin_baru:
                query = "UPDATE admin SET email_admin = %s WHERE email_admin = %s;"
                cur.execute(query, (email_admin_baru, email_atmin))
                email_atmin = email_admin_baru

            if password_admin_baru: 
                query = "UPDATE admin SET password_admin = %s WHERE email_admin = %s;"
                cur.execute(query, (password_admin_baru, email_atmin))

            conn.commit()
            print("Data berhasil diubah.")
            query = "SELECT * FROM admin WHERE email_admin = %s;"
            cur.execute(query, (email_atmin,))
            updated_admin = cur.fetchone()
            print("\nBiodata terbaru:")
            print(tabulate([updated_admin], headers=headers, tablefmt="simple"))
            break
        else:
            print("Menu tidak ditemukan.")
            continue

# login()
# hasil_login = login()
# email_dari_login = hasil_login[3]
# kelola_biodata_admin(email_dari_login)
# kelola_pesanan(email_dari_login)

def laporan_keuangan():
    print("Kelola Laporan Keuangan")
    print("=======================")
    conn, cur = connectDB()
    print("1. Cek Laporan Keuangan Harian")
    print("2. Cek Laporan Keuangan Bulanan")
    print("3. Cek Laporan Keuangan Tahunan")
    while True:
        input_menu = str(input("\nMasukkan menu yang ingin diakses: ")) 
        if input_menu == "1":
            print("Cek Laporan Keuangan Harian")
            print("============================")
            while True:
                hari = str(input("Masukkan tanggal (format: YYYY-MM-DD): "))    
                # bulan = "2025-06"  

                # query = "SELECT * FROM transaksi WHERE TO_CHAR(tanggal_transaksi, 'YYYY-MM') = %s;"
                query = """
                SELECT * FROM transaksi
                WHERE DATE_TRUNC('day', tanggal_transaksi) = DATE %s;
                """
                
                cur.execute(query, (hari,))
                transaksi = cur.fetchall()

                if transaksi:
                    headers = ["ID Transaksi", "ID Pelanggan", "Tanggal Transaksi", "Total Harga"]
                    print(tabulate(transaksi[-5:], headers=headers, tablefmt="simple", showindex=False))
                    break
                else:
                    print("Tidak ada transaksi pada tahun tersebut.")
                continue
            
            query_tampil = """
            SELECT SUM(total_harga) AS total_harga_bulanan
            FROM transaksi
            WHERE DATE_TRUNC('day', tanggal_transaksi) = DATE %s;
            """
            cur.execute(query_tampil, (hari,))
            total_harga_harian = cur.fetchone()

            if total_harga_harian and total_harga_harian[0]:
                print(f"==================\nPemasukan Harian: {total_harga_harian[0]}")
            else:
                print("Tidak ada transaksi pada tahun tersebut.")
            break
        elif input_menu == "2":
            print("Cek Laporan Keuangan Bulanan")
            print("============================")
            while True:
                bulan = str(input("Masukkan bulan (format: YYYY-MM): "))    
                # bulan = "2025-06"  
                awal_bulan = bulan + "-01"

                # query = "SELECT * FROM transaksi WHERE TO_CHAR(tanggal_transaksi, 'YYYY-MM') = %s;"
                query = """
                SELECT * FROM transaksi
                WHERE DATE_TRUNC('month', tanggal_transaksi) = DATE %s;
                """
                
                cur.execute(query, (awal_bulan,))
                transaksi = cur.fetchall()

                if transaksi:
                    headers = ["ID Transaksi", "ID Pelanggan", "Tanggal Transaksi", "Total Harga"]
                    print(tabulate(transaksi[-5:], headers=headers, tablefmt="simple", showindex=False))
                    break
                else:
                    print("Tidak ada transaksi pada bulan tersebut.")
                continue
            
            query_bulanan = """
            SELECT SUM(total_harga) AS total_harga_bulanan
            FROM transaksi
            WHERE DATE_TRUNC('month', tanggal_transaksi) = DATE %s;
            """
            cur.execute(query_bulanan, (awal_bulan,))
            total_harga_bulanan = cur.fetchone()

            if total_harga_bulanan and total_harga_bulanan[0]:
                print(f"==================\nPemasukan Bulanan: {total_harga_bulanan[0]}")
            else:
                print("Tidak ada transaksi pada bulan tersebut.")
            break
        elif input_menu == "3":
            print("Cek Laporan Keuangan Tahunan")
            print("============================")
            while True:
                tahun = str(input("Masukkan tahun (format: YYYY): "))    
                # bulan = "2025-06"  
                awal_tahun = tahun + "-01-01"

                # query = "SELECT * FROM transaksi WHERE TO_CHAR(tanggal_transaksi, 'YYYY-MM') = %s;"
                query = """
                SELECT * FROM transaksi
                WHERE DATE_TRUNC('year', tanggal_transaksi) = DATE %s;
                """
                
                cur.execute(query, (awal_tahun,))
                transaksi = cur.fetchall()

                if transaksi:
                    headers = ["ID Transaksi", "ID Pelanggan", "Tanggal Transaksi", "Total Harga"]
                    print(tabulate(transaksi[-5:], headers=headers, tablefmt="simple", showindex=False))
                    break
                else:
                    print("Tidak ada transaksi pada tahun tersebut.")
                continue
            
            query_tahunan = """
            SELECT SUM(total_harga) AS total_harga_bulanan
            FROM transaksi
            WHERE DATE_TRUNC('year', tanggal_transaksi) = DATE %s;
            """
            cur.execute(query_tahunan, (awal_tahun,))
            total_harga_tahunan = cur.fetchone()

            if total_harga_tahunan and total_harga_tahunan[0]:
                print(f"==================\nPemasukan Tahunan: {total_harga_tahunan[0]}")
            else:
                print("Tidak ada transaksi pada tahun tersebut.")
            break
        else:
            print("Inputan tidak valid.")
            continue
    conn.close()

def pagination_cek_pesanan(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = total_halaman  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Pesanan", "Tanggal Transaksi", "ID Pelanggan", "ID Meja", "Status"]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")

def pagination_ubah_status_pesanan(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = total_halaman  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Pesanan", "Tanggal Transaksi", "ID Pelanggan", "Nomor Meja", "Status Pesanan"]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")

def pagination_meja(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = 1  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Meja", "Nomor Meja", "Kapasitas", "Status Occupied"]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")


def kelola_pesanan(email_atmin):
    print("Kelola Pesanan")
    print("==============")
    conn, cur = connectDB()
    print("1. Cek Pesanan")
    print("2. Ubah Status Pesanan")
    print("3. Validasi Pembayaran")
    print("3. Ubah Status Meja")
    while True:
        input_menu = str(input("\nMasukkan menu yang ingin diakses: "))
        if input_menu == "1":
            # cek_pesanan()
            print("Cek Pesanan")
            print("===========")
            conn, cur = connectDB()
            query = "SELECT * FROM pesanan;"
            cur.execute(query)
            pesanan = cur.fetchall()
            if pesanan:
                # headers = ["ID Pesanan", "Tanggal Transaksi", "ID Pelanggan", "ID Meja", "Status"]
                # print(tabulate(pesanan, headers=headers, tablefmt="grid"))
                pagination_cek_pesanan(pesanan)
            else:
                print("Tidak ada pesanan.")

            input_id = str(input("\nMasukkan ID pesanan yang ingin dilihat: "))

            query2 = '''select
            menu.nama_menu, 
            detail_pesanan.jumlah, 
            pesanan.id_pesanan,
            pelanggan.nama_pelanggan
            from detail_pesanan
            join menu on menu.id_menu = detail_pesanan.id_menu
            join pesanan on detail_pesanan.id_pesanan = pesanan.id_pesanan
            join pelanggan on pesanan.id_pelanggan = pelanggan.id_pelanggan
            where pesanan.id_pesanan = %s'''
            cur.execute(query2, (input_id,))
            hasil = cur.fetchall()
            if pesanan:
                headers = ["Nama Menu", "Jumlah", "ID Pesanan", "Pelanggan"]
                print(tabulate(hasil, headers=headers, tablefmt="grid"))
                # pagination_cek_detail_pesanan(hasil)
            else:
                print("Tidak ada pesanan.")
            break
        elif input_menu == "2":
            # ubah_status_pesanan()
            print("Ubah Status Pesanan")
            print("===================")
            query = "SELECT * FROM pesanan;"
            cur.execute(query)
            pesanan = cur.fetchall()
            
            while True:
                if pesanan:
                    # headers = ["ID Pesanan", "Tanggal Transaksi", "ID Pelanggan", "Nomor Meja", "Status Pesanan"]
                    # print(tabulate(pesanan, headers=headers, tablefmt="grid"))
                    pagination_ubah_status_pesanan(pesanan)
                    break
                else:
                    print("Tidak ada pesanan.")
                    continue
            while True:
                input_id = str(input("\nMasukkan ID pesanan yang ingin diubah statusnya: "))
                query = "SELECT * FROM pesanan WHERE id_pesanan = %s;"
                cur.execute(query, (input_id,))
                pesanan = cur.fetchone()
                if pesanan:
                    headers = ["ID Pesanan", "Tanggal Transaksi", "ID Pelanggan", "Nomor Meja", "Status Pesanan"]
                    print(tabulate([pesanan], headers=headers, tablefmt="grid"))
                    while True:
                        print("Masukkan status baru!")
                        print("1. In queue")
                        print("2. In process")
                        print("3. Finished")
                        status_baru = str(input())
                        if status_baru == "1":
                            status_baru = "in queue"
                            break
                        elif status_baru == "2":
                            status_baru = "in process"
                            break
                        elif status_baru == "3":
                            status_baru = "finish"
                            break
                        else:
                            print("Inputan tidak valid.")
                            continue
                    query = "UPDATE pesanan SET status_pesanan = %s WHERE id_pesanan = %s;"
                    cur.execute(query, (status_baru, input_id))
                    conn.commit()
                    print("Status pesanan berhasil diubah.")
                    break
                else :
                    print("Pesanan tidak ditemukan.")
                    continue

            break
        elif input_menu == "3":
            # validasi_pembayaran()
            print("Validasi Pembayaran")
            print("===================")
            query = "SELECT * FROM pesanan;"
            cur.execute(query)
            pesanan = cur.fetchall()

            while True:
                if pesanan:
                    pagination_cek_pesanan(pesanan) 
                    input_id = str(input("\nMasukkan ID transaksi yang ingin divalidasi : "))
                    query = "SELECT * FROM transaksi WHERE id_transaksi = %s;"
                    cur.execute(query, (input_id,))
                    transaksi = cur.fetchone()
                    if transaksi:
                        headers = ["ID Transaksi", "ID Pesanan", "ID Metode Pembayaran", "ID Admin", "Tanggal Transaksi", "Total Harga", "Valid"]
                        print(tabulate([transaksi], headers=headers, tablefmt="grid"))
                    break
                else:
                    print("Tidak ada pesanan.")
                    continue
            query_admin = "SELECT id_admin FROM admin WHERE email_admin = %s;"
            cur.execute(query_admin, (email_atmin,))
            admin_result = cur.fetchone()

            if admin_result:
                id_admin = admin_result[0]
                validasi_baru = True
                input_id = input("Masukkan ID transaksi yang ingin divalidasi: ")

                # Update validity dan id_admin ke tabel transaksi
                query_update = """
                    UPDATE transaksi 
                    SET validity = %s, id_admin = %s 
                    WHERE id_transaksi = %s;
                """
                cur.execute(query_update, (validasi_baru, id_admin, input_id))
                conn.commit()
                print("Transaksi berhasil divalidasi.")
            else:
                print("Admin tidak ditemukan.")
            break
        elif input_menu == "4":
            print("Kelola Meja")
            print("=====================")

            while True:
                print("1. Lihat Semua Meja")
                print("2. Ubah Status Meja (Kosong/Terisi)")
                print("3. Reset Semua Meja (Set jadi Kosong)")
                print("0. Kembali")

                query = "SELECT * FROM meja ORDER BY id_meja;"
                cur.execute(query)
                meja = cur.fetchall()
                pilihan = input("Masukkan pilihan: ")

                if pilihan == "1":
                    if meja:
                        # headers = ["ID Meja", "Nomor Meja", "Kapasitas", "Status Occupied"]
                        # print(tabulate(hasil, headers=headers, tablefmt="grid"))
                        pagination_meja(meja)
                    else:
                        print("Tidak ada data meja.")
                
                elif pilihan == "2":
                    pagination_meja(meja)
                    id_meja = input("Masukkan ID Meja yang ingin diubah: ")
                    query = "SELECT * FROM meja WHERE id_meja = %s;"
                    cur.execute(query, (id_meja,))
                    meja = cur.fetchone()
                    while True:
                        if meja:
                            while True:
                                status_baru = input("Set status occupied ke \n1. True\n2. False\n").lower()
                                if status_baru == "1":
                                    status_baru = True
                                    query_update = "UPDATE meja SET status_occupied = %s WHERE id_meja = %s;"
                                    cur.execute(query_update, (status_baru, id_meja))
                                    conn.commit()
                                    print(f"\nStatus meja ID {id_meja} berhasil diperbarui.")
                                    break
                                elif status_baru == "2":
                                    status_baru = False
                                    query_update = "UPDATE meja SET status_occupied = %s WHERE id_meja = %s;"
                                    cur.execute(query_update, (status_baru, id_meja))
                                    conn.commit()
                                    print(f"\nStatus meja ID {id_meja} berhasil diperbarui.")
                                    break
                                else:
                                    print("\nInput tidak valid.")
                                    continue
                            break
                        else:
                            print("Meja tidak ditemukan.")
                            continue
                    break
                elif pilihan == "3":
                    confirm = input("Yakin ingin reset semua meja ke kosong? (y/n): ").lower()
                    if confirm == "y":
                        query_reset = "UPDATE meja SET status_occupied = FALSE;"
                        cur.execute(query_reset)
                        conn.commit()
                        print("Semua meja berhasil direset ke status kosong.")
                
                elif pilihan == "0":
                    print("Kembali ke menu utama.")
                    break
                
                else:
                    print("Pilihan tidak dikenali. Coba lagi.")
                    break
            break
        else:
            print("Inputan tidak valid.")
            continue


def kelola_biodata_pelanggan(email_pelanggan):
    print("Kelola Biodata Pelanggan")
    print("=====================")
    conn, cur = connectDB()
    
    while True:
        print("Dashboard Kelola Biodata Pelanggan")
        print("==============================")
        print("1. Cek Biodata Pelanggan")
        print("2. Ubah Biodata Pelanggan")
        pilihan_dashboard = str(input("\nMasukkan pilihan dashboard : "))
        if pilihan_dashboard == "1":
            # print(email_pelanggan)
            print("Cek Biodata Pelanggan")
            print("=================")
            query = "SELECT * FROM pelanggan WHERE email_pelanggan = %s;"
            cur.execute(query, (email_pelanggan,))
            pelanggan = cur.fetchone()
            if pelanggan:
                headers = ["ID Pelanggan", "Nama Pelanggan", "Email Pelanggan", "Password Pelanggan"]
                print(tabulate([pelanggan], headers=headers, tablefmt="simple"))
                return pelanggan
            else :
                print("Pelanggan tidak ditemukan.")
            break
        elif pilihan_dashboard == "2":
            print("Ubah Biodata Pelanggan")
            print("==================")
            query = "SELECT * FROM pelanggan WHERE email_pelanggan = %s;"
            cur.execute(query, (email_pelanggan,))
            pelanggan = cur.fetchone()
            if pelanggan:
                headers = ["ID Pelanggan", "Nama Pelanggan", "Email Pelanggan", "Password Pelanggan"]
                print(tabulate([pelanggan], headers=headers, tablefmt="simple"))
                str(input("\nLanjutkan...\n"))
            nama_pelanggan_baru = input("Masukkan nama baru (jika tidak ingin diubah, tekan Enter): ")
            email_pelanggan_baru = input("Masukkan email baru (jika tidak ingin diubah, tekan Enter): ")
            password_pelanggan_baru = input("Masukkan password baru (jika tidak ingin diubah, tekan Enter): ")

            if nama_pelanggan_baru:
                query = "UPDATE pelanggan SET nama_pelanggan = %s WHERE email_pelanggan = %s;"
                cur.execute(query, (nama_pelanggan_baru, email_pelanggan))

            if email_pelanggan_baru:
                query = "UPDATE pelanggan SET email_pelanggan = %s WHERE email_pelanggan = %s;"
                cur.execute(query, (email_pelanggan_baru, email_pelanggan))
                email_pelanggan = email_pelanggan_baru

            if password_pelanggan_baru: 
                query = "UPDATE pelanggan SET password_pelanggan = %s WHERE email_pelanggan = %s;"
                cur.execute(query, (password_pelanggan_baru, email_pelanggan))

            conn.commit()
            print("Data berhasil diubah.")
            query = "SELECT * FROM pelanggan WHERE email_pelanggan = %s;"
            cur.execute(query, (email_pelanggan,))
            updated_pelanggan = cur.fetchone()
            print("\nBiodata terbaru:")
            print(tabulate([updated_pelanggan], headers=headers, tablefmt="simple"))
            break
        else:
            print("Menu tidak ditemukan.")
            continue
        cur.close()
        conn.close()


#admin
# hasil_login = login()
# email_dari_login = hasil_login[3]
# kelola_biodata_admin(email_dari_login)

# user
# hasil_login = login()
# email_dari_login = hasil_login[2]
# cek_riwayat_pemesanan(email_dari_login)

def pagination_menu(data, jumlah_per_halaman=5):
    total_data = len(data)
    total_halaman = (total_data + jumlah_per_halaman - 1) // jumlah_per_halaman
    halaman = total_halaman  # mulai dari halaman terakhir

    while True:
        awal = (halaman - 1) * jumlah_per_halaman
        akhir = awal + jumlah_per_halaman
        data_di_halaman = data[awal:akhir]
    
        headers = ["ID Menu", "Nama Menu", "Harga", "Jenis Menu", ]
        print(tabulate(data_di_halaman, headers=headers, tablefmt="grid"))
        print(f"Halaman {halaman} dari {total_halaman}")

        pilihan = input("\n[P]rev, [N]ext, [Q]uit: ").strip().lower()

        if pilihan == 'n' and halaman < total_halaman:
            halaman += 1
        elif pilihan == 'p' and halaman > 1:
            halaman -= 1
        elif pilihan == 'q':
            print("Keluar dari tampilan.")
            break
        else:
            print("Input tidak valid atau sudah di akhir/beginning.")




            # atau bisa pakai time.sleep(5) untuk cek otomatis setiap 5 detik tanpa input


def pemesanan(email_pelanggan):
    print("Pemesanan")
    print("=========")
    conn, cur = connectDB()
    query = "SELECT * FROM menu;"
    cur.execute(query)
    menu = cur.fetchall()

    while True:
        print("Apakah pelanggan ingin membeli untuk dine in atau take away?")
        print("1. Dine in")
        print("2. Take away")
        input_keterangan = str(input())
        if input_keterangan == "1":
            input_kapasitas = str(input("Pelanggan terdiri dari berapa orang? (Masukkan angka) "))

            input_kapasitas = int(input_kapasitas)

            query_meja = "SELECT * FROM meja WHERE kapasitas >= %s AND status_occupied = FALSE ORDER BY kapasitas ASC;"
            cur.execute(query_meja, (input_kapasitas,))
            meja = cur.fetchall()
            if meja:
                headers = ["ID Meja", "Nomor Meja", "Kapasitas Meja", "Status Meja"]
                print(tabulate(meja, headers=headers, tablefmt="grid"))

                meja_terpilih = meja[0]
                id_meja = meja_terpilih[0]
                nomor_meja = meja_terpilih[1]
                input(f"Anda akan menempati meja : {nomor_meja}")

                status_baru = True
                query_update = "UPDATE meja SET status_occupied = %s WHERE id_meja = %s;"
                cur.execute(query_update, (status_baru, id_meja))
                conn.commit()
                break
            else:
                print("Maaf, meja yang tersedia tidak memenuhi kapasitas pelanggan.")
                print("Silahkan kontak staff kami untuk memesan meja yang sesuai.")
                break
        elif input_keterangan == "2":
            id_meja = None
            break
        else :
            print("Input tidak valid.")
            continue
    status_pesanan = "in queue"


    query = "SELECT * FROM pelanggan WHERE email_pelanggan = %s;"
    cur.execute(query, (email_pelanggan,))
    pelanggan = cur.fetchone()

    id_pelanggan = pelanggan[0]
    query = "INSERT INTO pesanan (id_pelanggan, id_meja, status_pesanan) VALUES (%s, %s, %s) RETURNING id_pesanan;"
    cur.execute(query, (id_pelanggan, id_meja, status_pesanan))
    id_pesanan = cur.fetchone()[0]
    conn.commit()

    keranjang = []

    while True:
        query = '''select menu.id_menu, menu.nama_menu, menu.harga, jenis_menu.nama_jenis_menu
from menu
join jenis_menu on menu.id_jenis_menu = jenis_menu.id_jenis_menu;'''
        cur.execute(query)
        menus = cur.fetchall()

        pagination_menu(menus)   
        input_id = str(input("\nMasukkan ID menu yang ingin dipesan: "))
        query = "SELECT * FROM menu WHERE id_menu = %s;"
        cur.execute(query, (input_id,))
        selected_menu = cur.fetchone()

        if menu:
            print("Menu yang akan dipesan")
            print("=====================")
            print("ID Menu:", selected_menu[0])
            print("Nama Menu:", selected_menu[1])
            print("Harga:", selected_menu[2])

        else:
            print("Menu tidak ditemukan.")
            continue

        while True:
            input_jumlah = str(input("Masukkan jumlah pesanan: "))
            if input_jumlah.isdigit():
                input_jumlah = int(input_jumlah)
                break
            else:
                print("Inputan tidak valid.")
                continue
        
        id_menu = selected_menu[0]
        # id_menu = menu[0]
        # query = "INSERT INTO pesanan (tanggal_transaksi, id_pelanggan, id_meja, status_pesanan) VALUES (CURRENT_DATE, %s, %s, 'in queue') RETURNING id_pesanan;"
        # cur.execute(query, (email_pelanggan, input_jumlah))
        # input_jumlah = int(input("Masukkan jumlah pesanan: "))
        keranjang.append({"id_menu": id_menu, "jumlah": input_jumlah})
        input_tambahan_menu = str(input("\nApakah anda ingin memesan menu yang lain? [y/t]"))
        if input_tambahan_menu == "y":
            continue
        elif input_tambahan_menu == "t":
            break

        


    for item in keranjang:
        query = "INSERT INTO detail_pesanan (id_pesanan, id_menu, jumlah) VALUES (%s ,%s, %s);"
        # cur.execute(query, (id_pesanan, id_menu, input_jumlah))
        cur.execute(query, (id_pesanan, item["id_menu"], item["jumlah"]))
    conn.commit()
    # print("Pesanan berhasil ditambahkan. Enter untuk lanjut.")

    print("Konfirmasi Pesanan")
    print("=====================")
    # query_lagi = "SELECT * FROM detail_pesanan WHERE id_pesanan = %s;"
    query_lagi = '''select detail_pesanan.id_pesanan, menu.nama_menu, detail_pesanan.jumlah, jenis_menu.nama_jenis_menu
from detail_pesanan
join menu on detail_pesanan.id_menu = menu.id_menu
join jenis_menu on menu.id_jenis_menu = jenis_menu.id_jenis_menu
where id_pesanan = %s'''

    cur.execute(query_lagi, (id_pesanan,))
    pesanan = cur.fetchall()

    headers = headers = ["ID Pesanan", "Nama Menu", "Jumlah", "Jenis Menu"]
    print(tabulate(pesanan, headers=headers, tablefmt="simple"))            

    input("Pesanan berhasil dikonfirmasi. Melanjutkan ke pembayaran...")

    print("Pembayaran")
    print("=========")
    query_total = """
SELECT SUM(detail_pesanan.jumlah * menu.harga) as total_harga
FROM detail_pesanan
JOIN menu ON detail_pesanan.id_menu = menu.id_menu
WHERE detail_pesanan.id_pesanan = %s;
"""

    cur.execute(query_total, (id_pesanan,))
    total_harga = cur.fetchone()[0]

    print("Total Harga:", total_harga)
    print("Metode Pembayaran\n1. Cash\n2. QRIS")
    input_pembayaran = str(input("Masukkan metode pembayaran: "))
    if input_pembayaran == "1":
        print("Mohon tunggu hingga staff kami mengantarkan billing anda.")
    elif input_pembayaran == "2":
        print("QRIS Tampil")
        str(input("Mohon tunggu hingga staff memvalidasi pembayaran anda."))

    id_admin = None
    validity = False
    query = '''INSERT INTO transaksi 
    (id_pesanan, id_metode_pembayaran, id_admin, total_harga,  validity) 
    VALUES (%s ,%s, %s, %s, %s)
    RETURNING id_transaksi;'''
    cur.execute(query, (id_pesanan, input_pembayaran, id_admin, total_harga, validity))

    id_transaksi = cur.fetchone()[0]
    conn.commit()


    while True:
        query = "SELECT validity FROM transaksi WHERE id_transaksi = %s;"
        cur.execute(query, (id_transaksi,))
        result = cur.fetchone()
        if result and result[0] == True:
            print("Pembayaran sudah tervalidasi oleh admin. Anda bisa lanjut.")
            break
        else:
            input("Pembayaran belum tervalidasi. Tekan Enter untuk cek ulang...")
            time.sleep(5)
    print("Status Pesanan")
    print("==============")
    str(input("In Queue - Dalam Antrian.\nTekan Enter untuk keluar."))
    cur.close()
    conn.close()
    exit()

# user
# hasil_login = login()
# email_dari_login = hasil_login[2]
# cek_riwayat_pemesanan(email_dari_login)

def cek_riwayat_pemesanan(email_pelanggan):
    conn, cur = connectDB()

    # Ambil id_pelanggan berdasarkan email
    query_pelanggan = "SELECT id_pelanggan FROM pelanggan WHERE email_pelanggan = %s;"
    cur.execute(query_pelanggan, (email_pelanggan,))
    result = cur.fetchone()

    if not result:
        print("Pelanggan tidak ditemukan.")
        return

    id_pelanggan = result[0]

    # Ambil riwayat pesanan berdasarkan id_pelanggan
    query_riwayat = "SELECT * FROM pesanan WHERE id_pelanggan = %s ORDER BY tanggal_transaksi DESC;"
    cur.execute(query_riwayat, (id_pelanggan,))
    riwayat = cur.fetchall()

    if not riwayat:
        print("Belum ada riwayat pemesanan.")
    else:
        headers = ["ID Pesanan", "Tanggal", "ID Pelanggan", "ID Meja", "Status"]
        print("Riwayat Pemesanan:")
        print(tabulate(riwayat, headers=headers, tablefmt="grid"))


def cek_pesanan_aktif(email_pelanggan):
    conn, cur = connectDB()

    # Ambil id_pelanggan dari email
    query_pelanggan = "SELECT id_pelanggan FROM pelanggan WHERE email_pelanggan = %s;"
    cur.execute(query_pelanggan, (email_pelanggan,))
    result = cur.fetchone()

    if not result:
        print("Pelanggan tidak ditemukan.")
        return

    id_pelanggan = result[0]

    # Ambil pesanan dengan status 'in queue' atau 'in process'
    query_aktif = """
    SELECT * FROM pesanan 
    WHERE id_pelanggan = %s 
    AND status_pesanan IN ('in queue', 'in process')
    ORDER BY tanggal_transaksi DESC;
    """
    cur.execute(query_aktif, (id_pelanggan,))
    aktif = cur.fetchall()

    if not aktif:
        print("Tidak ada pesanan aktif saat ini.")
    else:
        headers = ["ID Pesanan", "Tanggal", "ID Pelanggan", "ID Meja",  "Status"]
        print("Pesanan Aktif:")
        print(tabulate(aktif, headers=headers, tablefmt="simple"))

    cur.close()
    conn.close()


# cek_pesanan_aktif("cintalauraa@gmail.com")

#admin
# hasil_login = login()
# email_dari_login = hasil_login[3]
# kelola_biodata_admin(email_dari_login)

# user
# hasil_login = login()
# email_dari_login = hasil_login[2]
# cek_riwayat_pemesanan(email_dari_login)

def main_geda_gedi():
    conn, cur = connectDB()
    while True:
        font_keren()
        print("==================================")
        print("Selamat datang di Aplikasi Rekopi!")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        pilihan = input("Masukkan pilihan: ")

        if pilihan == "1":
            clear_screen()
            user_type, user_data = login()
            if user_data:
                if user_type == "admin":
                    email_atmin = user_data[3]
                    while True:
                        print("\nAdmin Dashboard")
                        print("===============")
                        print("1. Kelola Katalog")
                        print("2. Kelola Laporan Keuangan")
                        print("3. Kelola Pesanan dan Pelanggan")
                        print("4. Kelola Biodata Admin")
                        print("5. Logout")
                        admin_choice = input("Masukkan pilihan: ")

                        if admin_choice == "1":
                            kelola_katalog()
                        elif admin_choice == "2":
                            laporan_keuangan()
                        elif admin_choice == "3":
                            kelola_pesanan(email_atmin)
                        elif admin_choice == "4":
                            kelola_biodata_admin(email_atmin)
                        elif admin_choice == "5":
                            print("Anda telah logout dari akun Admin.")
                            break
                        else:
                            print("Pilihan tidak valid.")

                elif user_type == "pelanggan":
                    email_pelanggan = user_data[2]
                    while True:
                        print("\nCustomer Dashboard")
                        print("==================")
                        print("1. Kelola Biodata")
                        print("2. Pemesanan")
                        print("3. Riwayat Pemesanan")
                        print("4. Cek Pesanan Aktif")
                        print("5. Logout")
                        customer_choice = input("Masukkan pilihan: ")

                        if customer_choice == "1":
                            kelola_biodata_pelanggan(email_pelanggan)
                        elif customer_choice == "2":
                            pemesanan(email_pelanggan)
                        elif customer_choice == "3":
                            cek_riwayat_pemesanan(email_pelanggan)
                        elif customer_choice == "4":
                            cek_pesanan_aktif(email_pelanggan)
                        elif customer_choice == "5":
                            print("Anda telah logout dari akun Pelanggan.")
                            break
                        else:
                            print("Pilihan tidak valid.")
            else:
                print("Login gagal. Kembali ke menu utama.")

        elif pilihan == "2":
            register()
        elif pilihan == "3":
            print("Terima kasih telah menggunakan Aplikasi Rekopi!")
            cur.close()
            conn.close()
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


main_geda_gedi()