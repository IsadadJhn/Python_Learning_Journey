# tutorial membaca file eksternal

print(3*'=',"Membaca File txt",3*'=')

file = open("data.txt",mode="r") # kasih mode baca
# file = open("data.txt",mode="w") # kasih mode nulis  #kalo pake w otomatis text lama akan didelete

print(file)  # ini kita ngebuka filenya

#liat status file 
print(f"status read : {file.readable()}")  
print(f"status read : {file.writable()}")


# #baca seluruh file
# print(file.read())    #nampilin teksnya
# print(file.write())   #nampilin teksnya


#baca perbaris
print(file.readline(),end="")  # pake ,end=""  = nggak ada tab
print(file.readline())  # auto tab \n

# # baca semua baris dari file, lalu nyimpen semuanya ke dalam list.
# print(file.readlines())

# tutup file 
print(f"apakah file sudah diclose:{file.closed}")
file.close()
print(f"apakah file sudah diclose:{file.closed}")

# salah satu teknik buka file di python

print("\n",3*"=","Membaca file txt dengan with",3*"=")

with open("data.txt",mode="r") as file: #dengan saat ini dibuka, apa yang kita akan lakukan
    content = file.readline()
    print(content,end="")
    print(f"apakah file sudah diclose:{file.closed}") # didalam with = bernilai False

print(f"apakah file sudah diclose:{file.closed}")# diluar with = bernilai True

    
