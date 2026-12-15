tugas = {}

while True:
    print("1. Tambah Tugas")
    print("2. Tampilkan Tugas")
    print("3. Selesaikan Tugas")
    print("4. Hapus Tugas")
    print("5. Hitung Tugas")
    print("6. Keluar")

    pilih = input("Pilih: ")

    if pilih == "1":
        nama = input("Nama tugas: ")
        tugas[nama] = "Belum Selesai"

    elif pilih == "2":
        print(tugas)

    elif pilih == "3":
        nama = input("Nama tugas: ")
        if nama in tugas:
            tugas[nama] = "Selesai"
        else:
            print("Tugas tidak ditemukan")

    elif pilih == "4":
        nama = input("Nama tugas: ")
        if nama in tugas:
            del tugas[nama]
        else:
            print("Tugas tidak ditemukan")

    elif pilih == "5":
        print("Selesai:", list(tugas.values()).count("Selesai"))
        print("Belum:", list(tugas.values()).count("Belum Selesai"))

    elif pilih == "6":
        break