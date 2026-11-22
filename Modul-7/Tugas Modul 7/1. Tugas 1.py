todo = {}

while True:
    print("\n=== MENU TO-DO LIST ===")
    print("1. Tambah Tugas")
    print("2. Tampilkan Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Jumlah Tugas")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")
    if pilihan == "1":
        tugas = input("Masukkan nama tugas: ")
        todo[tugas] = False
        print("Tugas berhasil ditambahkan!")
    elif pilihan == "2":
        print("\nDaftar Tugas:")
        if not todo:
            print("Belum ada tugas.")
        else:
            for tugas, status in todo.items():
                keterangan = "Selesai" if status else "Belum Selesai"
                print(tugas, "-", keterangan)
    elif pilihan == "3":
        tugas = input("Masukkan nama tugas: ")
        if tugas in todo:
            todo[tugas] = True
            print("Tugas berhasil diselesaikan!")
        else:
            print("Tugas tidak ditemukan.")
    elif pilihan == "4":
        tugas = input("Masukkan nama tugas: ")
        if tugas in todo:
            del todo[tugas]
            print("Tugas berhasil dihapus!")
        else:
            print("Tugas tidak ditemukan.")
    elif pilihan == "5":
        selesai = sum(todo.values())
        belum = len(todo) - selesai
        print("Tugas selesai:", selesai)
        print("Tugas belum selesai:", belum)
    elif pilihan == "6":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")