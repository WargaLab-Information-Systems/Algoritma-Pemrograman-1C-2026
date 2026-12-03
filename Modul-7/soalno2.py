playlist = {}
while True:
    print("\nmenu playlist musik")
    print("1. buat playlist")
    print("2. tambah lagu")
    print("3. tampilkan playlist")
    print("4. cari lagu")
    print("5. hapus lagu")
    print("6. hapus playlist")
    print("7. keluar")

    pilihan = input("pilih menu: ")

    if pilihan == "1":
        nama = input("nama playlist: ")
        playlist[nama] = {}
        print("playlist berhasil dibuat")

    elif pilihan == "2":
        nama = input("nama playlist:")

        try:
            judul = input("judul lagu:")
            penyanyi = input("nama penyanyi: ")
            playlist[nama][judul] = penyanyi
            print("lagu ditambahkan")
        except KeyError:
            print("playlist tidak ditemukan")

    elif pilihan == "3":
        for nama, lagu in playlist.items():
            print("\nplaylist:", nama)
            for judul, penyanyi in lagu.items():
                print(judul, "-", penyanyi)

    elif pilihan == "4":
        judul = input("judul lagu yang dicari: ")
        ditemukan = False

        for nama, lagu in playlist.items():
            try:
                print("Playlist:", nama)
                print("Penyanyi:", lagu[judul])
                ditemukan = True
            except KeyError:
                pass

        if ditemukan == False:
            print("lagu tidak ditemukan")

    elif pilihan == "5":
        nama = input("nama playlist: ")

        try:
            judul = input("judul lagu: ")
            del playlist[nama][judul]
            print("lagu berhasil dihapus")
        except KeyError:
            print("playlist atau lagu tidak ditemukan")

    elif pilihan == "6":
        nama = input("Nama playlist: ")

        try:
            del playlist[nama]
            print("playlist berhasil dihapus")
        except KeyError:
            print("playlist tidak ditemukan")

    elif pilihan == "7":
        print("program selesai")
        break

    else:
        print("tidak tersedia")
