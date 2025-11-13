 # import module matematika
# Definisi Modul yang Lebih Akurat

# Dalam pemrograman — khususnya Python — modul adalah sebuah file yang berisi kumpulan kode (fungsi, variabel, class, dan logika lain) yang bisa digunakan kembali di program lain.

# Biasanya modul berupa file .py, tapi inti konsep modul bukan cuma karena dia eksternal, melainkan karena:

# ✅ Menyediakan fungsionalitas tertentu
# ✅ Bisa di-import agar dipakai ulang
# ✅ Membantu memecah program besar jadi bagian yang rapi

import matematika

hasil_tambah = matematika.tambah(1,5,6,7,8)
print(f" hasil tambah = {hasil_tambah}")
hasil_kali = matematika.kali(1,5,6,7)
print(f" hasil kali = {hasil_kali}")

hasil_pangkat = matematika.pangkat(2)
print(f" hasil pangkat = {hasil_pangkat(3)}")




























# Modul itu file yang berisi kode siap pakai (fungsi/variabel/class) yang bisa di-import untuk dipakai ulang dan bikin struktur program lebih rapi.
# Nggak harus eksternal. Yang penting bisa dipanggil lagi.