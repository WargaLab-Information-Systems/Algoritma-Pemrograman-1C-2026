inventaris = []

kolom = ("Nama PC", "Status", "RAM")

def evaluasi_pc(status, ram):
    try:
        kapasitas = float(ram)

        if status.lower() == "normal" and kapasitas >= 8:
            return "Layak"
        else:
            return "Tidak Layak"

    except :
        return "Format RAM Kacau"

jumlah = int(input("Masukkan jumlah PC: "))

for i in range(jumlah):
    print("Data PC ke-", i + 1)

    nama = input("Nama PC: ")
    status = input("Status (normal/rusak): ")
    ram = input("Kapasitas RAM (GB): ")

    inventaris.append([nama, status, ram])

print("=== HASIL INVENTARIS PC ===")

for pc in inventaris:
    hasil = evaluasi_pc(pc[1], pc[2])

    cetak = (
        '{ "PC": "' + pc[0] +
        '", "Status": "' + hasil + '" },'
    )

    print(cetak)
