# operasi string

#mengubah case ke lowercase atau uppercase

#case >>> uppercase
toxic="kontol"
print("normal = " + toxic)
toxic= toxic.upper()
print("uppercase = "+ toxic)
#case >>>> lowercase
doi = "SAYANG"
print("normal = " + doi)
doi = doi.lower()
print("lowercase = " + doi)

# cek apakah lowercase 
toxic = "memey"
apakah_lower= toxic.islower()
print(toxic + " is lower = " + str(apakah_lower))

# cek apakah uppercase
toxic = "MEMEY"
apakah_upper= toxic.isupper()
print(toxic + " is upper = " + str(apakah_upper))


# isalpha() = untuk mengecek semuanya huruf
a = "dadasi"
anu = a.isalpha()
print(a + " isalpha = " + str(anu))
# isalnum() = huruf dan  angka
b = "sadad1234"
binu = b.isalnum()
print(b + " isalnum = " + str(binu))
# isdecimal() = untuk mengecek semuanya angka
c = "19000000"
cinu = c.isalnum()
print(c + " isalnum = " + str(cinu))
# istitle =  untuk cek judul =semua kata awalnya huruf besar

d = "Shutter Island"
cek_title = d.istitle()
print(d," isTitle = "+ str(cek_title))

# cek startswith and endswith

cek_start = "mesut ozil".startswith("esut")
print("start = " +str(cek_start))

cek_end = "mesut ozil".endswith("ozil")
print("end = "+str(cek_end))

# cek startswith and endswith

# penggabungan komponen join() split()
#join()
pisah = ['aku','sayang','kamu']
gabungan = '<3'.join(pisah) # dia akan diletakkan pada setiap index
print(pisah)
print(gabungan)
#split()
gabungan = "aku<3sayang<3kamu"
print(gabungan.split("<3"))
# penggabungan komponen join() split()

#alokasi karakter rjust(),ljust(),center()
kanan = "kanan".rjust(10) #akan dijustify sejumlah 10 karakter
tengah = "tengah".center(10,'-') #akan dijustify sejumlah 10 karakter
kiri = "kiri".ljust(10) #akan dijustify sejumlah 10 karakter
print("'"+kanan+"'")
print("'"+tengah+"'")
print("'"+kiri+"'")

#menghilangakan karakternya --> strip()
tengah = tengah.strip('-')
print(tengah)
