a = ["isadad","jihad","nuddin"]

print(f"a = {a}")

b = a 
print(f" b = {b}")

#kita cek memori dari list a dan b 
print(f"adddres a = {hex(id(a))}")
print(f"adddres b = {hex(id(b))}")
#kita ganti isi list b
b[0]="dadasi"
print(f"b={b}")
print(f"a={a}")

c = a.copy() #duplikat list tapi addresnya jadi beda
print(f"adddres a = {hex(id(a))}")
print(f"adddres b = {hex(id(b))}")
print(f"adddres c = {hex(id(c))}")
print(f"a = {a}")
print(f" b = {b}")
print(f" c = {c}")
#kita ubah data 0
c[0]="iiiiisadad"
print(f"a = {a}")
print(f" b = {b}")
print(f" c = {c}")  
