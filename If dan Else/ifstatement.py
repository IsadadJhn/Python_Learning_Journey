x = int(input("Please enter an integer: "))
#  if di pakai buat ambil keputusan
if x < 0:
    x = 0
    print('Negative changed to zero')
elif x == 0:
    print('Zero')
elif x == 1:
    print('Single')
else:
    print('More')

"""kalau kondisi True = dijalankan 
kalau False di lewatin"""

'''elif = buat kondisi berurutan 
jika satu kondisi =True  maka yang dibawah diabaikan'''


"""else jadi jalan terakhir kalau
semua kondisi False"""

ishot= True
iscold=False

if ishot:
    print("Nyalakan AC")

else:
    print("Matikan AC")