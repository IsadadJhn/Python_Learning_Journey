data0 = [1,2]
data1 = [3,4]

data_peserta = [data0,data1,8]
print(f'data peserta = {data_peserta}')


#mengambil data dalam nested list
#ambil dalam list
data = data_peserta[0]
print(f'data peserta ke {data}')

#ambil dalam list yang di dalam list
data = data_peserta[0][0]
print(f'data peserta ke {data}')


datacopy = data_peserta.copy()
print(f'data copy = {datacopy}')

#cek addres data peserta dan copy 
data_peserta = [data0,data1]
print(f'address data peserta\t= {hex(id(data_peserta))}')
datacopy = data_peserta.copy()
print(f'address data copy\t= {hex(id(datacopy))}')  
#hasilnya addresnya beda antara data peserta dengan data copy

#cek addres member data peserta dan copy
print(f'address member data peserta\t= {hex(id(data_peserta[0][1]))}')
datacopy = data_peserta.copy()
print(f'address member data copy\t= {hex(id(datacopy[0][1]))}')  
# hasilnya sama 
#--------------------------------
from copy import deepcopy

data_peserta = [data0,data1,8]
print(f'data peserta = {data_peserta}')
datacopy = data_peserta.copy()
deepcopy = deepcopy(data_peserta)
print(f'data copy = {datacopy}')
data_peserta[1][0] = 40
data_peserta[2] = 10
print(f'data peserta {data_peserta}') #data peserta menjadi 10
print(f'data copy {datacopy}') #data peserta tetap 8 
print(f'data deepcopy {deepcopy}') #data deepcopy tidak menjadi 40 


#artinya untuk dalam nested list harus pake deepcopy
# karena copy= objek luar = data asli berubah data copy ikut berubah


