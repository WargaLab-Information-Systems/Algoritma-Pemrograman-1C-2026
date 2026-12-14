# PENYIMPANAN (MEMORI)
DATA = {
    "sekolah": [
        {"id": 1, "nama": "SMKN 2", "alamat": "Telang", "jumlah_siswa": 851}, 
        {"id": 2, "nama": "SMKN 4", "alamat": "Telang", "jumlah_siswa": 689}
    ],
    "bahan": [
        {"id": 1, "nama": "Beras", "satuan": "kg", "stok": 500, "stok_minimum": 50},
        {"id": 2, "nama": "Ayam", "satuan": "kg", "stok": 120, "stok_minimum": 20},
        {"id": 3, "nama": "Telur", "satuan": "kg", "stok": 80, "stok_minimum": 10},
        {"id": 4, "nama": "Tempe", "satuan": "kg", "stok": 60, "stok_minimum": 10},
        {"id": 5, "nama": "Bayam", "satuan": "kg", "stok": 40, "stok_minimum": 8},
        {"id": 6, "nama": "Wortel", "satuan": "kg", "stok": 35, "stok_minimum": 8},
        {"id": 7, "nama": "Susu", "satuan": "liter", "stok": 200, "stok_minimum": 30},
        {"id": 8, "nama": "Pisang", "satuan": "kg", "stok": 90, "stok_minimum": 15},
        {"id": 9, "nama": "Minyak goreng", "satuan": "liter", "stok": 25, "stok_minimum": 5},
        {"id": 10, "nama": "Garam", "satuan": "kg", "stok": 3, "stok_minimum": 5},
    ],
    "menu": [
        {"id": 1, "nama": "Nasi Ayam Bayam", "kalori": 650, "protein": 28, "karbo": 80, "lemak": 18,
         "biaya_per_porsi": 15000,
         "resep": [{"bahan_id": 1, "jumlah": 0.1}, {"bahan_id": 2, "jumlah": 0.08},
                   {"bahan_id": 5, "jumlah": 0.05}, {"bahan_id": 9, "jumlah": 0.01}]},
        {"id": 2, "nama": "Nasi Telur Tempe Wortel", "kalori": 600, "protein": 22, "karbo": 78, "lemak": 15,
         "biaya_per_porsi": 13000,
         "resep": [{"bahan_id": 1, "jumlah": 0.1}, {"bahan_id": 3, "jumlah": 0.06},
                   {"bahan_id": 4, "jumlah": 0.05}, {"bahan_id": 6, "jumlah": 0.04},
                   {"bahan_id": 9, "jumlah": 0.01}]},
        {"id": 3, "nama": "Nasi Ayam Susu Pisang", "kalori": 700, "protein": 30, "karbo": 85, "lemak": 20,
         "biaya_per_porsi": 16000,
         "resep": [{"bahan_id": 1, "jumlah": 0.1}, {"bahan_id": 2, "jumlah": 0.07},
                   {"bahan_id": 7, "jumlah": 0.2}, {"bahan_id": 8, "jumlah": 0.1}]},
        {"id": 4, "nama": "Bubur Sayur", "kalori": 420, "protein": 10, "karbo": 70, "lemak": 6,
         "biaya_per_porsi": 9000,
         "resep": [{"bahan_id": 1, "jumlah": 0.05}, {"bahan_id": 6, "jumlah": 0.05},
                   {"bahan_id": 5, "jumlah": 0.03}]},
    ],
    "distribusi": [
        {"id": 1, "tanggal": "2026-11-23", "sekolah_id": 1, "menu_id": 1, "porsi": 851,
         "total_biaya": 12765000, "status": "Selesai", "ompreng_kembali": 800},
        {"id": 2, "tanggal": "2026-11-24", "sekolah_id": 2, "menu_id": 2, "porsi": 689,
         "total_biaya": 8957000, "status": "Selesai", "ompreng_kembali": 689},
        {"id": 3, "tanggal": "2026-11-25", "sekolah_id": 1, "menu_id": 3, "porsi": 851,
         "total_biaya": 13616000, "status": "Direncanakan", "ompreng_kembali": 0},
        {"id": 4, "tanggal": "2026-11-26", "sekolah_id": 2, "menu_id": 1, "porsi": 689,
         "total_biaya": 10335000, "status": "Direncanakan", "ompreng_kembali": 0},
        {"id": 5, "tanggal": "2026-11-20", "sekolah_id": 1, "menu_id": 4, "porsi": 851,
         "total_biaya": 7659000, "status": "Dibatalkan", "ompreng_kembali": 0},
    ],
    "jadwal": [
        {"id": 1, "tanggal": "2026-11-23", "menu_id": 1},
        {"id": 2, "tanggal": "2026-11-24", "menu_id": 2},
        {"id": 3, "tanggal": "2026-11-25", "menu_id": 3},
        {"id": 4, "tanggal": "2026-11-26", "menu_id": 1},
        {"id": 5, "tanggal": "2026-11-27", "menu_id": 4},
    ],
    "tester": [
        {"id": 1, "tanggal": "2026-11-22", "menu_id": 1, "penguji": "Bu Rina", "sekolah_id": 1,
         "hasil": "Layak", "catatan": "Ayam matang sempurna, rasa pas"},
        {"id": 2, "tanggal": "2026-11-22", "menu_id": 2, "penguji": "Pak Budi", "sekolah_id": 2,
         "hasil": "Layak", "catatan": "Sayur segar, porsi cukup"},
        {"id": 3, "tanggal": "2026-11-24", "menu_id": 3, "penguji": "Bu Rina", "sekolah_id": 1,
         "hasil": "Layak", "catatan": "Susu dingin, pisang matang"},
        {"id": 4, "tanggal": "2026-11-24", "menu_id": 4, "penguji": "Pak Budi", "sekolah_id": 2,
         "hasil": "Tidak layak", "catatan": "Gizi kurang, tambahkan lauk protein"},
    ],
}

NAMA_DATA = {
    "sekolah": "Sekolah",
    "bahan": "Bahan",
    "menu": "Menu",
    "distribusi": "Distribusi",
    "jadwal": "Jadwal",
    "tester": "Catatan tester",
}

def load(nama):
    return DATA[nama]

def save(nama, data):
    DATA[nama] = data

def next_id(items):
    terbesar = 0
    for i in items:
        if i["id"] > terbesar:
            terbesar = i["id"]
    return terbesar + 1

# SERVICE
MIN_KALORI = 500
MIN_PROTEIN = 15

STATUS_RENCANA = "Direncanakan"
STATUS_SELESAI = "Selesai"
STATUS_BATAL = "Dibatalkan"

HASIL_LAYAK = "Layak"
HASIL_TIDAK = "Tidak layak"
HASIL_PILIHAN = (HASIL_LAYAK, HASIL_TIDAK)  

def _cari(items, id_):
    for i in items:
        if i["id"] == id_:
            return i
    return None

def ambil(nama, id_):
    """Ambil satu data berdasarkan ID, atau error bila tidak ada."""
    item = _cari(load(nama), id_)
    if not item:
        raise ValueError(f"{NAMA_DATA[nama]} tidak ditemukan.")
    return item

def _validasi_nama(nama):
    nama = nama.strip()
    if not nama:
        raise ValueError("Nama tidak boleh kosong.")
    return nama

def _nama_sudah_ada(items, nama, kecuali_id=None):
    """True bila nama (tanpa membedakan huruf besar/kecil) sudah dipakai item lain."""
    for i in items:
        if i["id"] != kecuali_id and i["nama"].lower() == nama.lower():
            return True
    return False

def _validasi_tanggal(teks):
    teks = teks.strip()
    bagian = teks.split("-")
    if len(bagian) != 3:
        raise ValueError("Format tanggal harus YYYY-MM-DD.")
    semua_angka = True
    for b in bagian:
        if not b.isdigit():
            semua_angka = False
            break
    if not semua_angka or len(bagian[0]) != 4 or len(bagian[1]) > 2 or len(bagian[2]) > 2:
        raise ValueError("Format tanggal harus YYYY-MM-DD.")
    tahun, bulan, hari = int(bagian[0]), int(bagian[1]), int(bagian[2])
    hari_per_bulan = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if (tahun % 4 == 0 and tahun % 100 != 0) or tahun % 400 == 0:
        hari_per_bulan[1] = 29
    if tahun < 1 or bulan < 1 or bulan > 12 or hari < 1 or hari > hari_per_bulan[bulan - 1]:
        raise ValueError("Format tanggal harus YYYY-MM-DD.")
    return f"{tahun:04d}-{bulan:02d}-{hari:02d}"

def jumlahkan(daftar, kunci):
    """Menjumlahkan nilai 'kunci' dari semua dictionary dalam daftar (rekursif)."""
    if len(daftar) == 0:
        return 0
    return daftar[0][kunci] + jumlahkan(daftar[1:], kunci)

# Sekolah
def tambah_sekolah(nama, alamat, jumlah_siswa):
    nama = _validasi_nama(nama)
    if jumlah_siswa <= 0:
        raise ValueError("Jumlah siswa harus lebih dari 0.")
    data = load("sekolah")
    if _nama_sudah_ada(data, nama):
        raise ValueError("Sekolah dengan nama tersebut sudah ada.")
    item = {"id": next_id(data), "nama": nama,
            "alamat": alamat.strip(), "jumlah_siswa": jumlah_siswa}
    data.append(item)
    save("sekolah", data)
    return item

def daftar_sekolah():
    return load("sekolah")

def ubah_sekolah(id_, nama, alamat, jumlah_siswa):
    nama = _validasi_nama(nama)
    if jumlah_siswa <= 0:
        raise ValueError("Jumlah siswa harus lebih dari 0.")
    data = load("sekolah")
    s = _cari(data, id_)
    if not s:
        raise ValueError("Sekolah tidak ditemukan.")
    if _nama_sudah_ada(data, nama, id_):
        raise ValueError("Sekolah dengan nama tersebut sudah ada.")
    s["nama"] = nama
    s["alamat"] = alamat.strip()
    s["jumlah_siswa"] = jumlah_siswa
    save("sekolah", data)
    return s

def hapus_sekolah(id_):
    data = load("sekolah")
    if not _cari(data, id_):
        raise ValueError("Sekolah tidak ditemukan.")
    for d in load("distribusi"):
        if d["sekolah_id"] == id_:
            raise ValueError("Sekolah sudah memiliki riwayat distribusi, tidak bisa dihapus.")
    for t in load("tester"):
        if t["sekolah_id"] == id_:
            raise ValueError("Sekolah sudah punya catatan tester, tidak bisa dihapus.")
    baru = []
    for s in data:
        if s["id"] != id_:
            baru.append(s)
    save("sekolah", baru)

# ========== Bahan baku ==========
def tambah_bahan(nama, satuan, stok, stok_minimum):
    nama = _validasi_nama(nama)
    if stok < 0 or stok_minimum < 0:
        raise ValueError("Stok tidak boleh negatif.")
    data = load("bahan")
    for b in data:
        if b["nama"].lower() == nama.lower():
            raise ValueError("Bahan dengan nama tersebut sudah ada.")
    item = {"id": next_id(data), "nama": nama,
            "satuan": satuan.strip() or "kg",
            "stok": stok, "stok_minimum": stok_minimum}
    data.append(item)
    save("bahan", data)
    return item

def daftar_bahan():
    return load("bahan")

def ubah_bahan(id_, nama, satuan, stok_minimum):
    """Ubah nama, satuan, dan stok minimum bahan (stok diubah lewat ubah_stok)."""
    nama = _validasi_nama(nama)
    if stok_minimum < 0:
        raise ValueError("Stok minimum tidak boleh negatif.")
    data = load("bahan")
    bahan = _cari(data, id_)
    if not bahan:
        raise ValueError("Bahan tidak ditemukan.")
    for b in data:
        if b["id"] != id_ and b["nama"].lower() == nama.lower():
            raise ValueError("Bahan dengan nama tersebut sudah ada.")
    bahan["nama"] = nama
    bahan["satuan"] = satuan.strip() or "kg"
    bahan["stok_minimum"] = stok_minimum
    save("bahan", data)
    return bahan

def hapus_bahan(id_):
    data = load("bahan")
    if not _cari(data, id_):
        raise ValueError("Bahan tidak ditemukan.")
    for m in load("menu"):
        for r in m["resep"]:
            if r["bahan_id"] == id_:
                raise ValueError("Bahan dipakai pada resep menu, tidak bisa dihapus.")
    baru = []
    for b in data:
        if b["id"] != id_:
            baru.append(b)
    save("bahan", baru)

def ubah_stok(id_, jumlah):
    """Tambah (jumlah positif) atau kurangi (jumlah negatif) stok bahan."""
    data = load("bahan")
    bahan = _cari(data, id_)
    if not bahan:
        raise ValueError("Bahan tidak ditemukan.")
    if round(bahan["stok"] + jumlah, 3) < 0:
        raise ValueError("Stok tidak mencukupi.")
    bahan["stok"] = round(bahan["stok"] + jumlah, 3) + 0 
    save("bahan", data)
    return bahan

def bahan_menipis():
    hasil = []
    for b in daftar_bahan():
        if b["stok"] <= b["stok_minimum"]:
            hasil.append(b)
    return hasil

def matriks_stok():
    """List 2 dimensi [nama, stok, minimum, status]; diakses [baris][kolom]."""
    matriks = []
    for b in daftar_bahan():
        status = "Menipis" if b["stok"] <= b["stok_minimum"] else "Aman"
        matriks.append([b["nama"], b["stok"], b["stok_minimum"], status])
    matriks.sort(key=lambda baris: baris[1])  
    return matriks

def id_bahan_menu(menu):
    """Himpunan (set) ID bahan yang dipakai pada resep sebuah menu."""
    hasil = set()
    for r in menu["resep"]:
        hasil.add(r["bahan_id"])
    return hasil

def bahan_belum_dipakai():
    """Bahan yang belum dipakai di resep menu mana pun (selisih dua set)."""
    semua = set()
    for b in daftar_bahan():
        semua.add(b["id"])
    dipakai = set()
    for m in daftar_menu():
        dipakai = dipakai | id_bahan_menu(m)  
    selisih = semua - dipakai  
    hasil = []
    for b in daftar_bahan():
        if b["id"] in selisih:
            hasil.append(b)
    return hasil

# ========== Menu makanan ==========
def _validasi_resep(resep):
    if len(resep) == 0:
        raise ValueError("Resep harus berisi minimal satu bahan.")
    ids_bahan = set()
    for b in daftar_bahan():
        ids_bahan.add(b["id"])
    sudah = set()
    for r in resep:
        if r["bahan_id"] not in ids_bahan:
            raise ValueError(f"Bahan ID {r['bahan_id']} tidak ditemukan.")
        if r["bahan_id"] in sudah:
            raise ValueError(f"Bahan ID {r['bahan_id']} muncul lebih dari sekali pada resep.")
        sudah.add(r["bahan_id"])
        if r["jumlah"] <= 0:
            raise ValueError("Jumlah bahan per porsi harus lebih dari 0.")

def tambah_menu(nama, kalori, protein, karbo, lemak, biaya_per_porsi, resep):
    """resep: list of {"bahan_id": int, "jumlah": float} (per porsi)."""
    nama = _validasi_nama(nama)
    if min(kalori, protein, karbo, lemak, biaya_per_porsi) < 0:
        raise ValueError("Nilai gizi dan biaya tidak boleh negatif.")
    _validasi_resep(resep)
    data = load("menu")
    if _nama_sudah_ada(data, nama):
        raise ValueError("Menu dengan nama tersebut sudah ada.")
    item = {"id": next_id(data), "nama": nama, "kalori": kalori,
            "protein": protein, "karbo": karbo, "lemak": lemak,
            "biaya_per_porsi": biaya_per_porsi, "resep": resep}
    data.append(item)
    save("menu", data)
    return item

def daftar_menu():
    return load("menu")

def ubah_menu(id_, nama, kalori, protein, karbo, lemak, biaya_per_porsi, resep=None):
    """Ubah data menu. Bila resep None, resep lama tidak diubah."""
    nama = _validasi_nama(nama)
    if min(kalori, protein, karbo, lemak, biaya_per_porsi) < 0:
        raise ValueError("Nilai gizi dan biaya tidak boleh negatif.")
    if resep is not None:
        _validasi_resep(resep)
    data = load("menu")
    m = _cari(data, id_)
    if not m:
        raise ValueError("Menu tidak ditemukan.")
    if _nama_sudah_ada(data, nama, id_):
        raise ValueError("Menu dengan nama tersebut sudah ada.")
    m["nama"] = nama
    m["kalori"] = kalori
    m["protein"] = protein
    m["karbo"] = karbo
    m["lemak"] = lemak
    m["biaya_per_porsi"] = biaya_per_porsi
    if resep is not None:
        m["resep"] = resep
    save("menu", data)
    return m

def evaluasi_gizi(menu):
    """Kembalikan daftar peringatan bila gizi menu di bawah standar."""
    catatan = []
    if menu["kalori"] < MIN_KALORI:
        catatan.append(f"Kalori {menu['kalori']} < standar {MIN_KALORI} kkal")
    if menu["protein"] < MIN_PROTEIN:
        catatan.append(f"Protein {menu['protein']} g < standar {MIN_PROTEIN} g")
    return catatan

def hapus_menu(id_):
    data = load("menu")
    if not _cari(data, id_):
        raise ValueError("Menu tidak ditemukan.")
    for d in load("distribusi"):
        if d["menu_id"] == id_:
            raise ValueError("Menu sudah dipakai pada distribusi, tidak bisa dihapus.")
    for j in load("jadwal"):
        if j["menu_id"] == id_:
            raise ValueError("Menu sudah dipakai pada menu harian, tidak bisa dihapus.")
    for t in load("tester"):
        if t["menu_id"] == id_:
            raise ValueError("Menu sudah punya catatan tester, tidak bisa dihapus.")
    baru = []
    for m in data:
        if m["id"] != id_:
            baru.append(m)
    save("menu", baru)

# Menu harian (makanan per hari)
def tambah_jadwal(tanggal, menu_id):
    tanggal = _validasi_tanggal(tanggal)
    if not _cari(daftar_menu(), menu_id):
        raise ValueError("Menu tidak ditemukan.")
    data = load("jadwal")
    for j in data:
        if j["tanggal"] == tanggal:
            raise ValueError("Tanggal tersebut sudah punya menu. Gunakan menu Ubah.")
    item = {"id": next_id(data), "tanggal": tanggal, "menu_id": menu_id}
    data.append(item)
    save("jadwal", data)
    return item

def daftar_jadwal():
    return sorted(load("jadwal"), key=lambda j: j["tanggal"])

def ubah_jadwal(id_, menu_id):
    data = load("jadwal")
    j = _cari(data, id_)
    if not j:
        raise ValueError("Jadwal tidak ditemukan.")
    if not _cari(daftar_menu(), menu_id):
        raise ValueError("Menu tidak ditemukan.")
    j["menu_id"] = menu_id
    save("jadwal", data)
    return j

def hapus_jadwal(id_):
    data = load("jadwal")
    if not _cari(data, id_):
        raise ValueError("Jadwal tidak ditemukan.")
    baru = []
    for j in data:
        if j["id"] != id_:
            baru.append(j)
    save("jadwal", baru)

def rekap_per_hari():
    """Rekap distribusi selesai per tanggal: jumlah distribusi, porsi, biaya."""
    rekap = {}
    for d in daftar_distribusi():
        if d["status"] != STATUS_SELESAI:
            continue
        if d["tanggal"] not in rekap:
            rekap[d["tanggal"]] = {"distribusi": 0, "porsi": 0, "biaya": 0}
        rekap[d["tanggal"]]["distribusi"] += 1
        rekap[d["tanggal"]]["porsi"] += d["porsi"]
        rekap[d["tanggal"]]["biaya"] += d["total_biaya"]
    hasil = []
    for tgl in sorted(rekap):
        r = rekap[tgl]
        hasil.append({"tanggal": tgl, "distribusi": r["distribusi"],
                      "porsi": r["porsi"], "biaya": r["biaya"]})
    return hasil

# Tester makanan
def _validasi_tester(tanggal, menu_id, penguji, sekolah_id, hasil):
    tanggal = _validasi_tanggal(tanggal)
    penguji = _validasi_nama(penguji)
    if not _cari(daftar_menu(), menu_id):
        raise ValueError("Menu tidak ditemukan.")
    if not _cari(daftar_sekolah(), sekolah_id):
        raise ValueError("Sekolah tidak ditemukan.")
    if hasil not in HASIL_PILIHAN:
        raise ValueError("Hasil tester harus Layak atau Tidak layak.")
    return tanggal, penguji

def tambah_tester(tanggal, menu_id, penguji, sekolah_id, hasil, catatan):
    tanggal, penguji = _validasi_tester(tanggal, menu_id, penguji, sekolah_id, hasil)
    data = load("tester")
    item = {"id": next_id(data), "tanggal": tanggal, "menu_id": menu_id,
            "penguji": penguji, "sekolah_id": sekolah_id,
            "hasil": hasil, "catatan": catatan.strip()}
    data.append(item)
    save("tester", data)
    return item

def daftar_tester():
    return load("tester")

def ubah_tester(id_, tanggal, menu_id, penguji, sekolah_id, hasil, catatan):
    tanggal, penguji = _validasi_tester(tanggal, menu_id, penguji, sekolah_id, hasil)
    data = load("tester")
    t = _cari(data, id_)
    if not t:
        raise ValueError("Catatan tester tidak ditemukan.")
    t["tanggal"] = tanggal
    t["menu_id"] = menu_id
    t["penguji"] = penguji
    t["sekolah_id"] = sekolah_id
    t["hasil"] = hasil
    t["catatan"] = catatan.strip()
    save("tester", data)
    return t

def hapus_tester(id_):
    data = load("tester")
    if not _cari(data, id_):
        raise ValueError("Catatan tester tidak ditemukan.")
    baru = []
    for t in data:
        if t["id"] != id_:
            baru.append(t)
    save("tester", baru)

# Distribusi
def buat_distribusi(tanggal, sekolah_id, menu_id, porsi):
    tanggal = _validasi_tanggal(tanggal)
    sekolah = _cari(daftar_sekolah(), sekolah_id)
    menu = _cari(daftar_menu(), menu_id)
    if not sekolah:
        raise ValueError("Sekolah tidak ditemukan.")
    if not menu:
        raise ValueError("Menu tidak ditemukan.")
    if porsi <= 0:
        raise ValueError("Jumlah porsi harus lebih dari 0.")
    data = load("distribusi")
    item = {"id": next_id(data), "tanggal": tanggal,
            "sekolah_id": sekolah_id, "menu_id": menu_id, "porsi": porsi,
            "total_biaya": porsi * menu["biaya_per_porsi"],
            "status": STATUS_RENCANA, "ompreng_kembali": 0}
    data.append(item)
    save("distribusi", data)
    return item

def daftar_distribusi():
    return load("distribusi")

def ubah_distribusi(id_, tanggal, sekolah_id, menu_id, porsi):
    """Ubah distribusi yang masih berstatus Direncanakan."""
    data = load("distribusi")
    d = _cari(data, id_)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    if d["status"] != STATUS_RENCANA:
        raise ValueError("Hanya distribusi berstatus Direncanakan yang bisa diubah.")
    tanggal = _validasi_tanggal(tanggal)
    if not _cari(daftar_sekolah(), sekolah_id):
        raise ValueError("Sekolah tidak ditemukan.")
    menu = _cari(daftar_menu(), menu_id)
    if not menu:
        raise ValueError("Menu tidak ditemukan.")
    if porsi <= 0:
        raise ValueError("Jumlah porsi harus lebih dari 0.")
    d["tanggal"] = tanggal
    d["sekolah_id"] = sekolah_id
    d["menu_id"] = menu_id
    d["porsi"] = porsi
    d["total_biaya"] = porsi * menu["biaya_per_porsi"]
    save("distribusi", data)
    return d

def hapus_distribusi(id_):
    data = load("distribusi")
    d = _cari(data, id_)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    if d["status"] == STATUS_SELESAI:
        raise ValueError("Distribusi yang sudah selesai tidak bisa dihapus.")
    baru = []
    for x in data:
        if x["id"] != id_:
            baru.append(x)
    save("distribusi", baru)

def kebutuhan_bahan(menu, porsi):
    hasil = {}
    for r in menu["resep"]:
        hasil[r["bahan_id"]] = hasil.get(r["bahan_id"], 0) + r["jumlah"] * porsi
    return hasil

def cek_kebutuhan_bahan(distribusi_id):
    """Daftar kebutuhan bahan baku sebuah distribusi beserta stok yang tersedia."""
    d = _cari(load("distribusi"), distribusi_id)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    menu = _cari(daftar_menu(), d["menu_id"])
    bahan = load("bahan")
    hasil = []
    for bid, perlu in kebutuhan_bahan(menu, d["porsi"]).items():
        b = _cari(bahan, bid)
        nama = b["nama"] if b else f"ID {bid}"
        satuan = b["satuan"] if b else ""
        tersedia = b["stok"] if b else 0
        hasil.append({"bahan": nama, "satuan": satuan, "butuh": perlu,
                      "tersedia": tersedia, "cukup": round(tersedia, 3) >= round(perlu, 3)})
    return hasil

def selesaikan_distribusi(id_):
    """Tandai selesai dan kurangi stok bahan sesuai resep."""
    distribusi = load("distribusi")
    d = _cari(distribusi, id_)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    if d["status"] != STATUS_RENCANA:
        raise ValueError(f"Distribusi berstatus {d['status']}, tidak bisa diselesaikan.")
    menu = _cari(daftar_menu(), d["menu_id"])
    bahan = load("bahan")
    kebutuhan = kebutuhan_bahan(menu, d["porsi"])
    # Cek semua stok dulu sebelum mengurangi (agar tidak setengah jalan)
    kurang = []
    for bid, perlu in kebutuhan.items():
        b = _cari(bahan, bid)
        if b is None or round(b["stok"], 3) < round(perlu, 3):
            nama = b["nama"] if b else f"ID {bid}"
            tersedia = b["stok"] if b else 0
            kurang.append(f"{nama} (butuh {perlu:g}, tersedia {tersedia:g})")
    if kurang:
        raise ValueError("Stok tidak cukup: " + "; ".join(kurang))
    for bid, perlu in kebutuhan.items():
        b = _cari(bahan, bid)
        b["stok"] = round(b["stok"] - perlu, 3) + 0 
    d["status"] = STATUS_SELESAI
    save("bahan", bahan)
    save("distribusi", distribusi)
    return d

def batalkan_distribusi(id_):
    distribusi = load("distribusi")
    d = _cari(distribusi, id_)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    if d["status"] != STATUS_RENCANA:
        raise ValueError("Hanya distribusi berstatus Direncanakan yang bisa dibatalkan.")
    d["status"] = STATUS_BATAL
    save("distribusi", distribusi)
    return d

# Pengembalian ompreng
def daftar_ompreng():
    """Status ompreng untuk semua distribusi yang sudah selesai."""
    hasil = []
    for d in daftar_distribusi():
        if d["status"] == STATUS_SELESAI:
            s = _cari(daftar_sekolah(), d["sekolah_id"])
            hasil.append({"id": d["id"], "tanggal": d["tanggal"],
                          "sekolah": s["nama"] if s else "?",
                          "dikirim": d["porsi"], "kembali": d["ompreng_kembali"],
                          "sisa": d["porsi"] - d["ompreng_kembali"]})
    return hasil

def kembalikan_ompreng(id_, jumlah):
    distribusi = load("distribusi")
    d = _cari(distribusi, id_)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    if d["status"] != STATUS_SELESAI:
        raise ValueError("Ompreng hanya bisa dicatat untuk distribusi berstatus Selesai.")
    if jumlah <= 0:
        raise ValueError("Jumlah ompreng harus lebih dari 0.")
    sisa = d["porsi"] - d["ompreng_kembali"]
    if jumlah > sisa:
        raise ValueError(f"Jumlah melebihi ompreng yang belum kembali (sisa {sisa}).")
    d["ompreng_kembali"] += jumlah
    save("distribusi", distribusi)
    return d

def koreksi_ompreng(id_, jumlah):
    """Ganti jumlah ompreng yang sudah kembali (0 sampai jumlah dikirim)."""
    distribusi = load("distribusi")
    d = _cari(distribusi, id_)
    if not d:
        raise ValueError("Distribusi tidak ditemukan.")
    if d["status"] != STATUS_SELESAI:
        raise ValueError("Ompreng hanya bisa dicatat untuk distribusi berstatus Selesai.")
    if jumlah < 0 or jumlah > d["porsi"]:
        raise ValueError(f"Jumlah ompreng kembali harus antara 0 dan {d['porsi']}.")
    d["ompreng_kembali"] = jumlah
    save("distribusi", distribusi)
    return d

# Laporan
def rata_biaya_per_porsi(total_biaya, total_porsi):
    try:
        return total_biaya / total_porsi
    except ZeroDivisionError:
        return 0

def laporan_ringkasan():
    sekolah = daftar_sekolah()
    distribusi = daftar_distribusi()
    selesai = []
    direncanakan = 0
    for d in distribusi:
        if d["status"] == STATUS_SELESAI:
            selesai.append(d)
        elif d["status"] == STATUS_RENCANA:
            direncanakan += 1
        else:
            pass 
    rekap = {}
    total_porsi = 0
    total_biaya = 0
    ompreng_kembali = 0
    for d in selesai:
        if d["sekolah_id"] not in rekap:
            rekap[d["sekolah_id"]] = {"porsi": 0, "biaya": 0}
        rekap[d["sekolah_id"]]["porsi"] += d["porsi"]
        rekap[d["sekolah_id"]]["biaya"] += d["total_biaya"]
        total_porsi += d["porsi"]
        total_biaya += d["total_biaya"]
        ompreng_kembali += d["ompreng_kembali"]
    per_sekolah = []
    for s in sekolah:
        r = rekap.get(s["id"], {"porsi": 0, "biaya": 0})
        per_sekolah.append({"sekolah": s["nama"], "porsi": r["porsi"], "biaya": r["biaya"]})
    return {
        "jumlah_sekolah": len(sekolah),
        "total_siswa": jumlahkan(sekolah, "jumlah_siswa"),
        "jumlah_menu": len(daftar_menu()),
        "distribusi_direncanakan": direncanakan,
        "distribusi_selesai": len(selesai),
        "total_porsi": total_porsi,
        "total_biaya": total_biaya,
        "rata_biaya_porsi": rata_biaya_per_porsi(total_biaya, total_porsi),
        "ompreng_dikirim": total_porsi,
        "ompreng_kembali": ompreng_kembali,
        "ompreng_belum_kembali": total_porsi - ompreng_kembali,
        "per_sekolah": per_sekolah,
        "bahan_menipis": bahan_menipis(),
    }

# TAMPILAN (MENU)
def rp(n):
    return "Rp{:,.0f}".format(n).replace(",", ".")

def garis(n=70):
    print("-" * n)

def judul(teks):
    print()
    garis()
    print(teks.upper())
    garis()

def tabel(header, baris):
    if not baris:
        print("(belum ada data)")
        return
    lebar = []
    for i in range(len(header)):
        terpanjang = len(str(header[i]))
        for r in baris:
            if len(str(r[i])) > terpanjang:
                terpanjang = len(str(r[i]))
        lebar.append(terpanjang)
    kepala = []
    garis_bawah = []
    for i in range(len(header)):
        kepala.append(str(header[i]).ljust(lebar[i]))
        garis_bawah.append("-" * lebar[i])
    print("  ".join(kepala))
    print("  ".join(garis_bawah))
    for r in baris:
        isi = []
        for i in range(len(r)):
            isi.append(str(r[i]).ljust(lebar[i]))
        print("  ".join(isi))

# Input dengan validasi
def input_teks(prompt, default=None):
    if default:
        s = input(f"{prompt} [{default}]: ").strip()
    else:
        s = input(f"{prompt}: ").strip()
    return s or (default or "")

def input_wajib(prompt):
    """Teks yang tidak boleh kosong; diulang sampai diisi."""
    while True:
        s = input(f"{prompt}: ").strip()
        if s:
            return s
        print("  ! Tidak boleh kosong.")

def input_angka(prompt, tipe=float, minimal=None, default=None, maksimal=None):
    """Angka yang diulang sampai valid dan berada dalam batas yang diminta."""
    if default is not None:
        prompt = f"{prompt} [{default:g}]"
    while True:
        s = input(f"{prompt}: ").strip()
        if s == "" and default is not None:
            return default
        try:
            nilai = tipe(s.replace(",", "."))
        except ValueError:
            print("  ! Masukkan angka yang valid.")
            continue
        if nilai != nilai or nilai == float("inf") or nilai == float("-inf"):
            print("  ! Masukkan angka yang valid.")
        elif minimal is not None and nilai < minimal:
            print(f"  ! Nilai tidak boleh kurang dari {minimal:g}.")
        elif maksimal is not None and nilai > maksimal:
            print(f"  ! Nilai tidak boleh lebih dari {maksimal:g}.")
        else:
            return nilai

def input_tanggal(prompt, default=None):
    """Tanggal YYYY-MM-DD yang diulang sampai valid."""
    while True:
        if default:
            s = input(f"{prompt} (YYYY-MM-DD) [{default}]: ").strip()
        else:
            s = input(f"{prompt} (YYYY-MM-DD): ").strip()
        if s == "" and default:
            return default
        try:
            return _validasi_tanggal(s)
        except ValueError as e:
            print(f"  ! {e}")

def input_pilihan(prompt, pilihan, default=None):
    """Pilihan harus salah satu dari tuple 'pilihan'; diulang sampai valid."""
    while True:
        p = input(f"{prompt}: ").strip().lower()
        if p == "" and default:
            return default
        if p in pilihan:
            return p
        print("  ! Pilihan tidak valid.")

def konfirmasi(teks):
    """Minta konfirmasi ya/tidak (default tidak) sebelum aksi yang menghapus."""
    return input_pilihan(f"{teks} (ya/tidak)", ("ya", "tidak"), "tidak") == "ya"

def pilihan_salah():
    print("  ! Pilihan tidak valid. Masukkan angka sesuai menu.")

def jalankan(aksi):
    """Jalankan aksi dan tampilkan pesan error dengan rapi."""
    try:
        aksi()
    except ValueError as e:
        print(f"  ! {e}")

def nama_menu(menu_id):
    m = _cari(daftar_menu(), menu_id)
    return m["nama"] if m else "?"

def nama_sekolah(sekolah_id):
    s = _cari(daftar_sekolah(), sekolah_id)
    return s["nama"] if s else "?"

def tampil_daftar(nama):
    """Tampilkan daftar data (lengkap dengan ID) sebelum meminta input ID,
    supaya pengguna tidak perlu menghafal atau scroll ke atas."""
    print(f"\n-- Daftar {NAMA_DATA.get(nama, nama)} (pilih ID dari sini) --")
    baris = []
    if nama == "sekolah":
        for s in daftar_sekolah():
            baris.append((s["id"], s["nama"], s["alamat"], s["jumlah_siswa"]))
        tabel(["ID", "Nama", "Alamat", "Siswa"], baris)
    elif nama == "bahan":
        for b in daftar_bahan():
            baris.append((b["id"], b["nama"], f"{b['stok']:g}", b["satuan"]))
        tabel(["ID", "Bahan", "Stok", "Satuan"], baris)
    elif nama == "menu":
        for m in daftar_menu():
            baris.append((m["id"], m["nama"], f"{m['kalori']:g}", f"{m['protein']:g}",
                          rp(m["biaya_per_porsi"])))
        tabel(["ID", "Menu", "Kkal", "Prot", "Biaya/porsi"], baris)
    elif nama == "distribusi":
        for d in daftar_distribusi():
            baris.append((d["id"], d["tanggal"], nama_sekolah(d["sekolah_id"]),
                          nama_menu(d["menu_id"]), d["porsi"], d["status"]))
        tabel(["ID", "Tanggal", "Sekolah", "Menu", "Porsi", "Status"], baris)
    elif nama == "jadwal":
        for j in daftar_jadwal():
            baris.append((j["id"], j["tanggal"], nama_menu(j["menu_id"])))
        tabel(["ID", "Tanggal", "Menu"], baris)
    elif nama == "tester":
        for t in daftar_tester():
            baris.append((t["id"], t["tanggal"], nama_menu(t["menu_id"]), t["penguji"],
                          t["sekolah_id"], nama_sekolah(t["sekolah_id"]), t["hasil"]))
        tabel(["ID", "Tanggal", "Menu", "Penguji", "ID Sekolah", "Sekolah", "Hasil"], baris)
    elif nama == "ompreng":
        for o in daftar_ompreng():
            baris.append((o["id"], o["tanggal"], o["sekolah"], o["dikirim"],
                          o["kembali"], o["sisa"]))
        tabel(["ID Dist", "Tanggal", "Sekolah", "Dikirim", "Kembali", "Belum kembali"], baris)
    print()

# Menu
def menu_sekolah():
    while True:
        judul("Data Sekolah Penerima")
        print("1. Lihat daftar\n2. Tambah sekolah\n3. Hapus sekolah\n4. Ubah sekolah\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            baris = []
            for s in daftar_sekolah():
                baris.append((s["id"], s["nama"], s["alamat"], s["jumlah_siswa"]))
            tabel(["ID", "Nama", "Alamat", "Siswa"], baris)
        elif p == "2":
            def tambah():
                s = tambah_sekolah(input_wajib("Nama sekolah"), input_teks("Alamat"),
                                   input_angka("Jumlah siswa", int, minimal=1))
                print(f"  Sekolah '{s['nama']}' ditambahkan (ID {s['id']}).")
            jalankan(tambah)
        elif p == "3":
            def hapus():
                tampil_daftar("sekolah")
                id_ = input_angka("ID sekolah", int)
                ambil("sekolah", id_)
                if not konfirmasi("Yakin hapus sekolah ini?"):
                    print("  Dibatalkan.")
                    return
                hapus_sekolah(id_)
                print("  Sekolah dihapus.")
            jalankan(hapus)
        elif p == "4":
            def ubah():
                tampil_daftar("sekolah")
                id_ = input_angka("ID sekolah", int)
                s = ambil("sekolah", id_)
                nama = input_teks("Nama sekolah", s["nama"])
                alamat = input_teks("Alamat", s["alamat"])
                siswa = input_angka("Jumlah siswa", int, minimal=1, default=s["jumlah_siswa"])
                s = ubah_sekolah(id_, nama, alamat, siswa)
                print(f"  Data sekolah '{s['nama']}' diperbarui.")
            jalankan(ubah)
        elif p == "0":
            return
        else:
            pilihan_salah()

def menu_bahan():
    while True:
        judul("Bahan Baku & Stok")
        print("1. Lihat stok\n2. Tambah bahan baru\n3. Tambah stok (barang masuk)\n"
              "4. Kurangi stok (rusak/keluar)\n5. Ubah data bahan\n6. Hapus bahan\n"
              "7. Cek kebutuhan bahan distribusi\n8. Lihat bahan yang belum dipakai resep\n"
              "9. Matriks rekap stok (urut stok terkecil)\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            baris = []
            for b in daftar_bahan():
                baris.append((b["id"], b["nama"], f"{b['stok']:g}", b["satuan"], f"{b['stok_minimum']:g}"))
            tabel(["ID", "Bahan", "Stok", "Satuan", "Minimum"], baris)
        elif p == "2":
            def tambah():
                b = tambah_bahan(input_wajib("Nama bahan"), input_teks("Satuan", "kg"),
                                 input_angka("Stok awal", minimal=0),
                                 input_angka("Stok minimum", minimal=0))
                print(f"  Bahan '{b['nama']}' ditambahkan (ID {b['id']}).")
            jalankan(tambah)
        elif p in ("3", "4"):
            def ubah():
                tampil_daftar("bahan")
                id_ = input_angka("ID bahan", int)
                jumlah = input_angka("Jumlah", minimal=0)
                b = ubah_stok(id_, jumlah if p == "3" else -jumlah)
                print(f"  Stok {b['nama']} sekarang {b['stok']:g} {b['satuan']}.")
            jalankan(ubah)
        elif p == "5":
            def ubah_data():
                tampil_daftar("bahan")
                id_ = input_angka("ID bahan", int)
                b = ambil("bahan", id_)
                nama = input_teks("Nama bahan", b["nama"])
                satuan = input_teks("Satuan", b["satuan"])
                minimum = input_angka("Stok minimum", minimal=0, default=b["stok_minimum"])
                b = ubah_bahan(id_, nama, satuan, minimum)
                print(f"  Data bahan '{b['nama']}' diperbarui.")
            jalankan(ubah_data)
        elif p == "6":
            def hapus():
                tampil_daftar("bahan")
                id_ = input_angka("ID bahan", int)
                ambil("bahan", id_)
                if not konfirmasi("Yakin hapus bahan ini?"):
                    print("  Dibatalkan.")
                    return
                hapus_bahan(id_)
                print("  Bahan dihapus.")
            jalankan(hapus)
        elif p == "7":
            def cek():
                tampil_daftar("distribusi")
                hasil = cek_kebutuhan_bahan(input_angka("ID distribusi", int))
                baris = []
                for h in hasil:
                    baris.append((h["bahan"], f"{h['butuh']:g} {h['satuan']}",
                                  f"{h['tersedia']:g} {h['satuan']}",
                                  "Cukup" if h["cukup"] else "Kurang"))
                tabel(["Bahan", "Butuh", "Tersedia", "Status"], baris)
            jalankan(cek)
        elif p == "8":
            baris = []
            for b in bahan_belum_dipakai():
                baris.append((b["id"], b["nama"], f"{b['stok']:g}", b["satuan"]))
            tabel(["ID", "Bahan", "Stok", "Satuan"], baris)
        elif p == "9":
            matriks = matriks_stok()
            baris = []
            for i in range(len(matriks)):
                baris.append((i + 1, matriks[i][0], f"{matriks[i][1]:g}",
                              f"{matriks[i][2]:g}", matriks[i][3]))
            tabel(["No", "Bahan", "Stok", "Minimum", "Status"], baris)
        elif p == "0":
            return
        else:
            pilihan_salah()

def input_resep():
    resep = []
    if not daftar_bahan():
        print("  ! Belum ada bahan. Tambahkan bahan dulu di menu Bahan Baku.")
        return resep
    tampil_daftar("bahan")
    print("Resep per porsi (minimal 1 bahan, kosongkan ID bahan untuk selesai):")
    dipakai = set()
    while True:
        bid = input("  ID bahan: ").strip()
        if not bid:
            if resep:
                return resep
            print("  ! Resep harus berisi minimal satu bahan.")
            continue
        try:
            bid = int(bid)
        except ValueError:
            print("  ! ID harus angka.")
            continue
        if not _cari(daftar_bahan(), bid):
            print("  ! Bahan tidak ditemukan.")
            continue
        if bid in dipakai:
            print("  ! Bahan sudah ada di resep ini.")
            continue
        jumlah = input_angka("  Jumlah per porsi", minimal=0)
        if jumlah <= 0:
            print("  ! Jumlah harus lebih dari 0.")
            continue
        resep.append({"bahan_id": bid, "jumlah": jumlah})
        dipakai.add(bid)

def menu_makanan():
    while True:
        judul("Menu Makanan Bergizi")
        print("1. Lihat daftar menu\n2. Tambah menu\n3. Hapus menu\n4. Ubah menu\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            baris = []
            for m in daftar_menu():
                cat = evaluasi_gizi(m)
                baris.append((m["id"], m["nama"], f"{m['kalori']:g}", f"{m['protein']:g}",
                              f"{m['karbo']:g}", f"{m['lemak']:g}", rp(m["biaya_per_porsi"]),
                              "OK" if not cat else "Kurang gizi"))
            tabel(["ID", "Menu", "Kkal", "Prot", "Karbo", "Lemak", "Biaya/porsi", "Gizi"], baris)
        elif p == "2":
            def tambah():
                if not daftar_bahan():
                    raise ValueError("Belum ada bahan. Tambahkan bahan dulu sebelum membuat menu.")
                nama = input_wajib("Nama menu")
                kal, pro = input_angka("Kalori (kkal)", minimal=0), input_angka("Protein (g)", minimal=0)
                kar, lem = input_angka("Karbohidrat (g)", minimal=0), input_angka("Lemak (g)", minimal=0)
                biaya = input_angka("Biaya per porsi (Rp)", minimal=0)
                m = tambah_menu(nama, kal, pro, kar, lem, biaya, input_resep())
                print(f"  Menu '{m['nama']}' ditambahkan (ID {m['id']}).")
                for c in evaluasi_gizi(m):
                    print(f"  ! Peringatan gizi: {c}")
            jalankan(tambah)
        elif p == "3":
            def hapus():
                tampil_daftar("menu")
                id_ = input_angka("ID menu", int)
                ambil("menu", id_)
                if not konfirmasi("Yakin hapus menu ini?"):
                    print("  Dibatalkan.")
                    return
                hapus_menu(id_)
                print("  Menu dihapus.")
            jalankan(hapus)
        elif p == "4":
            def ubah():
                tampil_daftar("menu")
                id_ = input_angka("ID menu", int)
                m = ambil("menu", id_)
                nama = input_teks("Nama menu", m["nama"])
                kal = input_angka("Kalori (kkal)", minimal=0, default=m["kalori"])
                pro = input_angka("Protein (g)", minimal=0, default=m["protein"])
                kar = input_angka("Karbohidrat (g)", minimal=0, default=m["karbo"])
                lem = input_angka("Lemak (g)", minimal=0, default=m["lemak"])
                biaya = input_angka("Biaya per porsi (Rp)", minimal=0, default=m["biaya_per_porsi"])
                resep = None
                if input_pilihan("Ubah resep juga? (ya/tidak)", ("ya", "tidak"), "tidak") == "ya":
                    resep = input_resep()
                m = ubah_menu(id_, nama, kal, pro, kar, lem, biaya, resep)
                print(f"  Menu '{m['nama']}' diperbarui.")
                for c in evaluasi_gizi(m):
                    print(f"  ! Peringatan gizi: {c}")
            jalankan(ubah)
        elif p == "0":
            return
        else:
            pilihan_salah()

def menu_distribusi():
    while True:
        judul("Distribusi Makanan")
        print("1. Lihat distribusi\n2. Buat jadwal distribusi\n"
              "3. Selesaikan distribusi (kurangi stok)\n4. Batalkan distribusi\n"
              "5. Ubah distribusi\n6. Hapus distribusi\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            sk = {}
            for s in daftar_sekolah():
                sk[s["id"]] = s["nama"]
            mn = {}
            for m in daftar_menu():
                mn[m["id"]] = m["nama"]
            baris = []
            for d in daftar_distribusi():
                baris.append((d["id"], d["tanggal"], sk.get(d["sekolah_id"], "?"),
                              mn.get(d["menu_id"], "?"), d["porsi"],
                              rp(d["total_biaya"]), d["status"]))
            tabel(["ID", "Tanggal", "Sekolah", "Menu", "Porsi", "Biaya", "Status"], baris)
        elif p == "2":
            def buat():
                tgl = input_tanggal("Tanggal")
                tampil_daftar("sekolah")
                sid = input_angka("ID sekolah", int)
                tampil_daftar("menu")
                mid = input_angka("ID menu", int)
                porsi = input_angka("Jumlah porsi", int, minimal=1)
                d = buat_distribusi(tgl, sid, mid, porsi)
                print(f"  Distribusi ID {d['id']} dibuat. Estimasi biaya {rp(d['total_biaya'])}.")
            jalankan(buat)
        elif p == "3":
            def selesai():
                tampil_daftar("distribusi")
                selesaikan_distribusi(input_angka("ID distribusi", int))
                print("  Distribusi selesai, stok bahan sudah dikurangi.")
            jalankan(selesai)
        elif p == "4":
            def batal():
                tampil_daftar("distribusi")
                id_ = input_angka("ID distribusi", int)
                ambil("distribusi", id_)
                if not konfirmasi("Yakin batalkan distribusi ini?"):
                    print("  Dibatalkan.")
                    return
                batalkan_distribusi(id_)
                print("  Distribusi dibatalkan.")
            jalankan(batal)
        elif p == "5":
            def ubah():
                tampil_daftar("distribusi")
                id_ = input_angka("ID distribusi", int)
                d = ambil("distribusi", id_)
                if d["status"] != STATUS_RENCANA:
                    raise ValueError("Hanya distribusi berstatus Direncanakan yang bisa diubah.")
                tgl = input_tanggal("Tanggal", d["tanggal"])
                tampil_daftar("sekolah")
                sid = input_angka("ID sekolah", int, default=d["sekolah_id"])
                tampil_daftar("menu")
                mid = input_angka("ID menu", int, default=d["menu_id"])
                porsi = input_angka("Jumlah porsi", int, minimal=1, default=d["porsi"])
                d = ubah_distribusi(id_, tgl, sid, mid, porsi)
                print(f"  Distribusi ID {d['id']} diperbarui. Estimasi biaya {rp(d['total_biaya'])}.")
            jalankan(ubah)
        elif p == "6":
            def hapus():
                tampil_daftar("distribusi")
                id_ = input_angka("ID distribusi", int)
                ambil("distribusi", id_)
                if not konfirmasi("Yakin hapus distribusi ini?"):
                    print("  Dibatalkan.")
                    return
                hapus_distribusi(id_)
                print("  Distribusi dihapus.")
            jalankan(hapus)
        elif p == "0":
            return
        else:
            pilihan_salah()

def tampil_laporan():
    judul("Laporan Ringkasan MBG")
    r = laporan_ringkasan()
    print(f"Sekolah penerima        : {r['jumlah_sekolah']} ({r['total_siswa']} siswa)")
    print(f"Jumlah menu             : {r['jumlah_menu']}")
    print(f"Distribusi direncanakan : {r['distribusi_direncanakan']}")
    print(f"Distribusi selesai      : {r['distribusi_selesai']}")
    print(f"Total porsi terdistribusi: {r['total_porsi']}")
    print(f"Total biaya             : {rp(r['total_biaya'])}")
    print(f"Rata-rata biaya/porsi   : {rp(r['rata_biaya_porsi'])}")
    print(f"Ompreng dikirim         : {r['ompreng_dikirim']}")
    print(f"Ompreng sudah kembali   : {r['ompreng_kembali']}")
    print(f"Ompreng belum kembali   : {r['ompreng_belum_kembali']}")
    print("\nRekap per sekolah (distribusi selesai):")
    baris = []
    for x in r["per_sekolah"]:
        baris.append((x["sekolah"], x["porsi"], rp(x["biaya"])))
    tabel(["Sekolah", "Porsi", "Biaya"], baris)
    if r["bahan_menipis"]:
        print("\nPERINGATAN - stok menipis:")
        for b in r["bahan_menipis"]:
            print(f"  - {b['nama']}: {b['stok']:g} {b['satuan']} (min {b['stok_minimum']:g})")

def menu_harian():
    while True:
        judul("Menu Harian (Makanan Per Hari)")
        print("1. Lihat menu per hari\n2. Tambah menu pada tanggal\n3. Ubah menu pada tanggal\n"
              "4. Hapus menu harian\n5. Rekap porsi terdistribusi per hari\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            baris = []
            for j in daftar_jadwal():
                m = _cari(daftar_menu(), j["menu_id"])
                if m:
                    baris.append((j["id"], j["tanggal"], m["nama"], f"{m['kalori']:g}",
                                  f"{m['protein']:g}", "OK" if not evaluasi_gizi(m) else "Kurang gizi"))
                else:
                    baris.append((j["id"], j["tanggal"], "?", "-", "-", "-"))
            tabel(["ID", "Tanggal", "Menu", "Kkal", "Prot", "Gizi"], baris)
        elif p == "2":
            def tambah():
                tgl = input_tanggal("Tanggal")
                tampil_daftar("menu")
                mid = input_angka("ID menu", int)
                j = tambah_jadwal(tgl, mid)
                print(f"  Menu '{nama_menu(mid)}' dijadwalkan pada {j['tanggal']} (ID {j['id']}).")
            jalankan(tambah)
        elif p == "3":
            def ubah():
                tampil_daftar("jadwal")
                id_ = input_angka("ID jadwal", int)
                tampil_daftar("menu")
                mid = input_angka("ID menu baru", int)
                ubah_jadwal(id_, mid)
                print("  Menu harian diperbarui.")
            jalankan(ubah)
        elif p == "4":
            def hapus():
                tampil_daftar("jadwal")
                id_ = input_angka("ID jadwal", int)
                ambil("jadwal", id_)
                if not konfirmasi("Yakin hapus menu harian ini?"):
                    print("  Dibatalkan.")
                    return
                hapus_jadwal(id_)
                print("  Menu harian dihapus.")
            jalankan(hapus)
        elif p == "5":
            baris = []
            for r in rekap_per_hari():
                baris.append((r["tanggal"], r["distribusi"], r["porsi"], rp(r["biaya"])))
            tabel(["Tanggal", "Distribusi", "Porsi", "Biaya"], baris)
        elif p == "0":
            return
        else:
            pilihan_salah()

def menu_ompreng():
    while True:
        judul("Pengembalian Ompreng")
        print("1. Lihat status ompreng\n2. Catat pengembalian ompreng\n"
              "3. Lihat yang belum kembali\n4. Koreksi jumlah ompreng kembali\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1" or p == "3":
            baris = []
            for o in daftar_ompreng():
                if p == "1" or o["sisa"] > 0:
                    baris.append((o["id"], o["tanggal"], o["sekolah"], o["dikirim"],
                                  o["kembali"], o["sisa"]))
            tabel(["ID Dist", "Tanggal", "Sekolah", "Dikirim", "Kembali", "Belum kembali"], baris)
        elif p == "2":
            def catat():
                tampil_daftar("ompreng")
                id_ = input_angka("ID distribusi", int)
                jumlah = input_angka("Jumlah ompreng kembali", int, minimal=1)
                d = kembalikan_ompreng(id_, jumlah)
                sisa = d["porsi"] - d["ompreng_kembali"]
                print(f"  Tercatat. Ompreng belum kembali: {sisa}.")
            jalankan(catat)
        elif p == "4":
            def koreksi():
                tampil_daftar("ompreng")
                id_ = input_angka("ID distribusi", int)
                d = ambil("distribusi", id_)
                if d["status"] != STATUS_SELESAI:
                    raise ValueError("Ompreng hanya bisa dicatat untuk distribusi berstatus Selesai.")
                jumlah = input_angka("Jumlah ompreng kembali yang benar", int, minimal=0,
                                     default=d["ompreng_kembali"], maksimal=d["porsi"])
                d = koreksi_ompreng(id_, jumlah)
                print(f"  Dikoreksi. Ompreng belum kembali: {d['porsi'] - d['ompreng_kembali']}.")
            jalankan(koreksi)
        elif p == "0":
            return
        else:
            pilihan_salah()

def menu_tester():
    while True:
        judul("Tester Makanan")
        print("1. Lihat hasil tester\n2. Catat hasil tester\n3. Hapus catatan tester\n"
              "4. Ubah catatan tester\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            baris = []
            for t in daftar_tester():
                baris.append((t["id"], t["tanggal"], nama_menu(t["menu_id"]), t["penguji"],
                              t["sekolah_id"], nama_sekolah(t["sekolah_id"]),
                              t["hasil"], t["catatan"]))
            tabel(["ID", "Tanggal", "Menu", "Penguji", "ID Sekolah", "Sekolah", "Hasil", "Catatan"], baris)
        elif p == "2":
            def catat():
                tgl = input_tanggal("Tanggal")
                tampil_daftar("menu")
                mid = input_angka("ID menu", int)
                penguji = input_wajib("Nama penguji")
                tampil_daftar("sekolah")
                sid = input_angka("ID sekolah asal penguji", int)
                pilih = input_pilihan("Hasil (1 = Layak, 2 = Tidak layak)", ("1", "2"))
                hasil = HASIL_LAYAK if pilih == "1" else HASIL_TIDAK
                catatan = input_teks("Catatan (boleh kosong)")
                t = tambah_tester(tgl, mid, penguji, sid, hasil, catatan)
                print(f"  Hasil tester tercatat (ID {t['id']}): {t['hasil']}. "
                      f"Penguji dari {nama_sekolah(t['sekolah_id'])} (ID sekolah {t['sekolah_id']}).")
            jalankan(catat)
        elif p == "3":
            def hapus():
                tampil_daftar("tester")
                id_ = input_angka("ID catatan tester", int)
                ambil("tester", id_)
                if not konfirmasi("Yakin hapus catatan ini?"):
                    print("  Dibatalkan.")
                    return
                hapus_tester(id_)
                print("  Catatan tester dihapus.")
            jalankan(hapus)
        elif p == "4":
            def ubah():
                tampil_daftar("tester")
                id_ = input_angka("ID catatan tester", int)
                t = ambil("tester", id_)
                tgl = input_tanggal("Tanggal", t["tanggal"])
                tampil_daftar("menu")
                mid = input_angka("ID menu", int, default=t["menu_id"])
                penguji = input_teks("Nama penguji", t["penguji"])
                tampil_daftar("sekolah")
                sid = input_angka("ID sekolah asal penguji", int, default=t["sekolah_id"])
                lama = "1" if t["hasil"] == HASIL_LAYAK else "2"
                pilih = input_pilihan("Hasil (1 = Layak, 2 = Tidak layak)", ("1", "2"), lama)
                hasil = HASIL_LAYAK if pilih == "1" else HASIL_TIDAK
                catatan = input_teks("Catatan", t["catatan"])
                t = ubah_tester(id_, tgl, mid, penguji, sid, hasil, catatan)
                print(f"  Catatan tester ID {t['id']} diperbarui.")
            jalankan(ubah)
        elif p == "0":
            return
        else:
            pilihan_salah()

def main():
    while True:
        judul("Manajemen Makanan Bergizi Gratis (MBG)")
        print("1. Data Sekolah\n2. Bahan Baku & Stok\n3. Menu Makanan\n"
              "4. Distribusi\n5. Laporan\n6. Menu Harian\n"
              "7. Pengembalian Ompreng\n8. Tester Makanan\n0. Keluar")
        p = input("Pilih: ").strip()
        if p == "1":
            menu_sekolah()
        elif p == "2":
            menu_bahan()
        elif p == "3":
            menu_makanan()
        elif p == "4":
            menu_distribusi()
        elif p == "5":
            tampil_laporan()
        elif p == "6":
            menu_harian()
        elif p == "7":
            menu_ompreng()
        elif p == "8":
            menu_tester()
        elif p == "0":
            print("Terima kasih.")
            return
        else:
            pilihan_salah()

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nKeluar.")