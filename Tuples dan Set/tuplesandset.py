data_list = [1,2,6,7,9,10]
print(data_list)

#tuples
data_tuples = (4,7,9,12) #untuk data tetap yang gak bisa/boleh diubah (konstan)
print(data_tuples)
print(data_tuples[0])
#tuples tidakbisa dimanipulasi
# data_tuples[0]='ucup'
# print(data_tuples)
# data_tuples.append(1)
#tuples tidakbisa dimanipulasi

#sets itu kayak himpunan
# set itu gak punya index
#tapi bisa di lakukan operasi seperti add bukan append
data_sets = {3,4,8,1,5,2,5,3}
print(data_sets)
print(data_sets[0]) #ini gak akan berhasil
print(list(data_sets)[0]) #kalau mau cek index set harus diubah ke list
data = data_sets.add(110)
print(data)
