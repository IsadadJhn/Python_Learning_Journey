# masukkan angka lebih dari 0 , kurang dari 5, lebih dari 8 , kurang dari 11
x = float(input("masukkan angka:"))
y = 0<x<5 or 8<x<11
print("status angka:",y)
#masukkan angka kurang dari 0, lebih dari 5 dan kurang dari 8, lebih dari 11
x = float(input("masukkan angka:"))
y = 0>x or 5<x<8 or x>11
print("status angka:",y)
