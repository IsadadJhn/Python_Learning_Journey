# latihan program sederhana operasi aritmatika

print("==================================")
print("        PROGRAM KONVERSI SUHU ")
print("==================================")
#celcius
celcius=float(input("masukkan suhu dalam bentuk celcius :"))
print("suhu adalah ",celcius,"derajat celcius ")
#reamur
reamur = (4/5) *celcius
print("suhu dalam reamur adalah",reamur,"derajat reamur ")
#fahrenheit
fahrenheit = ((9/5*celcius)) + 32 
print("suhu dalam fahrenheit adalah",fahrenheit,"derajat fahrenheit ")
#kelvin
kelvin = celcius+273
print("suhu dalam kelvin adalah",kelvin,"derajat kelvin ")

#pr dari kelas terbuka 

#fahrenheit ke kelvin
print("============fahrenheit ke kelvin================")
fahrenheit=float(input("masukkan suhu dalam bentuk fahrenheit:"))
celcius=(5/9) * (fahrenheit-32)
kelvin = celcius+273
print("suhu dalam kelvin",kelvin,"derajat kelvin")

#kelvin ke fahrenheit
print("============kelvin ke fahrenheit================")
kelvin=float(input("masukkan suhu dalam kelvin:"))
celcius=kelvin-273
fahrenheit=((9/5*celcius)+32)
print("suhu dalam fahrenheit",fahrenheit,"derajat fahrenheit")









