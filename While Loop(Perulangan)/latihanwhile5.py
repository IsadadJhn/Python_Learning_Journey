total = 0
while True:
    angka = float(input("masukkan angka:"))
    total+=angka
    tambah = input("mau nambah [y/n?]").lower()
    if tambah == "n":
        break
print(f"total angka {total:.2f}")
    

# total = 0

# while True:
#     angka = float(input("Masukkan angka: "))
#     total += angka
    
#     lanjut = input("Tambah lagi? (y/n): ").lower()
#     if lanjut == "n":
#         break

# print(f"Total semua angka: {total}")

