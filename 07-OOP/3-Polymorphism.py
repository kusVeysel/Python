#? POLYMORPHISM (Çok Biçimlilik)
#* Aynı isimdeki metodun, farklı sınıflarda farklı davranmasıdır
#* Böylece farklı nesneler aynı şekilde kullanılabilir (hepsinde hareket_et() çağrılır)

class Arac:
    def hareket_et(self):
        return "Araç hareket ediyor"

class Araba(Arac):
    def hareket_et(self):
        return "Araba yolda gidiyor"

class Tekne(Arac):
    def hareket_et(self):
        return "Tekne suda yüzüyor"

class Ucak(Arac):
    def hareket_et(self):
        return "Uçak gökyüzünde uçuyor"

class Bisiklet(Arac):
    pass  # kendi metodu yok, üst sınıfınkini kullanır


araclar = [Araba(), Tekne(), Ucak(), Bisiklet()]

for arac in araclar:
    print(arac.hareket_et())


#? DUCK TYPING
#* "Ördek gibi yürüyor ve ördek gibi ötüyorsa ördektir"
#* Python nesnenin hangi sınıftan olduğuna değil, istenen metoda sahip olup olmadığına bakar
#* Kalıtım zorunlu değildir
print("------------------------------------------")

class Kopek:
    def ses_cikar(self):
        return "Hav! Hav!"

class Kedi:
    def ses_cikar(self):
        return "Miyav!"

class Otomobil:
    def ses_cikar(self):
        return "Vınn!"


def sesi_cal(nesne):
    print(nesne.ses_cikar())  #* Nesne ne olursa olsun ses_cikar() metodu olması yeterli


for nesne in [Kopek(), Kedi(), Otomobil()]:
    sesi_cal(nesne)
