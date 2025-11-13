# bikin dua variabel dengan nilai sama
x = int("1000")   # dipaksa dari string
y = int("1000")   # objek baru lagi

print(x == y)   # True, karena nilainya sama
print(x is y)   # False, karena objeknya beda

print("id(x):", id(x))
print("id(y):", id(y))
