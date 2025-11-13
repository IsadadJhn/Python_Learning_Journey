#list dan manipulasinya
        #[0]      [1]       [2]
data = ["isadad","jihad","nuddin"]
#          [-3]        [-2]         [-1]
#cari index list
#posisi awal
# data=data[0]
# print(f"data awal index[0]={data}")

# #posisi akhir 
# data= data[-1]
# print(f"data akhir index[-1]={data}")

# mengetahui jumlah data dalam list
panjang_data =len(data)
print(f"Panjang data ={panjang_data}")


#manipulasi data

#menambahkan item pada list sesuai posisi
print(f"data sebelum ditambah ={data}")
data.insert(0,"and")
print(f"data sesudah ditambah = {data}")

#menambag item pada posisi terakhir
print(f"data sebelum ditambah = {data}")
data.append("wle")
print(f"data ditambah lagi ={data}")


data_baru =["igor","kon","uus"]
print(f"data baru ={data_baru}")

data.extend(data_baru)
print(f"data gabungan ={data}")


#merubah data 
data[2] = "junaedi"
print(f"data yang diubah menjadi={data}")

#menghapus data
data.remove("junaedi")
print(f"data terbaru = {data}")


#menghapus data paling belakang
data.pop()
print(f"data terbaru ={data}")

