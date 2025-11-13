data_angka = [1,4,6,7,8,3,1,3,5,6,7,8]

print(f"data angka = \n{data_angka}")

# count data = hitung banyak angka
jumlah_data_4 = data_angka.count(6)

print(jumlah_data_4)


#ambil posisi data(index)

data = ["Udin","Ujang","Satria"]

print(f"data = {data}")

index_Ujang = data.index("Ujang")

print(index_Ujang)


# sort = mengurutkan list
print(f"data angka sebelum sort = \n{data_angka}")
data_angka.sort()
print(f"data angka setelah diurutkan = \n{data_angka}")

# reverse elemen list
data_angka.reverse()
print(f" data di reverse =\n{data_angka}")