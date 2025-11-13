#nested list = list bersarang

a = [1,2,3]
b = [3,4,6]

c = [a,b]

print(f'List c = {c}')

peserta0 =["ujang",30,"cowok"]
peserta1 =["bowo",26,"cowok"]
peserta2 =["sisi",13,"cewek"]

list_peserta = [peserta0,peserta1,peserta2]

for peserta in list_peserta:
    print(f'peserta\t:{peserta[0]}')
    print(f'peserta\t:{peserta[1]}')
    print(f'peserta\t:{peserta[2]}\n')

list_copy=list_peserta.copy()
print(f'list peserta:{list_copy}')
peserta0[0]="tuak"
print(f'list peserta:{list_copy}')
print(f'list peserta:{list_peserta}')

#kesimpulan 
# copy = nyalin objek luar = bisa ngubah data asli kalo data copy diubah

