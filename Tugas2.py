x = int(input("Masukkan jumlah hari kerja: "))

Tahun = x // 365
Sisa_hari= x % 365
Bulan = Sisa_hari // 30
Hari = Sisa_hari % 30

print("Hasil konversi: ")
print("Tahun: ", Tahun)
print("Bulan: ", Bulan)
print("Hari: ", Hari)
