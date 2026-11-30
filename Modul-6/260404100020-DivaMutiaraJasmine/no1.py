daftar_nama = []
while True:
    nama = input("masukkan nama calon anggota: ")
    if nama.lower() == "selesai":
        break
    daftar_nama.append(nama)

print("\nDaftar Calon Anggota:")
print(daftar_nama)
print("\nhasil Pemeriksaan Nama:")

for nama in daftar_nama:
    if nama.lower() == "admin" or len(nama) < 4:
        print(nama, " = Nama tidak valid")
    else:
        print(nama, " = Nama valid")

penyusup = input("\nMasukkan nama penyusup yang ingin dihapus: ")

if penyusup in daftar_nama:
    daftar_nama.remove(penyusup)
    print("Nama", penyusup, "berhasil dihapus.")
else:
    print("Nama", penyusup, "tidak ditemukan dalam pendaftaran.")

print("\ndaftar anggota setelah dihapus:")
print(daftar_nama)