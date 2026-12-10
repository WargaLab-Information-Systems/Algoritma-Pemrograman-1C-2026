data = {}

while True:
    print("1. Tambah tugas")
    print("2. Lihat tugas")
    print("3. Selesaikan tugas")
    print("4. Hapus tugas")
    print("5. Hitung tugas")
    print("6. Keluar")

    menu = input("Pilih: ")

    if menu == "1":
        nama = input("Masukkan tugas: ")
        data[nama] = "Belum selesai"
        print("Tugas ditambahkan")

    elif menu == "2":
        for x in data:
            print(x, "-", data[x])

    elif menu == "3":
        nama = input("Tugas yang selesai: ")
        if nama in data:
            data[nama] = "Selesai"
            print("Berhasil")
        else:
            print("Tugas tidak ada")

    elif menu == "4":
        nama = input("Tugas yang dihapus: ")
        if nama in data:
            del data[nama]
            print("Berhasil dihapus")
        else:
            print("Tugas tidak ada")

    elif menu == "5":
        a = 0
        b = 0
        for x in data:
            if data[x] == "Selesai":
                a += 1
            else:
                b += 1
        print("Selesai:", a)
        print("Belum selesai:", b)

    elif menu == "6":
        break

    else:
        print("Menu salah")