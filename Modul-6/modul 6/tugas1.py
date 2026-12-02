anggota = []
aturan = ("admin", 4)

while True:
    nama = input("Masukkan nama anggota: ")

    if nama.lower() == "selesai":
        break

    anggota.append(nama)

print("=== HASIL PEMERIKSAAN ===")

for nama in anggota:
    if nama.lower() == aturan[0] or len(nama) < aturan[1]:
        print(nama, "Tidak Valid")
    else:
        print(nama, "Valid")

hapus = input("Masukkan nama penyusup: ")

if hapus in anggota:
    anggota.remove(hapus)
    print("Nama berhasil dihapus.")
else:
    print("Nama tidak ditemukan.")

print("\nDaftar anggota akhir:", anggota)