riwayat_pemesanan = []
arsip_pemesanan = []
kuota_wisata = {
    "Pantai": 50,
    "Kebun Binatang": 40,
    "Pegunungan": 35
}
KATEGORI_TIKET = ("Anak (< 10 th)", "Dewasa")
nomor_urut_gelang = 1


def minta_angka(pesan):
    while True:
        input_angka = input(pesan).strip()
        try:
            angka = int(input_angka)
            return angka
        except ValueError:
            print("Input harus berupa angka! Silakan ulangi.")


def tampilkan_kuota():
    print("\n--- SISA KUOTA TIKET HARI INI ---")
    print("1. Pantai         : " + str(kuota_wisata["Pantai"]) + " tiket")
    print("2. Kebun Binatang : " + str(kuota_wisata["Kebun Binatang"]) + " tiket")
    print("3. Pegunungan     : " + str(kuota_wisata["Pegunungan"]) + " tiket")


def tampilkan_pesanan_aktif():
    print("\n=== DAFTAR PESANAN AKTIF ===")
    if len(riwayat_pemesanan) == 0:
        print("Belum ada pesanan aktif.")
        return False

    nomor = 1
    for data in riwayat_pemesanan:
        print(
            str(nomor) + ". [" + data["id_gelang"] + "] " + data["nama"] + " | "
            + data["wisata"] + " (" + data["kategori"] + ") | "
            + str(data["jumlah"]) + " tiket | Total: Rp " + str(data["total"])
            + " | Bayar: " + data["metode"] + " | Gelang: " + data["status_gelang"]
            + " | Masuk: " + data["status_masuk"]
        )
        nomor = nomor + 1
    return True


def tampilkan_arsip():
    print("\n=== ARSIP PEMESANAN ===")
    if len(arsip_pemesanan) == 0:
        print("Belum ada pesanan di arsip.")
    else:
        nomor = 1
        for data in arsip_pemesanan:
            print(
                str(nomor) + ". [" + data["id_gelang"] + "] " + data["nama"] + " | "
                + data["wisata"] + " (" + data["kategori"] + ") | "
                + str(data["jumlah"]) + " tiket | Total: Rp " + str(data["total"])
                + " | Status: " + data["status"] + " | Gelang: " + data["status_gelang"]
            )
            nomor = nomor + 1


def pilih_wisata_dan_harga():
    while True:
        print("\nDAFTAR TEMPAT WISATA & KUOTA")
        print("1. Pantai         (Sisa kuota: " + str(kuota_wisata["Pantai"]) + ")")
        print("2. Kebun Binatang (Sisa kuota: " + str(kuota_wisata["Kebun Binatang"]) + ")")
        print("3. Pegunungan     (Sisa kuota: " + str(kuota_wisata["Pegunungan"]) + ")")

        pilihan_wisata = input("Pilih wisata (masukkan nomor 1, 2, atau 3): ").strip().lower()

        if pilihan_wisata == "1" or pilihan_wisata == "pantai":
            wisata = "Pantai"
            harga_anak = 10000
            harga_dewasa = 20000
            break
        elif pilihan_wisata == "2" or pilihan_wisata == "kebun binatang":
            wisata = "Kebun Binatang"
            harga_anak = 8000
            harga_dewasa = 15000
            break
        elif pilihan_wisata == "3" or pilihan_wisata == "pegunungan":
            wisata = "Pegunungan"
            harga_anak = 12000
            harga_dewasa = 25000
            break
        else:
            try:
                angka_wisata = int(pilihan_wisata)
                if angka_wisata < 1 or angka_wisata > 3:
                    print("Pilihan di luar jangkauan! Harus memasukkan nomor 1, 2, atau 3.")
            except ValueError:
                print("Input tidak valid! Harus memasukkan nomor 1, 2, atau 3.")

    while True:
        print("\nKATEGORI TIKET - " + wisata)
        print("1. " + KATEGORI_TIKET[0] + " - Rp " + str(harga_anak))
        print("2. " + KATEGORI_TIKET[1] + "  - Rp " + str(harga_dewasa))

        pilihan_kategori = input("Pilih kategori tiket (1-2 atau anak/dewasa): ").strip().lower()
        kategori = ""

        if pilihan_kategori == "1" or pilihan_kategori == "anak":
            while True:
                usia = minta_angka("Masukkan usia anak (tahun): ")
                if usia <= 0:
                    print("Usia harus lebih dari 0 tahun!")
                elif usia < 10:
                    kategori = KATEGORI_TIKET[0]
                    harga = harga_anak
                    break
                else:
                    print("Usia 10 tahun ke atas masuk kategori " + KATEGORI_TIKET[1] + " (Rp " + str(harga_dewasa) + ").")
                    while True:
                        lanjut = input("Lanjut sebagai tiket " + KATEGORI_TIKET[1] + "? (ya/tidak): ").strip().lower()
                        if lanjut == "ya":
                            kategori = KATEGORI_TIKET[1]
                            harga = harga_dewasa
                            break
                        elif lanjut == "tidak":
                            kategori = ""
                            break
                        else:
                            print("Ketik 'ya' atau 'tidak' saja.")
                    break

            if kategori != "":
                break

        elif pilihan_kategori == "2" or pilihan_kategori == "dewasa":
            kategori = KATEGORI_TIKET[1]
            harga = harga_dewasa
            break
        else:
            print("Pilihan kategori tidak tersedia! Pilih 1-2 atau anak/dewasa.")

    return wisata, kategori, harga


def minta_jumlah_tiket(wisata):
    sisa_kuota = kuota_wisata[wisata]
    if sisa_kuota <= 0:
        print("Maaf, kuota tiket untuk " + wisata + " sudah habis!")
        return 0

    while True:
        jumlah = minta_angka("Masukkan jumlah tiket (maksimal " + str(sisa_kuota) + "): ")
        if jumlah <= 0:
            print("Jumlah tiket minimal 1!")
        elif jumlah > sisa_kuota:
            print("Jumlah tiket melebihi sisa kuota (" + str(sisa_kuota) + " tiket)!")
        else:
            return jumlah


def proses_pembayaran(total):
    while True:
        print("\nTotal pembayaran: Rp " + str(total))
        print("METODE PEMBAYARAN")
        print("1. Cash")
        print("2. QRIS")
        print("3. Transfer Bank")

        metode = input("Pilih metode pembayaran (1/2/3): ").strip()

        if metode == "1":
            metode_bayar = "Cash"
            while True:
                bayar = minta_angka("Masukkan uang pembayaran Cash: Rp ")
                if bayar >= total:
                    kembalian = bayar - total
                    print("Pembayaran Cash berhasil!")
                    return metode_bayar, bayar, kembalian
                else:
                    print("Uang kurang! Minimal bayar Rp " + str(total))

        elif metode == "2":
            metode_bayar = "QRIS"
            print("\nSilakan scan QRIS. Nominal otomatis ditentukan sistem sebesar Rp " + str(total))
            while True:
                konfirmasi = input("Konfirmasi pembayaran QRIS sudah berhasil? (ya/tidak): ").strip().lower()
                if konfirmasi == "ya":
                    bayar = total
                    kembalian = 0
                    print("Pembayaran QRIS berhasil!")
                    return metode_bayar, bayar, kembalian
                elif konfirmasi == "tidak":
                    print("Pembayaran QRIS belum berhasil / dibatalkan. Silakan pilih metode lain.")
                    break
                else:
                    print("Ketik 'ya' atau 'tidak' saja.")

        elif metode == "3":
            metode_bayar = "Transfer Bank"
            print("\nSilakan transfer ke rekening wisata: 1234-5678-90 (Bank Wisata)")
            print("Nominal tagihan otomatis sebesar Rp " + str(total))
            while True:
                konfirmasi = input("Konfirmasi transfer sudah dilakukan? (ya/tidak): ").strip().lower()
                if konfirmasi == "ya":
                    bayar = total
                    kembalian = 0
                    print("Pembayaran Transfer Bank berhasil!")
                    return metode_bayar, bayar, kembalian
                elif konfirmasi == "tidak":
                    print("Pembayaran Transfer Bank belum dilakukan / dibatalkan. Silakan pilih metode lain.")
                    break
                else:
                    print("Ketik 'ya' atau 'tidak' saja.")

        else:
            print("Metode pembayaran tidak valid! Pilih 1, 2, atau 3.")


def tambah_pesanan():
    global nomor_urut_gelang
    print("\n--- TAMBAH PEMESANAN TIKET ---")

    while True:
        nama_input = input("Masukkan nama pengunjung: ").strip()
        if nama_input != "":
            nama = nama_input.title()
            break
        print("Nama pengunjung tidak boleh kosong!")

    wisata, kategori, harga = pilih_wisata_dan_harga()
    jumlah = minta_jumlah_tiket(wisata)
    if jumlah == 0:
        return

    kuota_wisata[wisata] = kuota_wisata[wisata] - jumlah

    id_gelang = "GELANG-" + str(nomor_urut_gelang)
    nomor_urut_gelang = nomor_urut_gelang + 1

    total = harga * jumlah
    metode_bayar, bayar, kembalian = proses_pembayaran(total)

    print("\n===================================")
    print("      STRUK & GELANG TIKET MASUK")
    print("===================================")
    print("ID Gelang        :", id_gelang)
    print("Status Gelang    : Aktif")
    print("Status Masuk     : Belum Masuk")
    print("Nama pengunjung  :", nama)
    print("Tempat wisata    :", wisata)
    print("Kategori tiket   :", kategori)
    print("Harga tiket      : Rp " + str(harga))
    print("Jumlah tiket     :", jumlah)
    print("Total bayar      : Rp " + str(total))
    print("Metode bayar     :", metode_bayar)
    print("Uang bayar       : Rp " + str(bayar))
    print("Kembalian        : Rp " + str(kembalian))
    print("Sisa kuota " + wisata + " : " + str(kuota_wisata[wisata]))
    print("===================================\n")

    data_baru = {
        "id_gelang": id_gelang,
        "status_gelang": "Aktif",
        "status_masuk": "Belum Masuk",
        "nama": nama,
        "wisata": wisata,
        "kategori": kategori,
        "harga": harga,
        "jumlah": jumlah,
        "total": total,
        "metode": metode_bayar,
        "bayar": bayar,
        "kembalian": kembalian,
        "status": "Aktif"
    }
    riwayat_pemesanan.append(data_baru)
    print("Pesanan berhasil disimpan dengan ID Gelang " + id_gelang + "!")


def lihat_pesanan():
    while True:
        print("\n--- MENU LIHAT DATA ---")
        print("1. Lihat Pesanan Aktif")
        print("2. Lihat Arsip Pesanan")
        print("3. Lihat Sisa Kuota Tiket")
        print("4. Kembali ke Menu Utama")

        pilih = minta_angka("Pilih menu (1-4): ")
        if pilih == 1:
            tampilkan_pesanan_aktif()
        elif pilih == 2:
            tampilkan_arsip()
        elif pilih == 3:
            tampilkan_kuota()
        elif pilih == 4:
            break
        else:
            print("Pilihan tidak tersedia!")


def ubah_pesanan():
    print("\n--- UBAH DATA PESANAN ---")
    ada_data = tampilkan_pesanan_aktif()
    if not ada_data:
        return

    nomor_pilih = minta_angka("Pilih nomor pesanan yang ingin diubah: ")
    if nomor_pilih < 1 or nomor_pilih > len(riwayat_pemesanan):
        print("Nomor pesanan tidak ditemukan!")
        return

    indeks = nomor_pilih - 1
    data = riwayat_pemesanan[indeks]

    if data["status_masuk"] == "Sudah Masuk":
        print("Pesanan dengan ID " + data["id_gelang"] + " sudah masuk area wisata dan tidak dapat diubah lagi!")
        return

    print("\nApa yang ingin diubah?")
    print("1. Nama pengunjung")
    print("2. Wisata, kategori, dan jumlah tiket")
    print("3. Batal ubah")

    ubah_menu = minta_angka("Pilih (1-3): ")

    if ubah_menu == 1:
        while True:
            nama_baru = input("Masukkan nama baru: ").strip()
            if nama_baru != "":
                data["nama"] = nama_baru.title()
                print("Nama pengunjung berhasil diperbarui!")
                break
            print("Nama tidak boleh kosong!")

    elif ubah_menu == 2:
        wisata_lama = data["wisata"]
        jumlah_lama = data["jumlah"]
        total_lama = data["total"]

        kuota_wisata[wisata_lama] = kuota_wisata[wisata_lama] + jumlah_lama

        wisata_baru, kategori_baru, harga_baru = pilih_wisata_dan_harga()
        jumlah_baru = minta_jumlah_tiket(wisata_baru)

        if jumlah_baru == 0:
            kuota_wisata[wisata_lama] = kuota_wisata[wisata_lama] - jumlah_lama
            print("Perubahan dibatalkan.")
            return

        kuota_wisata[wisata_baru] = kuota_wisata[wisata_baru] - jumlah_baru

        total_baru = harga_baru * jumlah_baru
        selisih = total_baru - total_lama

        print("\nTotal lama : Rp " + str(total_lama))
        print("Total baru : Rp " + str(total_baru))

        if selisih > 0:
            print("Kekurangan bayar: Rp " + str(selisih))
            metode_baru, bayar_tambahan, kembalian_baru = proses_pembayaran(selisih)
            data["metode"] = metode_baru
            data["bayar"] = data["bayar"] + bayar_tambahan
            data["kembalian"] = kembalian_baru
        elif selisih < 0:
            refund = abs(selisih)
            print("Kelebihan bayar sebelumnya: Rp " + str(refund) + " (dikembalikan ke pengunjung).")
            data["kembalian"] = refund
        else:
            print("Total harga sama, tidak ada tambahan pembayaran.")
            data["kembalian"] = 0

        data["wisata"] = wisata_baru
        data["kategori"] = kategori_baru
        data["harga"] = harga_baru
        data["jumlah"] = jumlah_baru
        data["total"] = total_baru
        print("Data pesanan dan kuota tiket berhasil diperbarui!")

    elif ubah_menu == 3:
        print("Perubahan dibatalkan.")
    else:
        print("Pilihan tidak valid!")


def masuk_wisata():
    print("\n--- KONFIRMASI MASUK WISATA ---")
    ada_data = tampilkan_pesanan_aktif()
    if not ada_data:
        return

    nomor_pilih = minta_angka("Pilih nomor pesanan yang masuk wisata: ")
    if nomor_pilih < 1 or nomor_pilih > len(riwayat_pemesanan):
        print("Nomor pesanan tidak ditemukan!")
        return

    data = riwayat_pemesanan[nomor_pilih - 1]
    if data["status_masuk"] == "Sudah Masuk":
        print("Gelang " + data["id_gelang"] + " sudah tercatat masuk wisata sebelumnya.")
        return

    data["status_masuk"] = "Sudah Masuk"
    print("Pengunjung " + data["nama"] + " (" + data["id_gelang"] + ") tercatat SUDAH MASUK ke " + data["wisata"] + ".")


def keluar_wisata():
    print("\n--- KONFIRMASI KELUAR WISATA ---")
    ada_data = tampilkan_pesanan_aktif()
    if not ada_data:
        return

    nomor_pilih = minta_angka("Pilih nomor pesanan yang pengunjungnya sudah keluar: ")
    if nomor_pilih < 1 or nomor_pilih > len(riwayat_pemesanan):
        print("Nomor pesanan tidak ditemukan!")
        return

    indeks = nomor_pilih - 1
    data = riwayat_pemesanan[indeks]

    if data["status_masuk"] == "Belum Masuk":
        print("Pengunjung ini belum tercatat masuk ke area wisata!")
        return

    while True:
        yakin = input("Konfirmasi pengunjung " + data["nama"] + " keluar area wisata? (ya/tidak): ").strip().lower()
        if yakin == "ya":
            pesanan_selesai = riwayat_pemesanan.pop(indeks)

            pesanan_selesai["status_gelang"] = "Selesai"
            pesanan_selesai["status"] = "Selesai (Sudah Keluar)"

            arsip_pemesanan.append(pesanan_selesai)

            print("Pengunjung " + pesanan_selesai["nama"] + " (" + pesanan_selesai["id_gelang"] + ") telah keluar. Gelang dinonaktifkan dan data dipindahkan ke arsip.")
            break
        elif yakin == "tidak":
            print("Konfirmasi keluar dibatalkan.")
            break
        else:
            print("Ketik 'ya' atau 'tidak' saja.")


def hapus_pesanan():
    print("\n--- BATALKAN / HAPUS PESANAN ---")
    ada_data = tampilkan_pesanan_aktif()
    if not ada_data:
        return

    nomor_pilih = minta_angka("Pilih nomor pesanan yang ingin dibatalkan: ")
    if nomor_pilih < 1 or nomor_pilih > len(riwayat_pemesanan):
        print("Nomor pesanan tidak ditemukan!")
        return

    indeks = nomor_pilih - 1
    data = riwayat_pemesanan[indeks]
    if data["status_masuk"] == "Sudah Masuk":
        print("Pesanan yang sudah masuk area wisata tidak dapat dibatalkan!")
        return

    while True:
        yakin = input("Yakin ingin membatalkan pesanan ini? (ya/tidak): ").strip().lower()
        if yakin == "ya":
            pesanan_batal = riwayat_pemesanan.pop(indeks)
            wisata_batal = pesanan_batal["wisata"]
            jumlah_batal = pesanan_batal["jumlah"]

            kuota_wisata[wisata_batal] = kuota_wisata[wisata_batal] + jumlah_batal
            pesanan_batal["status"] = "Diarsipkan (Dibatalkan)"
            pesanan_batal["status_gelang"] = "Nonaktif / Dibatalkan"
            arsip_pemesanan.append(pesanan_batal)
            print("Pesanan dipindahkan ke arsip, gelang dinonaktifkan, dan kuota dikembalikan!")
            break
        elif yakin == "tidak":
            print("Pembatalan dibatalkan.")
            break
        else:
            print("Ketik 'ya' atau 'tidak' saja.")


while True:
    print("\n===================================")
    print("     SISTEM PEMESANAN TIKET WISATA")
    print("===================================")
    print("1. Tambah Pemesanan")
    print("2. Lihat Pesanan, Arsip & Kuota")
    print("3. Ubah Pesanan")
    print("4. Hapus / Arsipkan Pesanan")
    print("5. Konfirmasi Masuk Wisata")
    print("6. Konfirmasi Keluar Wisata")
    print("7. Keluar Program")

    menu = minta_angka("Pilih menu (1-7): ")

    if menu == 1:
        tambah_pesanan()
    elif menu == 2:
        lihat_pesanan()
    elif menu == 3:
        ubah_pesanan()
    elif menu == 4:
        hapus_pesanan()
    elif menu == 5:
        masuk_wisata()
    elif menu == 6:
        keluar_wisata()
    elif menu == 7:
        print("\nTerima kasih sudah berkunjung!")
        tampilkan_pesanan_aktif()
        tampilkan_arsip()
        tampilkan_kuota()
        break
    else:
        print("Menu tidak tersedia! Silakan pilih 1 sampai 7.")