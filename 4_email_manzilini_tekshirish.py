email = input("Email manzilingizni kiriting: ")

if (email == email.strip()
        and "@" in email
        and (email.endswith(".com") or email.endswith(".uz"))):
    print("Email to'g'ri!")
else:
    print("Email noto'g'ri!")
