def cek_pc(status, ram):
    if status.lower() == "normal" and int(ram) >= 8:
        return "Layak"
    else:
        return "Tidak Layak"

n = int(input("Masukkan jumlah PC: "))
data_pc = []

for i in range(n):
    nama = input(f"Nama PC ke-{i+1}: ")
    status = input("Status (Normal/Rusak): ")
    ram = input("Kapasitas RAM (GB): ")
    data_pc.append([nama, status, ram])

for pc in data_pc:
    try:
        status_kelayakan = cek_pc(pc[1], pc[2])
    except:
        status_kelayakan = "Format RAM kacau"
    
    hasil = '{ "PC": "' + pc[0] + '", "Status": "' + status_kelayakan + '" }'
    print(hasil)