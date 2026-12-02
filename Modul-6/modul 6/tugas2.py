asisten_list = []

while True:
    nama = input("Masukkan nama asisten (cukup untuk berhenti): ")

    if nama.lower() == "cukup":
        break

    asisten_list.append(nama)

asisten_awal = tuple(asisten_list)

tambahan = input("Masukkan asisten tambahan: ")

asisten_baru = (tambahan,) + asisten_awal

hari_list = []

while True:
    nama_hari = input("Masukkan hari tugas (cukup untuk berhenti): ")

    if nama_hari.lower() == "cukup":
        break

    hari_list.append(nama_hari)

hari = tuple(hari_list)

print("=== PENGECUALIAN JADWAL ===")
asisten_eksklusi = input("Nama asisten yang dikecualikan: ")
hari_eksklusi = input("Hari yang dikecualikan: ")


print("=== JADWAL SHIFT ===")

for nama in asisten_baru:
    for nama_hari in hari:

        if (nama.lower() == asisten_eksklusi.lower()
            and nama_hari.lower() == hari_eksklusi.lower()):
            continue

        print(nama, "-", nama_hari)