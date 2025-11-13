#mode write  
# akan membuat file baru jika tidak ada file
# lalu akan  overwrite isinya atau menghapus isi sebelumnya
with open("data_1.txt","w",encoding="utf-8") as file:
    file.write("swadad kecee")
with open("data_1.txt","w",encoding="utf-8") as file:
    file.write("swadad sigma")


# mode append "a" = menambahkan

with open("data_1.txt","w",encoding="utf-8") as file:
    file.write("swadad sigma\n")
with open("data_1.txt","a",encoding="utf-8") as file:
    file.write("swadad sengklek\n")
with open("data_1.txt","a",encoding="utf-8") as file:
    file.write("swadad sabi\n")

  
# with open("data_1.txt","a",encoding="utf-8") as file:
#     file.write("swadad sigma\n")
# with open("data_1.txt","a",encoding="utf-8") as file:
#     file.write("swadad sengklek\n")
# with open("data_1.txt","a",encoding="utf-8") as file:
#     file.write("swadad sabi\n")



# mode r+  = menimpa isi teks sesuai dengan panjang data = harus ditulis "w " dulu baru r+ --> untuk membuat file

with open("data_3.txt","w",encoding="utf-8") as file:
    file.write("menambah dengan r+\n")

with open("data_3.txt","r+",encoding="utf-8") as file:
    file.write("menambah dengan r+\n")
    file.write("menambah dengan r+\n")
    file.write("menambah dengan r+\n")

with open("data_3.txt","r+",encoding="utf-8") as file:
    data = file.read()
    print(data)
with open("data_3.txt","r+",encoding="utf-8") as file:
    file.write("ini beda nih\n")




