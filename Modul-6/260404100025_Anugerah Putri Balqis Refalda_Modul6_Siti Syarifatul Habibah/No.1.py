print("\n===PENDAFTARAN CALON ANGGOTA KLUB ROBOTIKA===")

anggota = []

while True :
    nama = input("Masukkan Nama Calon Anggota (selesai agar berhenti) :")
    if nama in anggota:
        continue

    if nama == "admin" or len(nama) < 4:
        print(nama, "tidak valid")
    elif nama == "selesai":
        break
    else:
        anggota.append(nama)

penyusup = input("\nMasukkan Nama Penysup Yang Ingin Dihapus :")
if penyusup in anggota :
    anggota.remove(penyusup)
    print(penyusup, " adalah penyusup, dia berhasil dihapus")
else : 
    print(penyusup, "tidak ditemukan")

print("\n=====DAFTAR ANGGOTA AKHIR=====")
for nama in anggota:
    print(nama, end=" ")
print("\nTotal Jumlah anggota :", len(anggota))
