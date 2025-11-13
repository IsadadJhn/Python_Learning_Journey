#operasi dictionary

data_dict = {
    'kky':'kekeyi',
    'ptripdg':'putri padang',
    'uckngck':'ucok ngocok'
}
#mengecek panjang dictionary
print(f'data dict = {data_dict},\npanjang = {len(data_dict)}')
#mengecek key exist dictionary
print(f'apakah kky ada di data dict = {'kky'in data_dict}') #ada
print(f'apakah julesapri ada di data dict = {'jule'in data_dict}')# gak ada

#mengakses value (read) dengan get
print(data_dict['kky']) # cara yang dipakai list #kalo key gak ada bakal error
print(data_dict.get('kky')) #cara yang dipakai dict
print(data_dict.get('kis')) #cara yang dipakai dict
print(data_dict.get('kis', 'key nggak ada')) #cek key dengan message

#mengupdate data
data_dict['ptripdg'] = 'putri medan'
print(data_dict)
data_dict['sdc'] = 'sadad cibitung'
print(data_dict)

#update lebih elegan
data_dict.update({'ptripdg':'putri padang'}) #mengupdate data lama ke baru
print(data_dict)
data_dict.update({'sdg':'sedang'}) #data yang gak ada di dict akan ditambahkan
print(data_dict)

#mendelete data
del data_dict['sdc']
print(data_dict)