# permasalahan 
 # Runtime error = kesalahan yang baru muncul saat program dijalankan, 
 # karena ada kondisi tak terduga yang bikin program “crash” atau berhenti paksa.
#exception terjadi apabila program error saat runtime
# data_input = int(input("masukkan angka:"))

# hasil = 20/data_input  # error apabila dibagi 0

# print(hasil)

# contoh sederhana menangkap exception 

# from math import nan
# input_user = int(input("Masukkan angka:"))

# hasil = nan

# try:
#     hasil = 20/input_user
# except:# untuk menangkap error
#     print("input tidak boleh 0")  

# print(f"hasil = {hasil}")


# contoh 2 : aplikasi mengecek error pada pembagian 20/ 0 dengan while
while(True):
    angka = int(input("masukkan angka:"))
    try:
        hasil = 20/angka
        print(f"hasil = {hasil}")
        is_done = input("Lanjutkan (y/n)?")
        if is_done == "n":
            break
    except:
        print("Pembagi adalah 0 , silahkan masukkan ulang")

print("Program pertama berakhir")
print(20*"=")

#contoh 3 : aplikasi pembuat file.txt

try:
    with open("data.txt","r") as file:
        print(file.read())

except:
    print("file tidak ditemukan , proses membuat file baru...")
    with open("data.txt","w",encoding="utf-8") as file:
        file.write("file baru")

print("Program kedua berakhir")


