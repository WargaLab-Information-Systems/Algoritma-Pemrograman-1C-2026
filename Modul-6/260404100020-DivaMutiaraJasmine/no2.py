asisten_awal = []
while True:
    nama = input("Masukkan asisten awal: ")
    if nama.lower() == "cukup":
        break
    asisten_awal.append(nama)

tup_asisten = tuple(asisten_awal)

tambahan = input("Masukkan asisten tambahan: ")
tup_asisten_akhir = tup_asisten + (tambahan,)

hari_tugas = []
while True:
    hari = input("Masukkan hari: ")
    if hari.lower() == "cukup":
        break
    hari_tugas.append(hari)

tup_hari = tuple(hari_tugas)

pengecualian_asisten = input("Asisten pengecualian: ")
pengecualian_hari = input("Hari pengecualian: ")

for a in tup_asisten_akhir:
    for h in tup_hari: 
        if a == pengecualian_asisten and h == pengecualian_hari:
            continue
        print(f"Asisten: {a} | Hari: {h}")