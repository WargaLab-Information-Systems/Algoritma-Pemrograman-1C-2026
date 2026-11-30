def hitung_nilai(nama, tugas, uts, uas):
    nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

    if nilai_akhir >= 85:
        grade = "A"
        status = "Lulus"
    elif nilai_akhir >= 70:
        grade = "B"
        status = "Lulus"
    elif nilai_akhir >= 55:
        grade = "C"
        status = "Lulus"
    else:
        grade = "D"
        status = "Tidak Lulus"

    print("\nhasil nilai mahasiswa")
    print("nama mahasiswa : " , nama)
    print("nilai tugas    : " , tugas)
    print("nilai uts      : " , uts)
    print("nilai uas      :" , uas)
    print("nilai akhir    :" , nilai_akhir)
    print("grade          :" , grade)
    print("status         :" , status)

nama = input("masukkan nama: ")
tugas = float(input("nilai tugas: "))
uts = float(input("nilai uts: "))
uas = float(input("nilai uas: "))
hitung_nilai(nama, tugas, uts, uas)