#looping dictionary

hewan = {
    'ikn':'ikan',
    'aym':'ayam',
    'bbk':'bebek',
    'jpr':'jerapah'
}


for h in hewan:
    print(hewan)  #print key dan values


keys = hewan.keys() # print hanya key
print(keys)

for key in hewan.keys(): #looping hanya key
   print(key)
 
values = hewan.values() # print hanya values
print(values)

for values in hewan.values(): # loopinh hanya values
    print(values)

items = hewan.items()      # print items( keys dan values)
print(items)
for items in hewan.items():
    print(items)

for key,value in hewan.items(): # looping items (keys:values)
    print(f"key = {key}, value = {value}")
    
