#format string
#contoh generic
#string
nama = "sadad"
format_str = f"Nama = {nama}"
print(format_str)
#angka 
angka = 2005.5
format_str = f"Angka = {angka}"
print(format_str)

#boolean 
boolean = True
format_str = f"Nilai boolean = {boolean}"
print(format_str)
# bilangan bulat 
bilbul = 20000
format_str = f"Bilangan bulat = {bilbul:d}"
print(format_str)
#bilangan dengan ordo ribuan dan jutaan
angka = 200000
format_str = f"Ribuan = {angka:,}"
print(format_str)
#bilangan desimal
angka = 2005.132131
format_str = f"Desimal = {angka:.2f}" #ambil 2 aja -->f =float
print(format_str)
#leading zero =menampilkan jumlah 0 di angka
angka = 2005.132131
format_str = f"Desimal = {angka:010.2f}" 
print(format_str)
#  10 artinya total angka = 10 
#  dan kita isi angka 0 supaya gak kosong


#menampilkan tanda + atau -
minus = -7
plus  = 7.34343

format_minus = f"minus = {minus:+d}" # tanda + nampilin tanda -
format_plus = f"plus = {plus:+.2f}" # + nampilin tanda +

print(format_minus)
print(format_plus)

# memformat persen 
persentase = 0.045
format_persen = f"persen = {persentase:.2%}"

print(format_persen)

#dalam format string --> { bisa operasi bilbul}
harga = 5000
banyak = 3
format_string = f"Total bayar = Rp {harga*banyak:,}"
print(format_string)

#format angka lain (binary,octal,hexadecimal)
angka = 255
format_octal = f"Octal = {oct(angka)}"
format_binary = f"Binary = {bin(angka)}"
format_hex = f"hex = {hex(angka)}"

print(format_octal)
print(format_binary)
print(format_hex)