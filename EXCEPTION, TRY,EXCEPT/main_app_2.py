# contoh membuat exception
from numbers import Number
def tambah(a,b):
    if not isinstance(a, Number) or not isinstance(b,Number):
        raise "input harus angka ges!!!"  # akan muncul peringatan/raise di terminal
    return a+b
print(f"hasil = {tambah(2,3)}")


#contoh 1 apabila kita sudah tahu errornya

angka = 0

try:
    hasil = 10/angka
except Exception as error_message: # kita ambil exception sebagai error message
    print(error_message) #lalu di print
#contoh 2 apabila kita sudah tahu errornya

angka = 0

try:
    hasil = 10/angka
except ZeroDivisionError as error_message:
    print(error_message)
