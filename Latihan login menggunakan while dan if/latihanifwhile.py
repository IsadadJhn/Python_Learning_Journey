username = "admin"
password = "1234"

percobaan = 0

while percobaan< 3 :
    usr = input("masukkan username : ")
    pw = input("masukkan password : ")

    if usr == username and pw == password:
        print("login berhasil")
        break
    else:
        print("Username atau password salah !!! \n ")
        percobaan+=1

if percobaan == 3:
    print("akses ditolak")