try:
    narx = float(input("Mahsulot narxini kiriting: "))
    yosh = int(input("Xaridor yoshini kiriting: "))

    if narx < 0 or yosh < 0:
        print("Xatolik: narx va yosh manfiy bo'lmasligi kerak!")
    else:
        if yosh < 18:
            chegirma = 10
        elif yosh <= 60:
            chegirma = 0
        else:
            chegirma = 15

        yakuniy_narx = narx - (narx * chegirma / 100)
        print(f"Chegirma: {chegirma}%")
        print(f"Yakuniy narx: {yakuniy_narx:.2f} so'm")
except ValueError:
    print("Xatolik: narxni son, yoshni butun son ko'rinishida kiriting!")
