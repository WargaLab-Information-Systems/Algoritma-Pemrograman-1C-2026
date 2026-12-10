undangan = set()
webinar_a = set()
webinar_b = set()

print("Input Data Undangan")
for i in range(int(input("Jumlah undangan: "))):
    undangan.add(input(f"Undangan {i+1}: "))

print("\nInput Peserta Webinar A ")
for i in range(int(input("Jumlah peserta A: "))):
    webinar_a.add(input(f"Peserta A {i+1}: "))

print("\n Input Peserta Webinar B ")
for i in range(int(input("Jumlah peserta B: "))):
    webinar_b.add(input(f"Peserta B {i+1}: "))

semua_peserta = webinar_a.union(webinar_b)
hadir_keduanya = webinar_a.intersection(webinar_b)
hanya_salah_satu = webinar_a.symmetric_difference(webinar_b)
tidak_hadir = undangan.difference(semua_peserta)

print("\nHASIL PESERTA")
print("1. Semua peserta:", semua_peserta)
print("2. Hadir di keduanya:", hadir_keduanya)
print("3. Hanya hadir di salah satu:", hanya_salah_satu)
print("4. Undangan tidak hadir:", tidak_hadir)

