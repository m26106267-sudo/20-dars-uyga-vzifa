soz = input("Bitta so'z kiriting: ")

uzunlik = len(soz)

if uzunlik < 3:
    print("Juda qisqa")
elif uzunlik <= 5:
    print("Qisqa so'z")
elif uzunlik <= 10:
    print("O'rtacha so'z")
else:
    print("Uzun so'z")

if soz.isupper():
    print("So'z katta harflarda yozilgan.")
else:
    print("So'z to'liq katta harflarda yozilmagan.")
