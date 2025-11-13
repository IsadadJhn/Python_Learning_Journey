#looping list and enumerate
print('\nfor')
kumpulan_angka = [10,6,7,3,9,2,1]

for angka in kumpulan_angka:
    print(f'angka = {angka}')

print('\nfor loop and range')

panjang = len(kumpulan_angka)
for i in range(panjang):
    print(f'angka = {kumpulan_angka[i]}')

print('\nwhile ')
i = 0
while i<panjang:
    print(f'angka = {kumpulan_angka[i]}')
    i+=1

print('\nlist comprehension')
data = ['udin',6,'messi',10,'ujang','umek']

[print(f'data = {i}') for i in data]

angka = [10,6,9,2,1,11]

angka_kuadrat = [i**2 for i in angka]
print(angka_kuadrat)

print('\nenumerate')
data_list = ['boim',9,'wewe',4,'wakwaw']
for index,data in enumerate(data_list):
    print(f'index = {index}, data = {data}')