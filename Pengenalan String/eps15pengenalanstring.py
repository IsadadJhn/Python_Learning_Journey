#pengenalan string 
# string berisi karakter
# cara membuat string
"""
    1. Pakai single quote '...'
    2. Pakai double quote "..."
"""
#contoh single quote 
data = 'halo, apa kabar?'
print(data)

#contoh single quote 
data = "hellooo gesssss!!!?"
print(data)

#dengan string kita bisa

# 1. mengubah tanda ' menjadi string
# print('mari sholat jum'at ,) #contoh errornya
print('mari sholat jum\'at') #pakai backslash biar gak error 

#2. menggunakan tanda backslash
# print('C:\user\sadad')   #contoh error karena tanda \ dianggap unicode / kode khusus
#unicode itu standar internasional buat representasiin karakter

print('c:\\User\\sadad') #double backslash biar gak error

#3. menggunakan \t sebagai tab
print('asep \t ujang , maka dia akan berjauhan')

#4. menggunakan \b sebagai backspace
print('asep \b ujang, maka dia akan berdekatan')
#5. menggunakan \n untuk enter (newline)
print('nama:asep\nkelas:4SD') # LF (line feed) >> unix, mac, linux
print('nama:asep\rkelas:4SD') # Carriage return >>comodore, acorn,lisp
print('nama:asep\r\nkelas:4SD') # CRLF >>dipakai windows untuk mendeteksi enter
# 6.singleline literal string  dan raw 
print('C:\new folder') #salah pathnya 

#apapun yang ada didalam raw akan dianggap string
print(r'C:\new folder\wle') #benar pathnya 

#7. multiline literal string dan raw
print(r"""
    Nama:Asep
    ttl:15\05\1965
    website:https\www.asep.id
    

""")




