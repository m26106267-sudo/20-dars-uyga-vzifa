try:
    a = float(input("Birinchi sonni kiriting: "))
    b = float(input("Ikkinchi sonni kiriting: "))

    if a > b:
        print("Birinchi son katta")
    elif b > a:
        print("Ikkinchi son katta")
    else:
        print("Sonlar teng")
except ValueError:
    print("Xatolik: son kiriting!")
