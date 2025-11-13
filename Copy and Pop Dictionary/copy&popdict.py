# copy dictionary

data_dict = {
    'ikn':'ikan',
    'aym':'ayam',
    'bbk':'bebek',
    'jpr':'jerapah'
}

data_copy = data_dict

print(f"data dict : {data_dict}")  
print(f"data copy : {data_copy}")
print(f"data dict : {hex(id(data_dict))}")  #address sama 
print(f"data copy : {hex(id(data_copy))}")  #address sama


data_copy = data_dict.copy()

print(f"data dict : {data_dict}")  
print(f"data copy : {data_copy}")
print(f"data dict : {hex(id(data_dict))}")  #address beda
print(f"data copy : {hex(id(data_copy))}")  # address beda

data_dict['aym'] = "ayam jago"
print(f'data dict = {data_dict}\n') #BERUBAH 
print(f'data copy = {data_copy}\n') #kagak berubah

#pop dictionary (berdasarkan key)
dataunggas=data_dict.pop('aym')
print(f'data asli = {data_dict}\n') # ayam akan hilang dipindahkan ke
print(f'data unggas = {dataunggas}\n') #data unggas
print(f'data copy = {data_copy}\n')# tapi data copy tetap karena beda address

#pop item dictionary ( yang terakhir dipindahin)
last_data  = data_dict.popitem()
print(f'data dict = {data_dict}') # jerapah hilang
print(f'last data = {last_data}') # pindah ke last_data
print(f'data copy = {data_copy}')# tapi data copy tetap karena beda address

