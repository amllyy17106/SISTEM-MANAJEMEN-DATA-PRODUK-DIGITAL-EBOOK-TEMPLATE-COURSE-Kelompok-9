# Sistem Manajemen Data Produk Digital
produk = []  # [kode_produk, nama_produk, tipe, harga, rating]
transaksi = []  # [id_transaksi, kode_produk, nama_pembeli, tanggal, metode_bayar]

def validasi_kode_produk(kode):
    for p in produk:
        if p[0] == kode:
            return True
    return False

def menu_crud_produk():
    while True:
        print("\nCRUD Produk:")
        print("1. Create Produk")
        print("2. Read Produk")
        print("3. Update Produk")
        print("4. Delete Produk")
        print("5. Kembali")
        pilihan = input("Pilih: ")
        if pilihan == "1":
            kode = input("Kode Produk: ")
            if any(p[0] == kode for p in produk):
                print("Kode produk sudah ada.")
            else:
                nama = input("Nama Produk: ")
                tipe = input("Tipe (ebook/template/course): ")
                harga = float(input("Harga: "))
                rating = float(input("Rating (0-5): "))
                produk.append([kode, nama, tipe, harga, rating])
                print("Produk berhasil ditambahkan.")
        elif pilihan == "2":
            for p in produk:
                print(p)
        elif pilihan == "3":
            kode = input("Kode Produk untuk update: ")
            for p in produk:
                if p[0] == kode:
                    p[1] = input("Nama baru: ")
                    p[2] = input("Tipe baru: ")
                    p[3] = float(input("Harga baru: "))
                    p[4] = float(input("Rating baru: "))
                    print("Produk berhasil diupdate.")
                    break
            else:
                print("Produk tidak ditemukan.")
        elif pilihan == "4":
            kode = input("Kode Produk untuk delete: ")
            for i, p in enumerate(produk):
                if p[0] == kode:
                    del produk[i]
                    print("Produk berhasil dihapus.")
                    break
            else:
                print("Produk tidak ditemukan.")
        elif pilihan == "5":
            break

def menu_crud_transaksi():
    while True:
        print("\nCRUD Transaksi:")
        print("1. Create Transaksi")
        print("2. Read Transaksi")
        print("3. Update Transaksi")
        print("4. Delete Transaksi")
        print("5. Kembali")
        pilihan = input("Pilih: ")
        if pilihan == "1":
            id_t = input("ID Transaksi: ")
            kode = input("Kode Produk: ")
            if not validasi_kode_produk(kode):
                print("Kode produk tidak valid.")
            else:
                nama = input("Nama Pembeli: ")
                tanggal = input("Tanggal: ")
                metode = input("Metode Bayar: ")
                transaksi.append([id_t, kode, nama, tanggal, metode])
                print("Transaksi berhasil ditambahkan.")
        elif pilihan == "2":
            for t in transaksi:
                print(t)
        elif pilihan == "3":
            id_t = input("ID Transaksi untuk update: ")
            for t in transaksi:
                if t[0] == id_t:
                    kode = input("Kode Produk baru: ")
                    if not validasi_kode_produk(kode):
                        print("Kode produk tidak valid.")
                        break
                    t[1] = kode
                    t[2] = input("Nama Pembeli baru: ")
                    t[3] = input("Tanggal baru: ")
                    t[4] = input("Metode Bayar baru: ")
                    print("Transaksi berhasil diupdate.")
                    break
            else:
                print("Transaksi tidak ditemukan.")
        elif pilihan == "4":
            id_t = input("ID Transaksi untuk delete: ")
            for i, t in enumerate(transaksi):
                if t[0] == id_t:
                    del transaksi[i]
                    print("Transaksi berhasil dihapus.")
                    break
            else:
                print("Transaksi tidak ditemukan.")
        elif pilihan == "5":
            break

def sorting_produk():
    print("\nSorting Produk:")
    print("1. Berdasarkan Harga")
    print("2. Berdasarkan Rating")
    pilihan = input("Pilih: ")
    if pilihan == "1":
        sorted_produk = sorted(produk, key=lambda x: x[3])
    elif pilihan == "2":
        sorted_produk = sorted(produk, key=lambda x: x[4], reverse=True)
    else:
        print("Pilihan tidak valid.")
        return
    for p in sorted_produk:
        print(p)

def searching_produk():
    print("\nSearching Produk:")
    print("1. Berdasarkan Nama Produk")
    print("2. Berdasarkan Tipe")
    pilihan = input("Pilih: ")
    query = input("Masukkan query: ").lower()
    results = []
    if pilihan == "1":
        results = [p for p in produk if query in p[1].lower()]
    elif pilihan == "2":
        results = [p for p in produk if query in p[2].lower()]
    else:
        print("Pilihan tidak valid.")
        return
    for r in results:
        print(r)
    if not results:
        print("Tidak ditemukan.")

def laporan():
    print("\nLaporan:")
    # Produk dengan penjualan terbanyak
    penjualan = {}
    for t in transaksi:
        kode = t[1]
        penjualan[kode] = penjualan.get(kode, 0) + 1
    if penjualan:
        max_kode = max(penjualan, key=penjualan.get)
        print(f"Produk dengan penjualan terbanyak: {max_kode} ({penjualan[max_kode]} penjualan)")
    else:
        print("Tidak ada transaksi.")
    
    # Pendapatan per tipe produk
    pendapatan = {"ebook": 0, "template": 0, "course": 0}
    for t in transaksi:
        kode = t[1]
        for p in produk:
            if p[0] == kode:
                pendapatan[p[2]] += p[3]
                break
    for tipe, total in pendapatan.items():
        print(f"Pendapatan {tipe}: {total}")

# Menu Utama
while True:
    print("\nMenu Utama:")
    print("1. CRUD Produk")
    print("2. CRUD Transaksi")
    print("3. Sorting Produk")
    print("4. Searching Produk")
    print("5. Laporan")
    print("6. Keluar")
    pilihan = input("Pilih: ")
    if pilihan == "1":
        menu_crud_produk()
    elif pilihan == "2":
        menu_crud_transaksi()
    elif pilihan == "3":
        sorting_produk()
    elif pilihan == "4":
        searching_produk()
    elif pilihan == "5":
        laporan()
    elif pilihan == "6":
        break
    else:
        print("Pilihan tidak valid.")
