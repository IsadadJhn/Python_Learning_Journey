# penggunaan/penulisan from pertama / 1:
from matematika import tambah
from matematika import kali
from matematika import pangkat

hasil_tambah = tambah(1,5,6,7,8)
print(f" hasil tambah = {hasil_tambah}")
hasil_kali = kali(1,5,6,7)
print(f" hasil kali = {hasil_kali}")

hasil_pangkat = pangkat(2)
print(f" hasil pangkat = {hasil_pangkat(3)}")

# penggunaan/penulisan from kedua / 2:
from matematika import tambah,kali,pangkat

hasil_tambah = tambah(1,5,6,7,8)
print(f" hasil tambah = {hasil_tambah}")
hasil_kali = kali(1,5,6,7)
print(f" hasil kali = {hasil_kali}")

hasil_pangkat = pangkat(2)
print(f" hasil pangkat = {hasil_pangkat(3)}")
# penggunaan/penulisan from ketiga/ 3:  <-- untuk mengimport semua hal yang ada di module
from matematika import *

hasil_tambah = tambah(1,5,6,7,8)
print(f" hasil tambah = {hasil_tambah}")
hasil_kali = kali(1,5,6,7)
print(f" hasil kali = {hasil_kali}")

hasil_pangkat = pangkat(2)
print(f" hasil pangkat = {hasil_pangkat(3)}")