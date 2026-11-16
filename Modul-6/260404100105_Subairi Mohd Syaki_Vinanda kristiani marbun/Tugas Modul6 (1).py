anggota = []

while True:
    nama = input("Masukkan nama (selesai untuk berhenti): ")

    if nama == "selesai":
        break
    anggota.append(nama)
print("\nPemeriksaan Nama:")

for nama in anggota:
    if nama == "admin" or len(nama) < 4:
        print(nama, " tidak valid")
    else:
        print(nama, "Valid")

hapus = input("\nNama penyusup yang dihapus: ")

if hapus  in anggota:
    anggota.remove(hapus)
else:
    print("Nama tidak ditemukan")

print("Daftar Akhir:", anggota)