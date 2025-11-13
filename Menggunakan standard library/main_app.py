# menggunakan library bawaan dari python
import datetime

data_waktu = datetime.datetime.now()

print(f"datetime now = {data_waktu}")
print(f"tahun = {data_waktu.year}")
print(f"tahun = {data_waktu.strftime('%A')}")

# hitung tanpa modul counter
data = [1,2,3,5,6,7,8,9,1,2,3,3,3,4]
count = 0
for i in data:
    if i == 3:
        count+=1

print(count)
# hitung dengan modul 

from collections import Counter
data = [1,2,3,5,6,7,8,9,1,2,3,3,3,4]
data_counter = Counter(data) 
print(f"data counter  = {data_counter}")
print(f"jumlah 1  = {data_counter[1]}") # hitung berapa jumlah angka 1

#import io (input output)
import io

file = io.open("file_text.txt","r")  # r = read 
print(file.read())
