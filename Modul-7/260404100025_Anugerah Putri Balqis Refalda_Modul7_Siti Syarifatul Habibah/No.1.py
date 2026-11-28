todo = {}

while True:
    print("\n===== MENU TO-DO LIST =====")
    print("1. Tambah Tugas")
    print("2. Tampilkan Semua Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Hitung Tugas Selesai dan Belum Selesai")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        tugas = input("Masukkan nama tugas: ")

        if tugas in todo:
            print("Tugas sudah ada!")
        else:
            todo[tugas] = "Belum Selesai"
            print("Tugas berhasil ditambahkan!")

    elif pilihan == "2":
        print("\n===== DAFTAR TUGAS =====")

        if not todo:
            print("Belum ada tugas.")
        else:
            for tugas, status in todo.items():
                print(f"- {tugas} : {status}")

    elif pilihan == "3":
        tugas = input("Masukkan nama tugas yang selesai: ")

        if tugas in todo:
            todo[tugas] = "Selesai"
            print("Tugas berhasil ditandai selesai!")
        else:
            print("Tugas tidak ditemukan!")

    elif pilihan == "4":
        tugas = input("Masukkan nama tugas yang akan dihapus: ")

        if tugas in todo:
            del todo[tugas]
            print("Tugas berhasil dihapus!")
        else:
            print("Tugas tidak ditemukan!")

    elif pilihan == "5":
        selesai = 0
        belum_selesai = 0

        for status in todo.values():
            if status == "Selesai":
                selesai += 1
            else:
                belum_selesai += 1

        print("\n===== JUMLAH TUGAS =====")
        print("Tugas selesai       :", selesai)
        print("Tugas belum selesai :", belum_selesai)
        print("Total tugas         :", len(todo))

    elif pilihan == "6":
        print("Terima kasih! Program selesai.")
        break

    else:
        print("Pilihan tidak valid! Silakan pilih menu 1-6.")
