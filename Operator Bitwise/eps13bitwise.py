# operator bitwise , biner , binary
# bitwise = masing masing bit


a = 5
b = 6
# bitwise OR |
c= a|b
print('\n ==============OR==============')
print('nilai a ',a ,'binary',format(a,'08b'))
print('nilai b ',b ,'binary',format(b,'08b'))
print('-------------------------------------- |')
print('nilai c',c ,'binary',format(c,'08b'))
# bitwise AND &

c= a&b
print('\n ==============AND==============')
print('nilai a ',a ,'binary',format(a,'08b'))
print('nilai b ',b ,'binary',format(b,'08b'))
print('-------------------------------------- &')
print('nilai c ',c ,'binary',format(c,'08b'))

# bitwise XOR
c=a^b
print('\n ==============XOR==============')
print('nilai a ',a ,'binary',format(a,'08b'))
print('nilai b ',b ,'binary',format(b,'08b'))
print('-------------------------------------- ^')
print('nilai c ',c ,'binary',format(c,'08b'))

# bitwise not
c = ~a
print('\n ==============NOT==============')
print('nilai a ',a ,'binary',format(a,'08b'))
print('-------------------------------------- ~')
print('nilai c ',c ,'binary',format(c & 0xFF,'08b')) # untuk ngeflip biner
# positif 5 maka bitwise notnya -6 (tambah 1) dan berlaku buat semua angka

#shifting

#shifting right 
print("===========>>==============")
z = 8
print('nilai z ',z ,'binary',format(z,'08b'))
z = z>>1
print('-------------------------------------- >>')
print('nilai z ',z ,'binary',format(z,'08b'))

#shifting left 
print("===========<<==============")
z = 8
print('nilai z ',z ,'binary',format(z,'08b'))
z = z<<1
print('-------------------------------------- >>')
print('nilai z ',z ,'binary',format(z,'08b'))