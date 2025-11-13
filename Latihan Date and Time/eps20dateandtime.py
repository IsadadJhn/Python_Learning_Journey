import datetime as dt

# hari_ini = dt.date.today()
# print()
# print(f"hari_ini {hari_ini}:{hari_ini:%A}" )


tanggal =int(input("Masukkan Tanggal: "))
bulan = int(input("Masukkan Bulan: "))
tahun = int(input("Masukkan Tahun: "))
tanggal_lahir = dt.date(tahun,bulan,tanggal)

print(f"tanggal lahir anda adalah:{tanggal_lahir} ")


hari_ini = dt.date.today()

print(f"Hari ini tanggal:{hari_ini}")

umur_hari = hari_ini-tanggal_lahir
umur_tahun = umur_hari.days//365
umur_bulan_sisa = (umur_hari.days%365)//30
print(f"Harinya adalah:{tanggal_lahir:%A}")
print(f"Umurnya adalah:{umur_tahun} tahun,{umur_bulan_sisa} bulan")