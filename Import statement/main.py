# import = mengambil program dari file external .py
import tes

#import dengan data
import data_string
import list
import pertambahan

#penulisan untuk mengambil variabel pada file external
#data berada di namespace variabel

print(data_string.data)
print(list.data)
 
 #import fungsi
hasil = pertambahan.tambah(5,5)
print(hasil)




