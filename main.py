saldo = 0

def tambah_pemasukan():
    global saldo
    try:
        jumlah = float(input("Masukkan jumlah pemasukan: "))
        if jumlah > 0:
            saldo += jumlah
            print(f"Pemasukan {jumlah} berhasil ditambahkan.")
        else:
            print("Jumlah harus positif.")
    except ValueError:
        print("Input tidak valid.")

def tambah_pengeluaran():
    global saldo
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran: "))
        if jumlah > 0:
            if saldo >= jumlah:
                saldo -= jumlah
                print(f"Pengeluaran {jumlah} berhasil dikurangkan.")
            else:
                print("Saldo tidak cukup.")
        else:
            print("Jumlah harus positif.")
    except ValueError:
        print("Input tidak valid.")

def lihat_saldo():
    print(f"Saldo saat ini: {saldo}")

def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")
