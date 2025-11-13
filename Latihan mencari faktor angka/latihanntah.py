angka = int(input("masukkan angka: "))
print(f"faktor dari {angka} adalah: ", end="")
for i in range(1,angka+1):
    if angka%i ==0:
        print(i,end=",")