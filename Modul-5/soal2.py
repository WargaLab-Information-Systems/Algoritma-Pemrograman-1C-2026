def palindrom(kata):
    if kata == kata[::-1]:
        return True 
    else:
        return False

teks = input("masukan kata: ")

hasil = palindrom(teks)

if hasil == True:
    print("kata", teks, "termasuk palindrom")
else:
    print("kata", teks, "bukan palindrom")
