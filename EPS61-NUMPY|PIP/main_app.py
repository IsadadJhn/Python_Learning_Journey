import numpy as np


list_a = [1,2,3,4] # ini ada komanya 
vector_a = np.array([1,2,3,4]) #ini nggak karena matriks

print(f"list_a = {list_a}")
# print(f"list_a**2 = {list_a**2}")  #list gak bisa pangkat
print(f"list_a*2 = {list_a*2}")  #
print(f"vector_a = {vector_a}")
print(f"vector_a**2 = {vector_a**2}")


matriks_b = np.array([(1,2),(3,4)])
print(f"matriks_b = \n{matriks_b}")
print(f"matriks_b = \n{matriks_b**2}")

zeros_c = np.zeros((2,2))
print(f"zeros_c = \n{zeros_c}")

ones_d = np.ones((2,2))
print(f"ones_d = \n{ones_d}")


jumlah = matriks_b + matriks_b**2 + ones_d - zeros_c
print(f"hasil operasi matriks = \n{jumlah}")
