#operasi logika atau  boolean
#not , or , and, xor

#NOT = kebalikan dari nilai boolean
print("==========NOT========")
a = False
c = not a
print("Nilai a:",a)
print("==========NOT========")
print('c NOT a:',c)
"""OR  (0 = false + 1 = true) / salah satu True=True / asal ada yang True =True 
/ asal ada yang True =True /union =gabungan
"""
print("==========OR========")
a = False
b = False
c = a or b
print(a,'or',b,'=',c)

a = True
b = False
c = a or b
print(a,'or',b,'=',c)

a = False
b = True
c = a or b
print(a,'or',b,'=',c)

a = True
b = True
c = a or b
print(a,'or',b,'=',c)
#AND (0 =false * 1 = true) / kedua True=True  / semua harus True =baru hasilnya True 
# Intersection = irisan 
print("==========AND========")
a = False
b = False
c = a and b
print(a,'and',b,'=',c)

a = True
b = False
c = a and b
print(a,'and',b,'=',c)

a = False
b = True
c = a and b
print(a,'and',b,'=',c)

a = True
b = True
c = a and b
print(a,'and',b,'=',c)
#XOR kedua nilai beda = True
print("==========XOR========")
a = False
b = False
c = a ^ b
print(a,'xor',b,'=',c)

a = True
b = False
c = a ^ b
print(a,'xor',b,'=',c)

a = False
b = True
c = a ^ b
print(a,'xor',b,'=',c)

a = True
b = True
c = a ^ b
print(a,'xor',b,'=',c)






