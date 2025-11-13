# casting tipe data = merubah tipe data ke tipe lain

# tipe data = str ,int,float, boolean

# tipe data int ke tipe lain
data_int = 9
print("data int",data_int, type(data_int))
print("========diubah ke tipe data===========")

data_float=float(data_int)
print("data",data_float, type(data_float))

data_str=str(data_int)
print("data",data_str, type(data_str))

data_bool=bool(data_int)
print("data",data_bool, type(data_bool))

# tipe data float ke tipe data lain
data_float = 10.5
print("data float",data_float, type(data_float))
print("========diubah ke tipe data===========")

data_int=int(data_float)
print("data",data_int, type(data_int))

data_str=str(data_float)
print("data",data_str, type(data_str))

data_bool=bool(data_float)
print("data",data_bool, type(data_bool))

# tipe data str ke tipe data lain
data_str = "10"
# tipe data string berupa karakter kayak :"jokowi"
# tidak bisa diubah ke int maupun float

print("data",data_str, type(data_str))
print("========diubah ke tipe data===========")

data_bool=bool(data_str)#str diubah ke boolean akan True kalau ada teksnya 
print("data",data_bool, type(data_bool)) #data str diubah ke boolean akan False kalau kosong

data_int=int(data_str)
print("data",data_int, type(data_int))

data_float=str(data_str)
print("data",data_float, type(data_float))

#tipe data bool ke tipe data lain
data_bool = False
print("data: ",data_bool,type(data_bool))

data_int=int(data_bool)
data_float=float(data_bool)
data_str=str(data_bool)
print("data:",data_int,type(data_int))
print("data: ",data_float,type(data_float))
print("data: ",data_str,type(data_str))
