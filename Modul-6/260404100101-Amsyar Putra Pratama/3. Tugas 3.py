def evaluasi(status, ram):
    if status == "Normal" and ram >= 8:
        return "Layak"
    else:
        return "Tidak Layak"

inventaris = []
jumlah = int(input("Masukkan jumlah PC : "))
for i in range(jumlah):
    print("\nData PC ke -", i + 1)
    nama   = input("Nama PC               : ")
    status = input("Status (Normal/Rusak) : ")
    ram    = input("Kapasitas RAM (GB)    : ")
    inventaris.append([nama, status, ram])

print("\n=== HASIL EVALUASI INVENTARIS ===")
for pc in inventaris:
    try:
        hasil = evaluasi(pc[1], int(pc[2]))
    except ValueError:
        hasil = "Format RAM Kacau"
    output = '{ "PC": "' + pc[0] + '", "Status": "' + hasil + '" }'
    print(output)