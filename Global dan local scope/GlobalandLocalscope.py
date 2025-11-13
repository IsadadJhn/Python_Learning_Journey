# global and local scope (variabel)

nama_global = "buwleee" # <-- variabel global

#akses variabel global dalam fungsi
def fungsi():
    print(f"fungsi menampilkan {nama_global}")
fungsi()
#akses variabel global dalam loop
for i in range(0,5):
    print(f"loop-{i} menampilkan {nama_global}")
#akses variebel dalam percabangan
if True:
    print(f"if menampilkan {nama_global}")


#local scope
def fungsi2():
    nama_local = "sapri" #<-- variabel local scope
fungsi2()
# print(nama_local) # error 


#contoh 1: penggunaan  
def manggil():
    print(f"Hello {nama}")

nama = "supri" # di python bisa ditaroh di bawah print
               # selama masih di dalam fungsi atau sebelum pemanggilan fungsi

manggil()

#contoh 2: merubah variabel global
#contoh merubah
angka = 0   
nama = "udin"
def ubah(nilai_baru,nama_baru):
    global angka # mendapat akses merubah angka
    global nama
    angka = nilai_baru
    nama = nama_baru 
   

print(f"sebelum {angka,nama}")
ubah(10,"sukamto")
print(f"sesudah {angka,nama}")  



#contoh gagal  
angka = 0
def ubah_angka(nilai_baru):
    angka = nilai_baru  # angka = variabel local atau angka != variabel global

print(f"sebelum {angka}")
ubah_angka(10)
print(f"sesudah {angka}")  
""" hasilnya gak berubah """

#contoh 3:penggunaan
# catatan
# pada for dan if
# kita bisa mengakses variabel global dan lokal dari luar 

angka = 0

for i in range(0,5):
    angka+=1
    angka_dummy = 5

print(angka)
print(angka_dummy)
if True:
    angka = 10
    angka_dummy = 5

print(angka)
print(angka_dummy)




