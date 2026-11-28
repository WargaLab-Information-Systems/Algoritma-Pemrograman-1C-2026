playlist_musik = {}

while True:
    print("\n PLAYLIST MUSIK")
    print("1. Buat Playlist")
    print("2. Tambah Lagu")
    print("3. Tampilkan Playlist")
    print("4. Cari Lagu")
    print("5. Hapus Lagu")
    print("6. Hapus Playlist")
    print("7. Keluar")
    
    pilihan = input("Pilih menu (1-7): ")
    
    if pilihan == "1":
        nama = input("Nama playlist baru: ")
        playlist_musik[nama] = {}
        print("Playlist dibuat.")
        
    elif pilihan == "2":
        nama = input("Nama playlist: ")
        try:
            judul = input("Judul lagu: ")
            penyanyi = input("Penyanyi: ")
            playlist_musik[nama][judul] = penyanyi
            print("Lagu ditambahkan.")
        except KeyError:
            print("Playlist tidak ditemukan.")
            
    elif pilihan == "3":
        if not playlist_musik:
            print("Belum ada playlist.")
        else:
            for nama, lagu in playlist_musik.items():
                print(f"\nPlaylist: {nama}")
                for judul, penyanyi in lagu.items():
                    print(f"  - {judul} oleh {penyanyi}")
                    
    elif pilihan == "4":
        cari = input("Cari judul lagu: ")
        ditemukan = False
        for nama, lagu in playlist_musik.items():
            if cari in lagu:
                print(f"Ditemukan di '{nama}' oleh {lagu[cari]}")
                ditemukan = True
        if not ditemukan:
            print("Lagu tidak ditemukan.")
            
    elif pilihan == "5":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu yang dihapus: ")
        try:
            del playlist_musik[nama][judul]
            print("Lagu dihapus.")
        except KeyError:
            print("Playlist atau lagu tidak ditemukan.")
            
    elif pilihan == "6":
        nama = input("Nama playlist yang dihapus: ")
        try:
            del playlist_musik[nama]
            print("Playlist dihapus.")
        except KeyError:
            print("Playlist tidak ditemukan.")
            
    elif pilihan == "7":
        break
    else:
        print("Pilihan tidak valid.")
