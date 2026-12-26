try:
    yosh = int(input("Yoshingizni kiriting: "))

    if yosh < 0:
        print("Xatolik: yosh manfiy bo'lishi mumkin emas!")
    elif yosh <= 6:
        print("Bog'cha yoshida")
    elif yosh <= 17:
        print("Maktab o'quvchisi")
    elif yosh <= 23:
        print("Talaba")
    elif yosh <= 60:
        print("Ishchi")
    else:
        print("Nafaqaxo'r")
except ValueError:
    print("Xatolik: butun son kiriting!")
