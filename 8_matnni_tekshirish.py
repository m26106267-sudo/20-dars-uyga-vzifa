matn = input("Matn kiriting: ")
matn_kichik = matn.lower()

topildi = False

if matn_kichik.startswith("salom"):
    print("Salomlashuv mavjud")
    topildi = True

if matn_kichik.endswith("xayr"):
    print("Xayrlashuv mavjud")
    topildi = True

if "python" in matn_kichik:
    print("Python haqida gap ketmoqda")
    topildi = True

if not topildi:
    print("Kerakli so'z topilmadi")
