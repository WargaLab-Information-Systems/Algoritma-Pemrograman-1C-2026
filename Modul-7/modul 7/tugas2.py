musik = {}

while True:
    print("1. Buat playlist")
    print("2. Tambah lagu")
    print("3. Lihat playlist")
    print("4. Cari lagu")
    print("5. Hapus lagu")
    print("6. Hapus playlist")
    print("7. Keluar")

    menu = input("Pilih: ")

    if menu == "1":
        nama = input("Nama playlist: ")
        musik[nama] = {}
        print("Playlist dibuat")

    elif menu == "2":
        nama = input("Nama playlist: ")
        if nama in musik:
            lagu = input("Judul lagu: ")
            penyanyi = input("Penyanyi: ")
            musik[nama][lagu] = penyanyi
            print("Lagu ditambahkan")
        else:
            print("Playlist tidak ada")

    elif menu == "3":
        for x in musik:
            print("\nPlaylist:", x)
            for lagu in musik[x]:
                print(lagu, "-", musik[x][lagu])

    elif menu == "4":
        cari = input("Cari judul lagu: ")
        ada = False
        for x in musik:
            if cari in musik[x]:
                print("Lagu ada di playlist", x)
                ada = True
        if ada == False:
            print("Lagu tidak ditemukan")

    elif menu == "5":
        nama = input("Nama playlist: ")
        if nama in musik:
            lagu = input("Judul lagu: ")
            if lagu in musik[nama]:
                del musik[nama][lagu]
                print("Lagu dihapus")
            else:
                print("Lagu tidak ada")
        else:
            print("Playlist tidak ada")

    elif menu == "6":
        nama = input("Nama playlist: ")
        if nama in musik:
            del musik[nama]
            print("Playlist dihapus")
        else:
            print("Playlist tidak ada")

    elif menu == "7":
        break

    else:
        print("Menu salah")