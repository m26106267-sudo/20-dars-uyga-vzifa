username = input("Username kiriting: ")
password = input("Password kiriting: ")

if username == "" or password == "":
    print("Xatolik: login va parol maydonlari bo'sh bo'lmasligi kerak!")
elif username == "admin" and password == "admin123":
    print("Admin panelga xush kelibsiz!")
elif username == "student" and password == "12345":
    print("O'quvchi kabinetiga xush kelibsiz!")
else:
    print("Login yoki parol noto'g'ri!")
