angka_rahasia = 5

tebakan = 0

while tebakan!=angka_rahasia:
    tebakan=int(input("guess number between 1 to 100!: "))

    if tebakan >5:
        print("terlalu besar")
    elif tebakan <5:
        print("terlalu kecil")
    else:
        print("kamu benar!!!")
    