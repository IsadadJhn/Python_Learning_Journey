# __main__ adalah top level environment
#file main_app.py  =  program utama
#__name__ = __main__

##__name__ pada file program utama 
print(f"nilai __name__ pada main_app.py = {__name__}")

# __name__ pada file program eksternal
import fungsi

"""
    setiap file di python berperan ganda:
    1. bisa jadi program utama (yang dijalankan langsung) -->__name__ = __main__
    2. bisa juga buat modul (yang di import sama file lain)--> __name__ = 'fungsi.py'
"""


# contoh penggunaan __main__


#deklarasi

def tambah(a:int,b:int)-> int:
    return a+b


#fungsi utama
if __name__ == "__main__":
    angka1 = 3
    angka2 = 5
    hasil = tambah(angka1,angka2)
    print(f"hasil tambah = {hasil}")


# import
import package
