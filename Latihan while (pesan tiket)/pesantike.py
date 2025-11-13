stok_tiket = 3


while stok_tiket>0:
    nama = input("masukkan nama: ")
    print(f"Selama {nama}, kamu berhasil mendapatkan tiket\nSelamat Jalan!")
    stok_tiket-=1
    print(f"sisa tiket : {stok_tiket}")
print("Maaf tiketnya sudah habis 😓")