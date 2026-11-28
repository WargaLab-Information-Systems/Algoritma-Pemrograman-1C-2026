print("\n=====DATA INVENTARIS PC=====")

data_pc = []

jumlah = int(input("Masukkan Jumlah PC : "))

for i in range(jumlah):
    print("\nData PC ke -", i + 1)

    pc = input("Masukkan Nama PC : ")
    status = input("Masukkan Status (Normal/Rusak) : ")
    ram = input("Masukkan Kapasitas RAM (GB) : ")

    data_pc.append([pc, status, ram])

def evaluasi(status, ram) :
    ram = int(ram)
    if status == "normal" and ram >= 8 :
        return "Layak"
    else :
        return "Tidak Layak"

print("\n====HASIL EVALUASI KESELURUHAN PC====")

for i in range(jumlah):
    nama = data_pc[i][0]
    status = data_pc[i][1]
    ram = data_pc[i][2]

    try :
        hasil = evaluasi(status, ram)
    except ValueError :
        hasil = "Format RAM Kacau"

    print("{PC :", nama, "Status :", hasil, "}")
