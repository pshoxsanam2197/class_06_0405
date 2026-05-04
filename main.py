# 18. Kutubxona
class Kutubxona:
    def __init__(self, nomi, kitob_soni):
        self.nomi = nomi
        self.kitob_soni = kitob_soni

    def qoshish(self, n):
        self.kitob_soni += n
        print(f"{n} ta kitob qo‘shildi")

    def olish(self, n):
        self.kitob_soni -= n
        print(f"{n} ta kitob olindi")

    def info(self):
        print("Kutubxona:", self.nomi)
        print("Kitoblar soni:", self.kitob_soni)


k = Kutubxona("Milliy kutubxona", 10000)
k.qoshish(500)
k.olish(200)
k.info()

# Natija:
# 500 ta kitob qo‘shildi
# 200 ta kitob olindi
# Kutubxona: Milliy kutubxona
# Kitoblar soni: 10300


# 19. Dars
class Dars:
    def __init__(self, nomi, soat):
        self.nomi = nomi
        self.soat = soat

    def oshir(self, n):
        self.soat += n
        print(f"{n} soat qo‘shildi")

    def kamaytir(self, n):
        self.soat -= n
        print(f"{n} soat kamaytirildi")

    def info(self):
        print("Dars:", self.nomi)
        print("Soat:", self.soat)


d = Dars("Matematika", 40)
d.oshir(10)
d.kamaytir(5)
d.info()

# Natija:
# 10 soat qo‘shildi
# 5 soat kamaytirildi
# Dars: Matematika
# Soat: 45


# 20. Internet
class Internet:
    def __init__(self, egasi, mb):
        self.egasi = egasi
        self.mb = mb

    def qosh(self, mb):
        self.mb += mb
        print(f"{mb} MB qo‘shildi")

    def ishlat(self, mb):
        self.mb -= mb
        print(f"{mb} MB ishlatildi")

    def info(self):
        print("Egasi:", self.egasi)
        print("Qolgan trafik:", self.mb, "MB")


i = Internet("Ali", 1000)
i.qosh(500)
i.ishlat(300)
i.info()

# Natija:
# 500 MB qo‘shildi
# 300 MB ishlatildi
# Egasi: Ali
# Qolgan trafik: 1200 MB
