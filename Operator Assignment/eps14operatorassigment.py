#operasi assigment untuk ngasih atau update varaibel dengan singkat
# operator ditambah dengan assigment

a = 5 # assigment
print("nilai a = ", a)
#tambah
a+= 1  # artinya adalah a = a+1
print("nilai a +=1 , nilai menjadi  ", a)
#kurang
a-= 1  # artinya adalah a = a-1
print("nilai a -=1 , nilai menjadi  ", a)
#kali 
a*= 1  # artinya adalah a = a*1
print("nilai a *=1 , nilai menjadi  ", a)
# bagi
a/= 1  # artinya adalah a = a/1
print("nilai a /=1 , nilai menjadi  ", a)

print("\n modulus dan floor division")
b = 4
print("nilai b = ",b)
#modulus 
b%= 3  # artinya adalah b = b%3
print("nilai b %=3 , nilai menjadi  ", b)

#floor division 
b //= 3  # artinya adalah b = b//3
print("nilai b //=3 , nilai menjadi  ", b)

#operator bitwise
print("\n bitwise")
# OR
c = True
print("nilai c |= ",c)
c |= False
print("nilai c  |= True, menjadi",c)
# AND
c = True
print("nilai c &= ",c)
c &= True
print("nilai c  &= True, menjadi",c)

# XOR 
c = True
print("nilai c ^= ",c)
c ^= False
print("nilai c  ^= True, menjadi",c)

# shifting
# shift right
e = 0b011000
print("nilai e = ", format(e,'06b'))

e>>=1
print("nilai e >= menjadi ", format(e,'06b'))

# shift left

e<<=1
print("nilai e >= menjadi ", format(e,'06b'))
