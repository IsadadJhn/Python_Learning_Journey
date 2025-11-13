import package

hasil_tambah = package.matematika.tambah(1,2,3) # ini akan salah jika tak ada from . import mtk di file __init__
print(f" hasil tambah = {hasil_tambah}")

hasil_kali = package.matematika.kali(1,2,3) # ini akan salah jika tak ada from . import mtk di file __init__
print(f" hasil kali = {hasil_kali}")

pangkat = package.matematika.pangkat(2) # ini akan salah jika tak ada from . import mtk di file __init__
print(f" pangkat = {pangkat(10)}")

hasil_gaya_couloumb = package.fisika.gaya_couloumb(10,5,5,2)
print(f" hasil gaya couloumb = {hasil_gaya_couloumb}")

 

# from package import *  

# hasil_tambah = matematika.basic.tambah(1,2,3) # ini akan salah jika tak ada from . import mtk di file __init__
# print(f" hasil tambah = {hasil_tambah}")

# hasil_kali = matematika.basic.kali(1,2,3) # ini akan salah jika tak ada from . import mtk di file __init__
# print(f" hasil kali = {hasil_kali}")

# pangkat = matematika.scientific.pangkat(2) # ini akan salah jika tak ada from . import mtk di file __init__
# print(f" pangkat = {pangkat(10)}")

# hasil_gaya_couloumb = fisika.gaya_couloumb(10,5,5,2)
# print(f" hasil gaya couloumb = {hasil_gaya_couloumb}")