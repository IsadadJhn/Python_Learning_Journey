# membandingkan 2 hal berupa objek atau literal 
# hasilnya adalah boolean (True/False)
"""
a = 6
b == 5
a dan b  adalah object yang akan disimpan di memori 
angka 5 adalah literal yang gak disimpan di memori

"""
# >,<,>=,<=,==,!=,is,is not
a = 6
b = 2
# print("=======lebih dari (>)=============")
hasil= a > 3
print(a, ">", 3,"=",hasil)
hasil2= b >3
print(b, ">", 3,"=",hasil2)
# print("=======kurang dari (>)=============")
hasil = a<3
print(a, "<", 3,"=",hasil)
hasil2= b <3
print(b, "<", 3,"=",hasil2)
# print("=======lebih dari sama dengan (>=)=============")
hasil = a>=3
print(a, ">=", 3,"=",hasil)
hasil2= b >=3
print(b, ">=", 3,"=",hasil2)
#equal operator == ,!= membandingkan isi/nilai variabel
print("======= sama dengan (==)=============")
a = 5
b = 5
print("5 == 5 :",a==b)
print("5 == 5 :",a!=b)

print("======= tidak sama dengan (!=) ==========")
a = 5
b = 6
print("a == b :",a==b)
print("a == b :",a!=b)
print("==========is dan is not =================")
# "is "  "is not" sebagai komparasi object identity
# hanya bisa membandingkan 2 object atau variabel
#digunakan untuk membandingkan identitas objek (alamat memori)
#cek variabel apakah menunjuk ke objek yang sama (bandingin variabel )
#pada is jika variabelnya beda tapi nilai nya sama maka dianggap sama
print("=============variabel beda tapi nilai sama==========")
x = 1000    
y = 1000

print(x is not y)
print(x is y)  
print("nilai x",x,"id",hex(id(x)))
print("nilai y",y,"id",hex(id(y)))
#jika variabelnya beda dan nilainya beda maka dianggap beda
print("=============variabel beda ,nilai beda ==========")
x = 1000    
y = 5000

print(x is not y)
print(x is y)  
print("nilai x",x,"id",hex(id(x)))
print("nilai y",y,"id",hex(id(y)))







