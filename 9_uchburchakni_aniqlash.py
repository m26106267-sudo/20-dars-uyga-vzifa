try:
    a = float(input("Birinchi tomonni kiriting: "))
    b = float(input("Ikkinchi tomonni kiriting: "))
    c = float(input("Uchinchi tomonni kiriting: "))

    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        print("Uchburchak hosil qilish mumkin!")
    else:
        print("Uchburchak hosil qilib bo'lmaydi!")
except ValueError:
    print("Xatolik: tomonlarni son ko'rinishida kiriting!")
