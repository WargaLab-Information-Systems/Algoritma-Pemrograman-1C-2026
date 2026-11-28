# ================= DATA =================
# Kelas bus -> TUPLE (nama, pengali harga, jumlah kursi)
KELAS_BUS = {
    "1": ("Ekonomi", 1.0, 20),
    "2": ("Bisnis", 1.3, 16),
    "3": ("Eksekutif", 1.6, 12),
}
# Kategori penumpang -> TUPLE (nama, diskon persen)
DISKON = {"1": ("Umum", 0), "2": ("Pelajar", 10), "3": ("Lansia", 20)}
PIN_ADMIN = "1234"

# DICTIONARY di dalam DICTIONARY: kode rute -> data rute. Jam berangkat berupa TUPLE.
rute = {
    "R01": {"asal": "Surabaya", "tujuan": "Jakarta", "harga": 350000,
            "jam": ("08:00", "16:00", "20:00"), "kelas": "3"},
    "R02": {"asal": "Surabaya", "tujuan": "Malang", "harga": 60000,
            "jam": ("06:00", "10:00", "14:00"), "kelas": "1"},
    "R03": {"asal": "Bandung", "tujuan": "Yogyakarta", "harga": 180000,
            "jam": ("07:30", "19:00"), "kelas": "2"},
}
tiket = []              # LIST semua tiket (tiap tiket = dictionary)
kursi_terisi = {}       # {(kode_rute, jam): SET nomor kursi yang sudah dipesan}
nomor_tiket = 0         # penghitung kode tiket


# ================= FUNCTION VALIDASI INPUT =================
def rupiah(angka):
    return "Rp" + f"{int(angka):,}".replace(",", ".")


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            angka = int(input(pesan))
            if angka >= minimum and angka <= maksimum:
                return angka
            print(f"  [!] Masukkan angka {minimum} sampai {maksimum}.")
        except ValueError:
            print("  [!] Harus berupa angka bulat.")


def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if len(teks) < 3:
            print("  [!] Minimal 3 karakter.")
        elif not teks.replace(" ", "").isalpha():
            print("  [!] Hanya boleh huruf dan spasi.")
        else:
            return teks.title()


def input_daftar_jam(pesan):
    """Contoh input: 08:00, 14:30  ->  hasil tuple ('08:00', '14:30')"""
    while True:
        try:
            hasil = set()                              # set agar jam tidak dobel
            for bagian in input(pesan).split(","):
                jam, menit = bagian.strip().split(":")
                jam = int(jam)
                menit = int(menit)
                if jam < 0 or jam > 23 or menit < 0 or menit > 59:
                    raise ValueError                   # sengaja memicu error
                hasil.add(f"{jam:02d}:{menit:02d}")
            return tuple(sorted(hasil))
        except ValueError:
            print("  [!] Format salah. Contoh: 08:00, 14:30")


def pilih_kelas():
    print("Kelas bus:")
    for kode in KELAS_BUS:
        nama, pengali, kursi = KELAS_BUS[kode]
        print(f"  {kode}. {nama:<10} harga x{pengali}, {kursi} kursi")
    while True:
        kode = input("  Pilih kelas (1-3): ")
        if kode in KELAS_BUS:
            return kode
        print("  [!] Pilihan tidak tersedia.")


def pilih_kode_rute():
    while True:
        kode = input("Kode rute (contoh R01): ").strip().upper()
        if kode in rute:
            return kode
        print("  [!] Kode rute tidak ditemukan.")


# ================= FUNCTION PEMBANTU =================
def hitung_harga(kode_rute, kategori):
    r = rute[kode_rute]
    pengali = KELAS_BUS[r["kelas"]][1]
    persen_diskon = DISKON[kategori][1]
    harga = r["harga"] * pengali
    harga = harga - harga * persen_diskon / 100
    return int(harga)


def ambil_kursi_terisi(kode_rute, jam):
    kunci = (kode_rute, jam)                # tuple dipakai sebagai kunci dictionary
    if kunci not in kursi_terisi:
        kursi_terisi[kunci] = set()
    return kursi_terisi[kunci]


def rute_punya_tiket(kode_rute):
    for t in tiket:
        if t["rute"] == kode_rute:
            return True
    return False


def cari_tiket(kode):
    for t in tiket:
        if t["kode"] == kode:
            return t
    return None


# ================= FUNCTION TAMPILAN =================
def banner():
    for i in range(1, 4):                   # pola piramida
        print(" " * (3 - i) + "#" * (2 * i - 1))
    print("===== TERMINAL BUS NUSANTARA =====")


def tampil_rute():
    print(f"\n{'Kode':<6}{'Asal':<12}{'Tujuan':<14}{'Kelas':<11}{'Harga':>11}  Jam berangkat")
    print("-" * 75)
    for kode in rute:
        r = rute[kode]
        kelas = KELAS_BUS[r["kelas"]]
        harga = r["harga"] * kelas[1]
        print(f"{kode:<6}{r['asal']:<12}{r['tujuan']:<14}{kelas[0]:<11}{rupiah(harga):>11}  {', '.join(r['jam'])}")


def tampil_denah(kapasitas, terisi):
    print("\n  DENAH KURSI (XX = terisi)       [SOPIR]")
    nomor = 1
    for baris in range(kapasitas // 4):     # perulangan bersarang: baris x kolom
        teks = "  "
        for kolom in range(4):
            if nomor in terisi:
                teks = teks + "[XX] "
            else:
                teks = teks + f"[{nomor:02d}] "
            if kolom == 1:
                teks = teks + "   "         # lorong tengah
            nomor = nomor + 1
        print(teks)


def cetak_tiket(t):
    r = rute[t["rute"]]
    print("\n" + "=" * 38)
    print(f"  TIKET {t['kode']}")
    print("=" * 38)
    print(f"  Penumpang : {t['nama']} ({DISKON[t['kategori']][0]})")
    print(f"  Umur      : {t['umur']} tahun")
    print(f"  Rute      : {r['asal']} -> {r['tujuan']}")
    print(f"  Kelas bus : {KELAS_BUS[r['kelas']][0]}")
    print(f"  Berangkat : {t['jam']}")
    print(f"  Kursi     : {t['kursi']}")
    print(f"  Harga     : {rupiah(t['harga'])}")
    if "pembayaran" in t:
        print(f"  Pembayaran: {t['pembayaran']}")
    print("=" * 38)


def tampil_tabel_tiket(daftar):
    print(f"\n{'Kode':<8}{'Nama':<16}{'Tujuan':<14}{'Jam':<7}{'Kursi':<7}{'Harga':>11}")
    print("-" * 63)
    for t in daftar:
        print(f"{t['kode']:<8}{t['nama']:<16}{rute[t['rute']]['tujuan']:<14}{t['jam']:<7}{t['kursi']:<7}{rupiah(t['harga']):>11}")


def pilih_kursi(kode_rute, jam, kursi_lama=0):
    kapasitas = KELAS_BUS[rute[kode_rute]["kelas"]][2]
    terisi = ambil_kursi_terisi(kode_rute, jam)
    tampil_denah(kapasitas, terisi)
    while True:
        nomor = input_angka(f"  Pilih nomor kursi (1-{kapasitas}): ", 1, kapasitas)
        if nomor in terisi and nomor != kursi_lama:
            print("  [!] Kursi sudah terisi, pilih yang lain.")
        else:
            return nomor


# ================= CRUD RUTE (ADMIN) =================
def tambah_rute():                          # CREATE
    print("\n--- TAMBAH RUTE ---")
    nomor = len(rute) + 1
    kode = f"R{nomor:02d}"
    while kode in rute:                     # jika kode sudah dipakai, cari yang lain
        nomor = nomor + 1
        kode = f"R{nomor:02d}"
    asal = input_teks("Kota asal   : ")
    tujuan = input_teks("Kota tujuan : ")
    if asal == tujuan:
        print("  [!] Asal dan tujuan tidak boleh sama.")
        return
    harga = input_angka("Harga dasar (20000 - 2000000): ", 20000, 2000000)
    jam = input_daftar_jam("Jam berangkat (pisahkan koma): ")
    kelas = pilih_kelas()
    rute[kode] = {"asal": asal, "tujuan": tujuan, "harga": harga, "jam": jam, "kelas": kelas}
    print(f"[OK] Rute {kode} ditambahkan.")


def ubah_rute():                            # UPDATE
    print("\n--- UBAH RUTE ---")
    tampil_rute()
    kode = pilih_kode_rute()
    r = rute[kode]
    print("1. Harga dasar  2. Jam berangkat  3. Kelas bus  4. Kota asal  5. Kota tujuan")
    pilihan = input_angka("Bagian yang diubah: ", 1, 5)
    if (pilihan == 2 or pilihan == 3) and rute_punya_tiket(kode):
        print("  [!] Jam/kelas tidak bisa diubah karena sudah ada tiket terjual.")
        return
    if pilihan == 1:
        r["harga"] = input_angka("Harga baru: ", 20000, 2000000)
    elif pilihan == 2:
        r["jam"] = input_daftar_jam("Jam baru (pisahkan koma): ")
    elif pilihan == 3:
        r["kelas"] = pilih_kelas()
    elif pilihan == 4:
        r["asal"] = input_teks("Kota asal baru: ")
    else:
        r["tujuan"] = input_teks("Kota tujuan baru: ")
    print("[OK] Rute diperbarui.")


def hapus_rute():                           # DELETE
    print("\n--- HAPUS RUTE ---")
    tampil_rute()
    kode = pilih_kode_rute()
    if rute_punya_tiket(kode):
        print("  [!] Rute tidak bisa dihapus, masih ada tiket aktif.")
    elif input(f"Hapus rute {kode}? (y/n): ").lower() == "y":
        del rute[kode]
        print("[OK] Rute dihapus.")


def laporan():
    print("\n--- LAPORAN PENJUALAN ---")
    if len(tiket) == 0:
        print("Belum ada tiket terjual.")
        return
    per_rute = {}
    total = 0
    for t in tiket:
        total = total + t["harga"]
        if t["rute"] in per_rute:
            per_rute[t["rute"]] += t["harga"]
        else:
            per_rute[t["rute"]] = t["harga"]
    for kode in per_rute:
        print(f"  {kode}: {rupiah(per_rute[kode])}")
    print(f"Tiket terjual : {len(tiket)}")
    print(f"Total         : {rupiah(total)}")


def menu_admin():
    percobaan = 0
    login_berhasil = False
    while percobaan < 3 and not login_berhasil:
        if input("Masukkan PIN admin: ") == PIN_ADMIN:
            login_berhasil = True
        else:
            percobaan = percobaan + 1
            print(f"  [!] PIN salah ({percobaan}/3).")
    if not login_berhasil:
        print("Akses ditolak.")
        return

    while True:
        print("\n== MENU ADMIN ==")
        print("1. Lihat rute   2. Tambah rute   3. Ubah rute")
        print("4. Hapus rute   5. Laporan       0. Kembali")
        pilihan = input_angka("Pilih: ", 0, 5)
        if pilihan == 1:
            tampil_rute()
        elif pilihan == 2:
            tambah_rute()
        elif pilihan == 3:
            ubah_rute()
        elif pilihan == 4:
            hapus_rute()
        elif pilihan == 5:
            laporan()
        else:
            break


# ================= CRUD TIKET (PENUMPANG) =================
def pesan_tiket():                          # CREATE
    global nomor_tiket
    print("\n--- PESAN TIKET ---")
    if len(rute) == 0:
        print("Belum ada rute tersedia.")
        return
    tampil_rute()
    kode = pilih_kode_rute()
    r = rute[kode]
    kapasitas = KELAS_BUS[r["kelas"]][2]

    print("Jam berangkat:")
    nomor = 1
    for j in r["jam"]:
        kosong = kapasitas - len(ambil_kursi_terisi(kode, j))
        print(f"  {nomor}. {j}  (kursi kosong: {kosong})")
        nomor = nomor + 1
    jam = r["jam"][input_angka("  Pilih jam: ", 1, len(r["jam"])) - 1]
    jumlah = input_angka("Jumlah penumpang (1-4): ", 1, 4)

    total = 0
    tiket_pesanan = []

    for ke in range(1, jumlah + 1):         # satu putaran = satu penumpang
        print(f"\n>> Penumpang ke-{ke}")
        nama = input_teks("Nama : ")
        umur = input_angka("Umur : ", 1, 120)

        # Kategori diskon ditentukan otomatis berdasarkan umur.
        if umur <= 17:
            kategori = "2"       # Pelajar: diskon 10%
        elif umur <= 40:
            kategori = "1"       # Umum: harga normal
        else:
            kategori = "3"       # Lansia: diskon 20%

        print(f"  Kategori : {DISKON[kategori][0]}")
        print(f"  Diskon   : {DISKON[kategori][1]}%")

        kursi = pilih_kursi(kode, jam)

        nomor_tiket = nomor_tiket + 1
        t = {"kode": f"TKT{nomor_tiket:03d}", "nama": nama, "umur": umur,
             "rute": kode, "jam": jam, "kursi": kursi, "kategori": kategori,
             "harga": hitung_harga(kode, kategori)}
        tiket.append(t)
        tiket_pesanan.append(t)
        ambil_kursi_terisi(kode, jam).add(kursi)
        total = total + t["harga"]

    print("\n--- METODE PEMBAYARAN ---")
    print("1. E-Wallet")
    print("2. Transfer Bank")
    pilihan_bayar = input_angka("Pilih metode pembayaran (1-2): ", 1, 2)

    if pilihan_bayar == 1:
        metode_bayar = "E-Wallet"
    else:
        metode_bayar = "Transfer Bank"

    for t in tiket_pesanan:
        t["pembayaran"] = metode_bayar

    print(f"\nMETODE PEMBAYARAN: {metode_bayar}")
    print(f"TOTAL BAYAR: {rupiah(total)}")
    print("\n--- DETAIL TIKET ---")
    for t in tiket_pesanan:
        cetak_tiket(t)


def lihat_tiket():                          # READ
    print("\n--- LIHAT TIKET ---")
    if len(tiket) == 0:
        print("Belum ada tiket.")
        return
    kata = input("Cari nama/kode (Enter = semua): ").strip().lower()
    hasil = []
    for t in tiket:
        if kata in t["nama"].lower() or kata in t["kode"].lower():
            hasil.append(t)
    if len(hasil) == 0:
        print("  Tiket tidak ditemukan.")
    else:
        tampil_tabel_tiket(hasil)


def ubah_tiket():                           # UPDATE
    print("\n--- UBAH TIKET ---")
    if len(tiket) == 0:
        print("Belum ada tiket.")
        return
    tampil_tabel_tiket(tiket)
    t = cari_tiket(input("\nKode tiket: ").strip().upper())
    if t is None:
        print("  [!] Kode tiket tidak ditemukan.")
        return
    print("1. Ganti kursi  2. Ubah nama")
    if input_angka("Pilih: ", 1, 2) == 1:
        kursi_baru = pilih_kursi(t["rute"], t["jam"], t["kursi"])
        terisi = ambil_kursi_terisi(t["rute"], t["jam"])
        terisi.discard(t["kursi"])          # kursi lama dikosongkan
        terisi.add(kursi_baru)              # kursi baru diisi
        t["kursi"] = kursi_baru
    else:
        t["nama"] = input_teks("Nama baru: ")
    print("[OK] Tiket diperbarui.")
    cetak_tiket(t)


def batal_tiket():                          # DELETE
    print("\n--- BATALKAN TIKET ---")
    if len(tiket) == 0:
        print("Belum ada tiket.")
        return
    tampil_tabel_tiket(tiket)
    t = cari_tiket(input("\nKode tiket: ").strip().upper())
    if t is None:
        print("  [!] Kode tiket tidak ditemukan.")
    elif input(f"Batalkan {t['kode']} a.n. {t['nama']}? (y/n): ").lower() == "y":
        refund = t["harga"] * 80 // 100     # refund 80%
        ambil_kursi_terisi(t["rute"], t["jam"]).discard(t["kursi"])
        tiket.remove(t)
        print(f"[OK] Tiket dibatalkan. Refund 80%: {rupiah(refund)}")


# ================= PROGRAM UTAMA =================
banner()
while True:
    print("\n===== MENU UTAMA =====")
    print("1. Lihat jadwal & rute")
    print("2. Pesan tiket      (Create)")
    print("3. Lihat tiket      (Read)")
    print("4. Ubah tiket       (Update)")
    print("5. Batalkan tiket   (Delete)")
    print("6. Menu admin (kelola rute)")
    print("0. Keluar")
    menu = input_angka("Pilih menu: ", 0, 6)
    if menu == 1:
        tampil_rute()
    elif menu == 2:
        pesan_tiket()
    elif menu == 3:
        lihat_tiket()
    elif menu == 4:
        ubah_tiket()
    elif menu == 5:
        batal_tiket()
    elif menu == 6:
        menu_admin()
    else:
        print("Terima kasih, selamat jalan!")
        break