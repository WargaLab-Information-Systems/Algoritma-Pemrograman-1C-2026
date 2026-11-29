def hitung_pelanggan(n):
    if n == 1 or n == 2:
        return 1
    else:
        return hitung_pelanggan(n - 1) + hitung_pelanggan(n - 2)
    
n = int(input("masukkan hari ke - N : " ))

hasil = hitung_pelanggan(n)
print("jumlah pelanggan pada hari ke adalah", hasil)


for n in range(1, n + 1):
    print(hitung_pelanggan(n), end = " ")




