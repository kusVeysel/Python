#? METOT TÜRLERİ
#* Instance method → İlk parametresi self'tir, nesnenin verileriyle çalışır (normal metotlar)
#* Class method    → @classmethod, ilk parametresi cls'dir, sınıfın kendisiyle çalışır
#* Static method   → @staticmethod, self veya cls almaz, sınıfla ilgili bağımsız yardımcı fonksiyondur


#? STATIC METHOD
#* Nesne veya sınıf verisine ihtiyaç duymayan işlemler için kullanılır
#* Nesne oluşturmadan sınıf üzerinden doğrudan çağrılır
#* Fonksiyonları ilgili sınıf altında toplu tutmak için kullanılır

class Matematik:
    @staticmethod
    def topla(a, b):
        return a + b

    @staticmethod
    def bol(a, b):
        if b == 0:
            return "Sıfıra bölünemez."
        return a / b


print(Matematik.topla(10, 5))  #* Matematik() ile nesne oluşturmaya gerek yok
print(Matematik.bol(10, 0))


#? CLASS METHOD
#* cls → Sınıfın kendisini temsil eder (Kisi.yastan_olustur() çağrılınca cls = Kisi)
#* Sınıf özelliklerini (class attribute) değiştirmek için kullanılır
#* Alternatif constructor (farklı şekilde nesne oluşturma) yazmak için kullanılır
print("------------------------------------------")

class Calisan:
    sirket = "Belirtilmemiş"  #* Class attribute (tüm nesneler için ortak)

    def __init__(self, ad, dogum_yili):
        self.ad = ad
        self.dogum_yili = dogum_yili

    @classmethod
    def sirket_degistir(cls, yeni_sirket):
        cls.sirket = yeni_sirket  #* Tüm nesneleri etkiler

    @classmethod
    def metinden_olustur(cls, metin):
        #* Alternatif constructor: "Veysel-2007" metninden nesne oluşturur
        ad, yil = metin.split("-")
        return cls(ad, int(yil))

    def bilgi(self):
        return f"{self.ad}, {2026 - self.dogum_yili} yaşında, şirket: {self.sirket}"


c1 = Calisan("Ahmet", 1995)
c2 = Calisan.metinden_olustur("Veysel-2007")

Calisan.sirket_degistir("VeYdasel")

print(c1.bilgi())
print(c2.bilgi())
