#operasi dan manipulasi string

#          menambah string
nama_pertama="pangeran"
nama_kedua="nipu"
nama_ketiga="negoro"
nama_lengkap = nama_pertama + " "+nama_kedua + " " +nama_ketiga
print(nama_lengkap)

#           menghitung panjang string
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap +" "+ str(panjang))

#operator untuk string 

#           mengecek character di suatu string
# in  
g= 'g'   
status = g in nama_lengkap
print(g+ " ada di " + nama_lengkap+ " =" + str(status))

#not in 
d= 'd'   
status = d in nama_lengkap
print(d+ " ada di " + nama_lengkap+ " =" + str(status))

#               mengulang string dengan cara dikali

print("wk" *10) #bisa di taruh di belakang
print(10*"wk")# bisa di taruh di depan

#                   indexing 
print("index ke -0 : " + nama_lengkap[0])
print("index ke - 7 : " + nama_lengkap[7])
print("index ke -1 : "+nama_lengkap[-1])# mulai dari belakang
# print index rentang 0-6
print("index ke- [0:6]" + nama_lengkap[0:6])
# print index rentang 0,2,4,6,8,10 = kelipatan 2
# pada range [0:11:2]
# 0 = start 
#11 = stop
# 2 = step / loncat berapa
print("index ke - [0,2,4,6,8,10] + "+nama_lengkap[0:11:2]) 

#               item paling kecil dan besar berdasarkan kode ASCII
# ASCII = AMERICAN STANDARD CODE FOR INFORMATION CHANGE
# SETIAP KEYBOARD YANG KITA KETIK DIUBAH KE ANGKA BIAR BISA DISIMPAN DAN DI PROSES
# item paling kecil 
print("item paling kecil : "+ min(nama_lengkap))
# item paling besar
print("item paling besar : "+ max(nama_lengkap))


ascii_code = ord("u")
print("ascii code karakter u " + '=' + str(ascii_code))

data = 56
print("char untuk ascii 56 " + "= "+ chr(data))

#           operator dalam bentuk method
data = "universitas ganjar mahfud"
jumlah = data.count("s")

print("jumlah s pada " + data + "= " +str(jumlah))





