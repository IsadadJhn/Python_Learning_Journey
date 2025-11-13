#python = interpreter language
#kode di terjemahkan dan dijalankan baris perbaris
#running kode lewat terminal = python main.py
import time
star_time =time.time()
print("selamat pagi sayangkuhh cintakuuh ")

# baris kosong pada python akan diabaikan 
print("pagi  chantiik")
#comment pada python juga diabaikan
# print("hai ganteeeng!!!")

"""
ini adalah multiple line 
kita bisa nulis comment lebih dari satu baris"""

""" selain interpreted ada yang 
namanya compiled """
""" compiled = source code (syntax dalam bahasa inggris ) diubah ke byte code 
yang sudah diterjemahkan dan executable 
"""
#kenapa dicompile ke byte code???
# alasannya karena lebih efisien dan cepat ketika running program 
# agar portable dan bisa dijalankan di multiplatform (mac/linux/windows)
#karena setiap os punya cara yang berbeda untuk komunikasi dengan hardware

#compile > interpreted (lebih cepat)
print(time.time()- star_time ,"detik")
