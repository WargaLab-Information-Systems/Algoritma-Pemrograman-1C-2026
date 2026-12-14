undangan = set()
webinar_a = set()
webinar_b = set()

# Mengisi daftar undangan
print("=== DAFTAR UNDANGAN ===")
data = input("Masukkan nama undangan (pisahkan dengan koma): ")
undangan = set(map(str.strip, data.split(",")))

# Mengisi peserta Webinar A
print("\n=== PESERTA WEBINAR A ===")
data = input("Masukkan nama peserta (pisahkan dengan koma): ")
webinar_a = set(map(str.strip, data.split(",")))

# Mengisi peserta Webinar B
print("\n=== PESERTA WEBINAR B ===")
data = input("Masukkan nama peserta (pisahkan dengan koma): ")
webinar_b = set(map(str.strip, data.split(",")))

# Menampilkan seluruh peserta kedua webinar
print("\n=== HASIL PENGOLAHAN DATA ===")

semua_peserta = webinar_a | webinar_b
print("Semua peserta:", semua_peserta)

# Peserta yang hadir di kedua webinar
kedua_webinar = webinar_a & webinar_b
print("Hadir di kedua webinar:", kedua_webinar)

# Peserta yang hanya hadir di salah satu webinar
satu_webinar = webinar_a ^ webinar_b
print("Hanya hadir di satu webinar:", satu_webinar)

# Undangan yang tidak hadir di webinar mana pun
tidak_hadir = undangan - semua_peserta
print("Tidak hadir:", tidak_hadir)