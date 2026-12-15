#? SINIFLAR ARASI İLİŞKİLER
#* Kalıtım "is-a" (bir ... dır) ilişkisidir   → Köpek BİR hayvandır
#* Aggregation ve Composition "has-a" (sahiptir) ilişkisidir → Departmanın çalışanları VARDIR


#? AGGREGATION (Zayıf Bağ)
#* Nesneler birbirinden BAĞIMSIZ var olabilir
#* Departman, dışarıda oluşturulmuş Calisan nesnelerini kullanır
#* Departman silinse bile çalışanlar var olmaya devam eder

class Calisan:
    def __init__(self, ad, sicil):
        self.ad = ad
        self.sicil = sicil

class Departman:
    def __init__(self, ad):
        self.ad = ad
        self.calisanlar = []

    def calisan_ekle(self, calisan):
        self.calisanlar.append(calisan)

    def goster(self):
        print(f"Departman: {self.ad}")
        for c in self.calisanlar:
            print(f"  Çalışan: {c.ad}, Sicil: {c.sicil}")


c1 = Calisan("Veysel KUŞ", 19)
c2 = Calisan("Abuzer ÇAYCI", 21)

yazilim = Departman("Yazılım")
yazilim.calisan_ekle(c1)
yazilim.calisan_ekle(c2)
yazilim.goster()


#? COMPOSITION (Güçlü Bağ)
#* Parça nesneler, ana nesnenin İÇİNDE oluşturulur ve ona bağlıdır
#* Ana nesne silinirse parçalar da anlamını yitirir
#* Örn: Bilgisayar silinirse, onun için oluşturulan işlemci de gider
print("------------------------------------------")

class Islemci:
    def __init__(self, model):
        self.model = model

class Bilgisayar:
    def __init__(self, marka, islemci_modeli):
        self.marka = marka
        self.islemci = Islemci(islemci_modeli)  #* Parça, ana sınıfın içinde oluşturuluyor

    def goster(self):
        print(f"{self.marka} - İşlemci: {self.islemci.model}")


pc = Bilgisayar("Monster", "Intel i7")
pc.goster()
