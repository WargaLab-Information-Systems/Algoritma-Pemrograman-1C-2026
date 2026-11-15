daftar_nama = []
daftar_akses = []
print("Masukkan nama calon anggota. Ketik 'selesai' untuk mengakhiri.")
while True:
    nama = input("Nama : ")
    if nama == "selesai":
        break
    daftar_nama.append(nama)

# Periksa hak akses setiap nama
for calon in daftar_nama:
    if calon == "admin" or len(calon) < 4:
        daftar_akses.append(calon)
nama_dicari = input("Masukkan nama yang ingin diperiksa hak aksesnya: ")
if nama_dicari in daftar_akses:
    print(f"{nama_dicari} memiliki hak akses.")
else:
    print(f"{nama_dicari} tidak memiliki hak akses.")