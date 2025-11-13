
# tebak  angka pakai perulangan
while True:
    angka = int(input("tebak angka:"))
    if angka ==7:
        print(f"kamu benar! angkanya adalah {angka}")
        break
    elif angka<7:
        print(f"clue = angkanya lebih besar dari {angka}")
    elif angka>7:
        print(f"clue = angkanya lebih kecil dari {angka}")
    else:
        print("Masukkan angka!!!")
print("Program selesai")    
