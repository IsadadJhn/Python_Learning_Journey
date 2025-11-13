nilai = int(input("masukkan nilai :"))

if nilai in range(90,101) :
    print("Selamat kamu mendapatkan nilai A\ntetap konsisten! ")
elif nilai in range(80,90):
    print("Selamat kamu mendapatkan nilai B\ntingkatkan terus belajarnya")
elif nilai in range(70,80):
    print("Kamu mendapatkan nilai C\nlebih giat lagi belajarnya")
elif nilai in range(60,70):
    print("Selamat kamu mendapatkan nilai C\nlebih giat lagi belajarnya")
else:
    print("Kamu harus remedial")