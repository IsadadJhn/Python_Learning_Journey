# tuples() dan list[] bisa diakses lewat index

data_list = ["aan","iin","uun"]
print(data_list[0])

#dictionary = kamus
"""diakses lewat identifier --> key"""

data_dict={
    'key':'value',
    'an':'aan',
    'in':'iin',
    'un':'uun',
    'nmbr': 100,
    'list': data_list

}

print(data_dict['list'])
print(data_dict['nmbr'])  # ini cara yang dipakai list

print(data_dict.get('key')) #ini cara yang dipakai oleh dict

