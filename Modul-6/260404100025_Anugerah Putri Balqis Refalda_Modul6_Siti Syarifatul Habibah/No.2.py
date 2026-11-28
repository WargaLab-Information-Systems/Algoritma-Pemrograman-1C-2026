print("\n=====PENJADWALAN SHIFT ASISTEN LABORATORIUM=====")
print("Ketik Cukup untuk Selesai")

asisten = []
hari = []

while True :
    nama = input("Masukkan Nama Asisten :")
    if nama == "cukup":
        break
    else:
        asisten.append(nama)

asisten_awal = tuple(asisten)

print("\nData Asisten Awal :")
for asisten in asisten_awal:
    print(asisten, end=" ")

tambahan = input("\n\nMasukkan Nama Asisten Tambahan :")

print("\nData Akhir Seluruh Asisten :")
asisten_akhir = asisten_awal + (tambahan,)
for asisten_awal in asisten_akhir:
    print(asisten_awal, end =" ")

print("\n")

while True:
    nama_hari = input("Masukkan Hari Tugas :")
    if nama_hari == "cukup":
        break
    else:
        hari.append(nama_hari)

hari_shift = tuple(hari)

print("\nHari Shift :")
for hari in hari_shift:
    print(hari, end=" ")

print("\n\nMasukkan Data Pengecualian ")
nama_pengecualian = input("Nama Asisten :")
hari_pengecualian = input("Hari Pengecualian :")

print("\n===RECAP JADWAL ASISTEN===")

for nama in asisten_akhir:
    for hari in hari_shift:
        if nama == nama_pengecualian and hari == hari_pengecualian:
            continue

        print (nama, "-", hari)
