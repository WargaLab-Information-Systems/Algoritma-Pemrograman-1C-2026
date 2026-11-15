# Input asisten awal
asisten_awal = []
print("Masukkan nama asisten awal. Ketik 'cukup' untuk selesai.")
while True:
    nama = input("Nama asisten : ")
    if nama.lower() == "cukup":
        break
    asisten_awal.append(nama)
# Kunci data awal menjadi tuple
asisten_awal = tuple(asisten_awal)
print("Data asisten awal dikunci.")
# Input satu asisten tambahan
asisten_tambahan = input("\nNama asisten tambahan: ")
# Buat tuple baru; tuple asisten_awal tidak diubah
semua_asisten = asisten_awal + (asisten_tambahan,)
# Input hari tugas
hari_tugas = []
print("\nMasukkan nama hari tugas. Ketik 'cukup' untuk selesai.")
while True:
    hari = input("Hari tugas : ")
    if hari.lower() == "cukup":
        break
    hari_tugas.append(hari)

# Kunci daftar hari menjadi tuple
hari_tugas = tuple(hari_tugas)
print("\nData hari tugas dikunci.")

# Input pasangan yang harus dikecualikan
nama_pengecualian = input("\nNama asisten yang dikecualikan: ")
hari_pengecualian = input("Hari pengecualian: ")

# Buat dan tampilkan semua kombinasi yang tidak dikecualikan
print("\nJadwal shift:")
for asisten in semua_asisten:
    for hari in hari_tugas:
        if asisten == nama_pengecualian and hari == hari_pengecualian:
            continue
        print(f"{asisten} - {hari}")