todolist = {} 
while True: 
    print("\n MENU TO DO LIST ")
    print("1. tambah tugas")
    print("2. tampilkan tugas")
    print("3. tandai tugas slese")
    print("4. hapus tugas")
    print("5. hitung tugas")
    print("6. keluar")

    pilihan = input("pilih menu: ")

    if pilihan == "1":
        nama = input("nama tugas: ")
        todolist[nama] = "belum selesai"
        print("tugas berhasil ditambah")

    elif pilihan == "2":
        print("\nlist tugas:")
        for nama, status in todolist.items():
            print(nama, ":", status)

    elif pilihan == "3":
        nama = input("nama tugas: ")
        try:
            todolist[nama] = "selesai"
            print("tugas diselesaikan")
        except KeyError:
            print("tugas tidak ada")

    elif pilihan == "4":
        nama = input("nama tugas: ")
        try:
            del todolist[nama]
            print("tugas dihapus")
        except KeyError:
            print("tugas tidak ada")

    elif pilihan == "5":
        selesai = 0
        belum = 0

        for status in todolist.values():
            if status == "selesai":
                selesai += 1
            else:
                belum += 1

        print("tugas selesai:" , selesai)
        print("tugas belum selesai:" , belum)

    elif pilihan == "6":
        print("program selesai")
        break 
    else:
        print("pilihan tidak ada")