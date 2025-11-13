import time
awal = time.time()
import sains.matematika # cara 1
hasil_tambah = sains.matematika.tambah(1,2,3,3,4,9)
print(f"hasil tambah = {hasil_tambah}")


from sains import matematika # cara 2 

hasil_tambah = matematika.tambah(1,2,3,3,4,9)
print(f"hasil tambah = {hasil_tambah}")

from sains.matematika import tambah # cara 3 import tambah/method

hasil_tambah = tambah(1,2,3,3,4,9) # panggil tambah /method
print(f"hasil tambah = {hasil_tambah}")


from sains.fisika import gaya as force 
gaya = force(80,10)
print(f"gaya = {gaya}")

akhir = time.time()


print(f" waktu eksekusi = {akhir-awal}")