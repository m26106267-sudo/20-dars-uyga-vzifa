try:
    yosh = int(input("Yoshingizni kiriting: "))

    if yosh < 0:
        print("Xatolik: yosh manfiy bo'lishi mumkin emas!")
    else:
        kun = input("Hafta kunini kiriting: ").strip().lower()

        if yosh <= 6:
            narx = 0
        elif yosh <= 17:
            narx = 15000
        elif yosh <= 25:
            narx = 25000
        elif yosh <= 60:
            narx = 35000
        else:
            narx = 20000

        if kun == "yakshanba":
            narx = narx * 0.8

        print(f"Chipta narxi: {narx:.0f} so'm")
except ValueError:
    print("Xatolik: yoshni butun son ko'rinishida kiriting!")
