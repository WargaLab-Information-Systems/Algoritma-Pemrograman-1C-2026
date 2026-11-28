# Terminal Bus Nusantara

## Deskripsi

Terminal Bus Nusantara adalah program berbasis Python yang digunakan untuk mengelola rute bus dan proses pemesanan tiket penumpang. Program ini memiliki fitur pemilihan rute, jadwal keberangkatan, kelas bus, kategori penumpang, pemilihan kursi, perhitungan harga, pembayaran, serta pengelolaan rute oleh admin.

Program ini dibuat untuk menerapkan konsep dasar Python seperti **List, Tuple, Set, Dictionary, Function, Percabangan, Perulangan, Validasi Input, dan CRUD**.

## Fitur Program

### Penumpang
- Melihat daftar rute dan jadwal bus.
- Memesan tiket bus.
- Memilih jam keberangkatan.
- Memasukkan data penumpang.
- Menentukan kategori penumpang berdasarkan umur.
- Mendapatkan diskon sesuai kategori.
- Memilih nomor kursi.
- Melihat denah kursi yang tersedia dan terisi.
- Memilih metode pembayaran.
- Melihat detail tiket.
- Mencari tiket berdasarkan nama atau kode tiket.
- Mengubah nama atau nomor kursi pada tiket.
- Membatalkan tiket dan mendapatkan refund sebesar 80%.

### Admin
- Login menggunakan PIN admin.
- Melihat daftar rute.
- Menambahkan rute baru.
- Mengubah data rute.
- Menghapus rute.
- Melihat laporan penjualan.

## Struktur Data

Program menggunakan beberapa struktur data Python:

- **Dictionary** digunakan untuk menyimpan data rute, kelas bus, kategori diskon, dan data tiket.
- **Tuple** digunakan untuk menyimpan data kelas bus dan daftar jam keberangkatan.
- **List** digunakan untuk menyimpan seluruh tiket.
- **Set** digunakan untuk menyimpan nomor kursi yang sudah terisi.
- **Dictionary di dalam Dictionary** digunakan untuk menyimpan data setiap rute secara terstruktur.

Contoh struktur data rute:

```python
rute = {
    "R01": {
        "asal": "Surabaya",
        "tujuan": "Jakarta",
        "harga": 350000,
        "jam": ("08:00", "16:00", "20:00"),
        "kelas": "3"
    }
}
```

## Kelas Bus

| Kode | Kelas | Pengali Harga | Kapasitas |
|------|-------|---------------|-----------|
| 1 | Ekonomi | 1.0x | 20 kursi |
| 2 | Bisnis | 1.3x | 16 kursi |
| 3 | Eksekutif | 1.6x | 12 kursi |

## Kategori Penumpang

| Kode | Kategori | Diskon |
|------|----------|--------|
| 1 | Umum | 0% |
| 2 | Pelajar | 10% |
| 3 | Lansia | 20% |

Kategori pada program ditentukan berdasarkan umur:
- Umur ≤ 17 tahun → Pelajar
- Umur 18–40 tahun → Umum
- Umur > 40 tahun → Lansia

## Perhitungan Harga

Harga tiket dihitung berdasarkan harga dasar rute, pengali kelas bus, dan diskon penumpang.

```text
Harga Kelas = Harga Dasar × Pengali Kelas

Harga Akhir = Harga Kelas - (Harga Kelas × Diskon / 100)
```

Contoh:

```text
Harga dasar       = Rp350.000
Kelas Eksekutif  = 1,6x
Diskon Pelajar   = 10%

Rp350.000 × 1,6 = Rp560.000
Rp560.000 - 10% = Rp504.000
```

## CRUD

Program menerapkan konsep CRUD pada pengelolaan rute dan tiket.

### Rute
- **Create** → Menambahkan rute.
- **Read** → Melihat daftar rute.
- **Update** → Mengubah data rute.
- **Delete** → Menghapus rute.

### Tiket
- **Create** → Memesan tiket.
- **Read** → Melihat dan mencari tiket.
- **Update** → Mengubah nama atau kursi.
- **Delete** → Membatalkan tiket.

## Validasi Input

Program memiliki beberapa validasi untuk mencegah input yang tidak sesuai, antara lain:

- Input angka harus berupa bilangan bulat.
- Input angka memiliki batas minimum dan maksimum.
- Nama dan kota minimal 3 karakter.
- Nama dan kota hanya boleh menggunakan huruf dan spasi.
- Format jam harus sesuai dengan `HH:MM`.
- Jam harus berada pada rentang 00:00–23:59.
- Kode rute harus tersedia.
- Nomor kursi harus berada dalam kapasitas bus.
- Kursi yang sudah terisi tidak dapat dipilih kembali.
- PIN admin dibatasi maksimal 3 kali percobaan.

## Cara Menjalankan

Pastikan Python sudah terinstall pada komputer.

Jalankan program melalui terminal atau Command Prompt:

```bash
python nama_file.py
```

Setelah program berjalan, menu utama akan ditampilkan.

```text
===== MENU UTAMA =====
1. Lihat jadwal & rute
2. Pesan tiket
3. Lihat tiket
4. Ubah tiket
5. Batalkan tiket
6. Menu admin (kelola rute)
0. Keluar
```

## Login Admin

Untuk mengakses menu admin, gunakan PIN yang telah ditentukan pada program.

```text
PIN Admin: 1234
```

Admin memiliki akses untuk mengelola rute dan melihat laporan penjualan.

## Teknologi yang Digunakan

- **Bahasa:** Python
- **Penyimpanan:** Struktur data Python (in-memory)
- **Interface:** Command Line Interface (CLI)

## Catatan

Data program masih disimpan di dalam memori selama program berjalan. Data rute, tiket, dan kursi akan kembali ke kondisi awal ketika program dihentikan.

Program ini dibuat sebagai implementasi pembelajaran konsep dasar pemrograman Python dan belum menggunakan database atau penyimpanan data permanen.