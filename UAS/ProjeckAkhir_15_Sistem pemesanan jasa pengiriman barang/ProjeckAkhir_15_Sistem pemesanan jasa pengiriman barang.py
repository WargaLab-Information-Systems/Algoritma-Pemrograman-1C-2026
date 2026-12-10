# ================= DATA UTAMA =================


# Kota tujuan khusus lingkup Jawa Timur (jarak dalam km, urut dari terdekat)
KOTA = [("Surabaya", 50), ("Sidoarjo", 60), ("Gresik", 65), ("Mojokerto", 90),
        ("Pasuruan", 100), ("Malang", 120), ("Jombang", 130), ("Probolinggo", 150),
        ("Kediri", 170), ("Madiun", 230), ("Jember", 260), ("Banyuwangi", 350)]

STATUS = ["Diproses", "Dijemput", "Transit", "Dikirim", "Diterima"]

MENU = ["Buat pesanan baru", "Lihat semua pesanan", "Lacak paket", "Update status paket",
        "Batalkan pesanan", "Data pelanggan & poin", "Laporan"]
LAYANAN = {
    "1": {"nama": "Reguler", "tarif": 4000, "km": 10, "estimasi": "3-5 hari", "maks_km": 99999},
    "2": {"nama": "Express", "tarif": 7000, "km": 15, "estimasi": "1-2 hari", "maks_km": 99999},
    "3": {"nama": "Same Day", "tarif": 12000, "km": 25, "estimasi": "hari ini", "maks_km": 200},
}
KATEGORI = {"1": ("Dokumen", 0), "2": ("Pakaian", 2000), "3": ("Elektronik", 15000),
            "4": ("Makanan", 10000), "5": ("Pecah belah", 20000)}

PROMO = {"HEMAT10": 10, "BARU5": 5, "SETIA15": 15}

DISKON_MEMBER = {"Reguler": 0, "Silver": 2, "Gold": 5}

BARANG_TERLARANG = {"narkoba", "senjata", "bahan peledak", "miras"}

MAKS_BERAT, PPN, MAKS_DISKON, LEBAR = 50, 11, 30, 52

pesanan = []     
pelanggan = {}   


# ================= FUNGSI BANTUAN =================
def rupiah(n):
    return "Rp" + f"{int(n):,}".replace(",", ".")

def garis(karakter="=", panjang=LEBAR):
    print(karakter * panjang)

def judul(teks):
    garis()
    print(teks.center(LEBAR))
    garis()

def tanya(pesan):
    return input(pesan + " (y/t): ").strip().lower() == "y"

def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  ! Tidak boleh kosong.")

def input_angka(pesan):
    while True:
        try:
            angka = float(input(pesan))
            if angka > 0:
                return angka
            print("  ! Angka harus lebih dari 0.")
        except ValueError:
            print("  ! Masukkan angka yang valid.")

def input_pilihan(pesan, pilihan):
    while True:
        jawaban = input(pesan).strip()
        if jawaban in pilihan:
            return jawaban
        print("  ! Pilihan tidak tersedia.")

def data_pelanggan(nama):
    """Ambil data pelanggan; kalau belum ada, buat data baru."""
    if nama not in pelanggan:
        pelanggan[nama] = {"poin": 0, "jumlah": 0, "promo": set()}
    return pelanggan[nama]

def level(poin):
    if poin >= 150:
        return "Gold"
    if poin >= 50:
        return "Silver"
    return "Reguler"


# ================= HITUNG BIAYA =================
def hitung_biaya(d):
    lay = LAYANAN[d["lay"]]
    lvl = level(data_pelanggan(d["pengirim"])["poin"])

    # Berat yang ditagih
    # lalu dibulatkan 
    berat = d["berat"]
    tagih = int(berat)
    if berat > tagih:
        tagih += 1

    jarak = KOTA[d["kota"] - 1][1]
    ongkir = tagih * lay["tarif"] + jarak * lay["km"] + KATEGORI[d["kat"]][1]
    asuransi = max(ongkir // 100, 2000) if d["asuransi"] else 0
    subtotal = ongkir + asuransi

    # Diskon 
    diskon = DISKON_MEMBER[lvl] + PROMO.get(d["promo"], 0)
    if subtotal >= 200000:
        diskon += 10
    elif subtotal >= 100000:
        diskon += 5
    diskon = min(diskon, MAKS_DISKON)

    potongan = subtotal * diskon // 100
    ppn = (subtotal - potongan) * PPN // 100
    return {"level": lvl, "tagih": tagih, "ongkir": ongkir, "asuransi": asuransi,
            "diskon": diskon, "potongan": potongan, "ppn": ppn,
            "total": subtotal - potongan + ppn}

def cetak_biaya(b):
    print(f"{'Ongkir':<14}: {rupiah(b['ongkir']):>12}")
    print(f"{'Asuransi':<14}: {rupiah(b['asuransi']):>12}")
    print(f"{'Diskon ' + str(b['diskon']) + '%':<14}: {'-' + rupiah(b['potongan']):>12}")
    print(f"{'PPN ' + str(PPN) + '%':<14}: {rupiah(b['ppn']):>12}")
    garis("-")
    print(f"{'TOTAL BAYAR':<14}: {rupiah(b['total']):>12}")


# ================= INPUT DATA PESANAN =================
def minta_promo(pengirim):
    kode = input("Kode promo (Enter jika tidak ada): ").strip().upper()
    if kode == "":
        return ""
    if kode not in PROMO:
        print("  ! Kode promo tidak dikenal, diabaikan.")
    elif kode in data_pelanggan(pengirim)["promo"]:
        print("  ! Kode promo sudah pernah Anda pakai, diabaikan.")
    else:
        print(f"  Kode promo diterima: diskon {PROMO[kode]}%")
        return kode
    return ""

def minta_data():
    """Tanya semua data pesanan. Mengembalikan None jika pesanan tidak bisa dilanjutkan."""
    d = {"pengirim": input_teks("Nama pengirim        : "),
         "penerima": input_teks("Nama penerima        : ")}

    while True:
        d["telepon"] = input("No. telepon penerima : ").strip()
        if d["telepon"].isdigit() and 10 <= len(d["telepon"]) <= 13:
            break
        print("  ! Nomor telepon harus 10-13 digit angka.")

    d["barang"] = input_teks("Nama barang          : ")
    if d["barang"].lower() in BARANG_TERLARANG:
        print("\n  ! Barang itu dilarang dikirim. Pesanan dibatalkan.")
        return None

    print("\nKategori barang:")
    for kode, (nama, tambahan) in KATEGORI.items():
        print(f"  {kode}. {nama:<12} +{rupiah(tambahan)}")
    d["kat"] = input_pilihan("Nomor kategori       : ", KATEGORI)

    d["berat"] = input_angka("Berat nyata (kg)     : ")
    if d["berat"] > MAKS_BERAT:
        print(f"\n  ! Berat maksimal {MAKS_BERAT} kg per paket.")
        return None

    print("\nPilih kota tujuan:")
    for i, (nama, jarak) in enumerate(KOTA, 1):
        print(f"  {i:>2}. {nama:<12}{jarak:>4} km")
    pilihan_kota = [str(i) for i in range(1, len(KOTA) + 1)]
    d["kota"] = int(input_pilihan("Nomor kota           : ", pilihan_kota))
    jarak = KOTA[d["kota"] - 1][1]

    print("\nPilih layanan:")
    for kode, lay in LAYANAN.items():
        ket = f"(hanya sampai {lay['maks_km']} km)" if jarak > lay["maks_km"] else ""
        print(f"  {kode}. {lay['nama']:<9} {rupiah(lay['tarif']) + '/kg':<12} {lay['estimasi']:<9} {ket}")
    while True:
        d["lay"] = input_pilihan("Nomor layanan        : ", LAYANAN)
        if jarak <= LAYANAN[d["lay"]]["maks_km"]:
            break
        print(f"  ! Layanan itu tidak tersedia untuk jarak {jarak} km.")

    d["asuransi"] = tanya("Pakai asuransi")
    d["promo"] = minta_promo(d["pengirim"])
    return d


# ================= BUAT & SIMPAN PESANAN =================
def simpan(d, b):
    kota, jarak = KOTA[d["kota"] - 1]
    lay = LAYANAN[d["lay"]]
    p = {"resi": f"JK{len(pesanan) + 1:04d}", "pengirim": d["pengirim"],
         "penerima": d["penerima"], "telepon": d["telepon"], "barang": d["barang"],
         "kategori": KATEGORI[d["kat"]][0], "berat": d["berat"], "tagih": b["tagih"],
         "kota": kota, "jarak": jarak, "layanan": lay["nama"], "estimasi": lay["estimasi"],
         "promo": d["promo"], "biaya": b, "status": STATUS[0], "riwayat": [STATUS[0]]}
    pesanan.append(p)

    pel = data_pelanggan(d["pengirim"])
    pel["poin"] += b["total"] // 10000          
    pel["jumlah"] += 1
    if d["promo"]:
        pel["promo"].add(d["promo"])
    return p

def buat_pesanan():
    judul("BUAT PESANAN BARU")
    d = minta_data()
    if d is None:
        return
    b = hitung_biaya(d)
    print(f"\nLevel member {d['pengirim']} : {b['level']}\n\n--- RINCIAN BIAYA ---")
    print(f"{'Berat ditagih':<14}: {str(b['tagih']) + ' kg':>12}")
    cetak_biaya(b)
    if not tanya("\nKonfirmasi pesanan ini"):
        print("Pesanan tidak jadi dibuat.")
        return
    p = simpan(d, b)
    cetak_struk(p)
    cetak_label(p)

def buat_berulang():
    buat_pesanan()
    while tanya("\nBuat pesanan lagi"):
        buat_pesanan()


# ================= STRUK, LABEL, TRACKING =================
def cetak_struk(p):
    print()
    judul("STRUK PENGIRIMAN BARANG")
    isi = [("No. Resi", p["resi"]), ("Pengirim", p["pengirim"]),
           ("Penerima", f"{p['penerima']} ({p['telepon']})"),
           ("Barang", f"{p['barang']} - {p['kategori']}"),
           ("Berat", f"{p['berat']} kg (ditagih {p['tagih']} kg)"),
           ("Tujuan", f"{p['kota']} ({p['jarak']} km)"),
           ("Layanan", f"{p['layanan']} - {p['estimasi']}")]
    for nama, nilai in isi:
        print(f"{nama:<14}: {nilai}")
    garis("-")
    cetak_biaya(p["biaya"])
    garis()
    for i in range(1, 4):                       # pola segitiga bintang
        print(" " * (LEBAR // 2 - i) + "* " * i)
    print("Terima kasih telah memakai jasa kami!".center(LEBAR))

def cetak_label(p):
    # Barcode sederhana dari nomor resi: "||" dan "| " bergantian
    barcode = ""
    for i in range(len(p["resi"])):
        barcode += "||" if i % 2 == 0 else "| "
    isi = [f"RESI     : {p['resi']}", f"PENGIRIM : {p['pengirim']}",
           f"PENERIMA : {p['penerima']}", f"TUJUAN   : {p['kota']}", barcode]
    lebar = max(len(baris) for baris in isi)
    print("\nLABEL PAKET (tempel di paket):")
    print("+" + "-" * (lebar + 2) + "+")
    for baris in isi:
        print(f"| {baris:<{lebar}} |")
    print("+" + "-" * (lebar + 2) + "+")

def cetak_tracking(p):
    print(f"\nStatus paket {p['resi']} :")
    if p["status"] == "Dibatalkan":
        print("  Pesanan ini sudah DIBATALKAN.")
        return
    posisi = STATUS.index(p["status"])
    for i, nama in enumerate(STATUS):           # tangga status
        tanda = "[x]" if i <= posisi else "[ ]"
        print("  " + " " * (i * 3) + tanda + " " + nama)
    print("\nRiwayat:")
    for i, riwayat in enumerate(p["riwayat"], 1):
        print(f"  {i}. {riwayat}")


# ================= LIHAT, LACAK, UBAH, BATAL =================
def cari_pesanan(judul_menu):
    """Minta nomor resi ('JK0001' atau cukup '1'). Mengembalikan pesanan atau None."""
    judul(judul_menu)
    resi = input_teks("Masukkan nomor resi: ").upper()
    if resi.isdigit():
        resi = f"JK{int(resi):04d}"
    for p in pesanan:
        if p["resi"] == resi:
            return p
    print("Resi tidak ditemukan.")
    return None

def lihat_semua():
    judul("DAFTAR SEMUA PESANAN")
    if not pesanan:
        print("Belum ada pesanan. Pakai menu 1 untuk membuat pesanan.")
        return
    garis("-")
    print(f"{'Resi':<7} {'Pengirim':<9} {'Tujuan':<11} {'Layanan':<9} {'Total':>11}  Status")
    garis("-")
    for p in pesanan:
        print(f"{p['resi']:<7} {p['pengirim'][:9]:<9} {p['kota']:<11} {p['layanan']:<9} "
              f"{rupiah(p['biaya']['total']):>11}  {p['status']}")
    garis("-")
    print("Jumlah pesanan:", len(pesanan))

def lacak():
    p = cari_pesanan("LACAK PAKET")
    if p:
        print(f"Pengirim : {p['pengirim']}\nPenerima : {p['penerima']}")
        print(f"Tujuan   : {p['kota']} - {p['layanan']} ({p['estimasi']})")
        cetak_tracking(p)

def maju(p):
    """Naikkan status satu tahap dan catat di riwayat."""
    p["status"] = STATUS[STATUS.index(p["status"]) + 1]
    p["riwayat"].append(p["status"])

def update_status():
    p = cari_pesanan("UPDATE STATUS PAKET")
    if p is None:
        return
    print("Status sekarang :", p["status"])
    if p["status"] == "Dibatalkan":
        print("Pesanan sudah dibatalkan, status tidak bisa diubah.")
    elif p["status"] == STATUS[-1]:
        print("Paket sudah diterima, tidak ada tahap berikutnya.")
    elif tanya("Majukan ke tahap berikutnya"):
        maju(p)
        print("Status baru     :", p["status"])
        cetak_tracking(p)

def batal(p):
    """Batalkan pesanan, kurangi poin, dan lepas kode promo."""
    pel = data_pelanggan(p["pengirim"])
    pel["poin"] = max(0, pel["poin"] - p["biaya"]["total"] // 10000)
    pel["jumlah"] -= 1
    pel["promo"].discard(p["promo"])
    p["status"] = "Dibatalkan"
    p["riwayat"].append("Dibatalkan")

def batalkan_pesanan():
    p = cari_pesanan("BATALKAN PESANAN")
    if p is None:
        return
    if p["status"] != STATUS[0]:
        print(f"Hanya bisa dibatalkan saat status 'Diproses'.\nStatus sekarang: {p['status']}")
    elif tanya("Yakin membatalkan " + p["resi"]):
        batal(p)
        print("Pesanan", p["resi"], "berhasil dibatalkan.")


# ================= PELANGGAN & LAPORAN =================
def lihat_pelanggan():
    judul("DATA PELANGGAN & POIN")
    if not pelanggan:
        print("Belum ada data pelanggan.")
        return
    for nama, data in pelanggan.items():
        isi = min(data["poin"] * 20 // 150, 20)  # bar poin, 20 kotak = Gold
        bar = "[" + "#" * isi + "." * (20 - isi) + "]"
        promo = ", ".join(sorted(data["promo"])) or "-"
        print(f"Nama     : {nama} - level {level(data['poin'])}")
        print(f"Poin     : {data['poin']} {bar}")
        print(f"Pesanan  : {data['jumlah']}\nPromo    : {promo}")
        garis("-")
    print("Silver mulai 50 poin, Gold mulai 150 poin.\nSetiap belanja Rp10.000 = 1 poin.")

def grafik(judul_grafik, data):
    """Grafik batang sederhana dari dictionary {nama: jumlah}."""
    print("\n" + judul_grafik)
    garis("-", 40)
    for nama, n in data.items():
        print(f"{nama:<12} {'#' * n} {n}")

def laporan():
    judul("LAPORAN")
    if not pesanan:
        print("Belum ada data.")
        return

    sah = [p for p in pesanan if p["status"] != "Dibatalkan"]
    per_status, per_kota, per_layanan, belanja = {}, {}, {}, {}
    for p in pesanan:
        per_status[p["status"]] = per_status.get(p["status"], 0) + 1
    for p in sah:
        total = p["biaya"]["total"]
        per_kota[p["kota"]] = per_kota.get(p["kota"], 0) + 1
        per_layanan[p["layanan"]] = per_layanan.get(p["layanan"], 0) + 1
        belanja[p["pengirim"]] = belanja.get(p["pengirim"], 0) + total

    print(f"Total pesanan       : {len(pesanan)}\nPesanan sah         : {len(sah)}")
    print(f"Dibatalkan          : {len(pesanan) - len(sah)}")
    if sah:
        pendapatan = sum(p["biaya"]["total"] for p in sah)
        terbesar = max(sah, key=lambda p: p["biaya"]["total"])
        print(f"Total pendapatan    : {rupiah(pendapatan)}")
        print(f"Rata-rata/pesanan   : {rupiah(pendapatan // len(sah))}")
        print(f"Pesanan terbesar    : {terbesar['resi']} {rupiah(terbesar['biaya']['total'])}")

    dituju = set(per_kota)                       # kota yang pernah dituju
    semua = set(nama for nama, _ in KOTA)
    print("\nKota pernah dituju  :", ", ".join(sorted(dituju)) or "-")
    print("Kota belum dituju   :", ", ".join(sorted(semua - dituju)) or "-")

    grafik("Pesanan per status", per_status)
    grafik("Pesanan per kota", per_kota)
    grafik("Pesanan per layanan", per_layanan)

    print("\nTop 3 pelanggan (total belanja):")
    garis("-", 40)
    urutan = sorted([(total, nama) for nama, total in belanja.items()], reverse=True)
    for i in range(min(3, len(urutan))):
        total, nama = urutan[i]
        print(f"{i + 1}. {nama:<12} {rupiah(total):>13}")


# ================= MENU UTAMA =================
AKSI = {"1": buat_berulang, "2": lihat_semua, "3": lacak, "4": update_status,
        "5": batalkan_pesanan, "6": lihat_pelanggan, "7": laporan}

def main():
    while True:
        print()
        judul("JASA PENGIRIMAN BARANG - CEPATKIRIM")
        for i, nama in enumerate(MENU, 1):
            print(f" {i}. {nama}")
        print(" 0. Keluar")
        garis("-")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("\nTerima kasih telah menggunakan CepatKirim. Sampai jumpa!")
            break
        if pilihan in AKSI:
            AKSI[pilihan]()
        else:
            print("\n  ! Menu tidak valid, pilih angka 0 - 7.")

main()