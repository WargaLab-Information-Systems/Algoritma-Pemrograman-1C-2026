undangan = set()
webinar_a = set()
webinar_b = set()

print("-DAFTAR UNDANGAN-")
jumlah = int(input("Jumlah undangan: "))

for i in range(jumlah):
    nama = input("Nama undangan: ")
    undangan.add(nama)

print("\n-PESERTA WEBINAR A-")
jumlah = int(input("Jumlah peserta: "))

for i in range(jumlah):
    nama = input("Nama peserta: ")
    webinar_a.add(nama)

print("\n-PESERTA WEBINAR B-")
jumlah = int(input("Jumlah peserta: "))

for i in range(jumlah):
    nama = input("Nama peserta: ")
    webinar_b.add(nama)

print("\n-HASIL DATA WEBINAR-")

print("Semua peserta:", webinar_a | webinar_b)
print("Peserta kedua webinar:",
      webinar_a & webinar_b)
print("Peserta hanya satu webinar:",
      webinar_a ^ webinar_b)
print("Undangan tidak hadir:",
      undangan - (webinar_a | webinar_b))


