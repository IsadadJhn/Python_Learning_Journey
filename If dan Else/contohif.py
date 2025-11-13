uangsaya = int(input("Masukkan uang anda :"))
gameps = 400000
gamexbox = 700000
gamepc = 120000


if uangsaya>=gamexbox:
    print(f"Beli game xbox {gamexbox:,}")

elif uangsaya >= gameps + gamepc:
    print(f"Beli game ps  {gameps:,} game pc {gamepc:,}")
else:
    print("Uang tidak cukup ")