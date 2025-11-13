angka= [1,2,3,4,5,6,7,8,9]
print(angka)

data_list= list(range(0,10))
print(data_list)

list_pake_for = [i**2 for i in range(0,10)]
print(list_pake_for)

list_pake_for_if = [i for i in range(0,10) if i!=5]
print(list_pake_for_if)

list_pake_for_if_ganjil= [i for i in range(0,10)if i%2!=0]
print(list_pake_for_if_ganjil)
list_pake_for_if_ganjil= [i for i in range(0,10)if i%2==0]
print(list_pake_for_if_ganjil)