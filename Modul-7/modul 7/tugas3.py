undangan = set()
webinar_a = set()
webinar_b = set()

undangan.update(input("masukkan daftar undangan: ").lower().split(","))
webinar_a.update(input("masukkan peserta webinar a: ").lower().split(","))
webinar_b.update(input("masukkan peserta webinar b: ").lower().split(","))

print("semua peserta kedua webinar:")
print(webinar_a | webinar_b)

print("peserta yang hadir di kedua webinar:")
print(webinar_a & webinar_b)

print("peserta yang hanya hadir di salah satu webinar:")
print(webinar_a ^ webinar_b)

print("undangan yang tidak hadir:")
print(undangan - (webinar_a | webinar_b))