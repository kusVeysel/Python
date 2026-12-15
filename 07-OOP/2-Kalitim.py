#? INHERITANCE (Kalıtım / Miras Alma)
#* Bir sınıfın başka bir sınıfın özelliklerini ve metotlarını devralmasıdır
#* class AltSinif(UstSinif):
#* Miras veren → parent / superclass,   Miras alan → child / subclass
#* Ortak kodları üst sınıfta toplayarak tekrarı önler


class Kisi:
    def __init__(self, ad, soyad):
        self.ad = ad
        self.soyad = soyad

    def yazdir(self):
        print(self.ad, self.soyad)


class Ogrenci(Kisi):
    def __init__(self, ad, soyad, mezuniyet_yili):
        super().__init__(ad, soyad)  #* super() → Üst sınıfı temsil eder, üst sınıfın __init__'i çağrılır
        self.mezuniyet_yili = mezuniyet_yili
        #! Alt sınıf kendi __init__'ini yazarsa üst sınıfın __init__'i otomatik çalışmaz, super() ile çağrılmalıdır

    def hosgeldin(self):
        print(f"Hoş geldin {self.ad} {self.soyad}, mezuniyet yılın: {self.mezuniyet_yili}")


o1 = Ogrenci("Veysel", "KUŞ", 2025)
o1.yazdir()     #* Üst sınıftan gelen metot
o1.hosgeldin()  #* Kendi metodu


#? METHOD OVERRIDING (Metot Ezme)
#* Alt sınıfta, üst sınıftaki metotla aynı isimde metot yazılırsa alt sınıftaki çalışır
#* Alt sınıfta metot yoksa üst sınıftaki kullanılır
print("------------------------------------------")

class Hayvan:
    def __init__(self, ad):
        self.ad = ad

    def ses(self):
        return "..."

    def uyu(self):
        return f"{self.ad} uyuyor"

class Kopek(Hayvan):
    def ses(self):
        return "Hav!"

class Kedi(Hayvan):
    def ses(self):
        return "Miyav!"

    def uyu(self):
        #* super() ile üst sınıfın metodu çağrılıp üzerine eklenebilir
        return super().uyu() + " (sıcak yatağında)"

class Fare(Hayvan):
    pass


hayvanlar = [Kopek("Scooby"), Kedi("Tom"), Fare("Jerry")]

for hayvan in hayvanlar:
    print(f"{hayvan.ad}: {hayvan.ses()} - {hayvan.uyu()}")


#? isinstance() / issubclass() / hasattr()
#* isinstance(nesne, Sinif)  → Nesne bu sınıftan (veya alt sınıfından) mı
#* issubclass(Sinif1, Sinif2) → Sinif1, Sinif2'den mi türemiş
#* hasattr(nesne, "isim")    → Nesnede bu özellik / metot var mı
print("------------------------------------------")

kopek = Kopek("Karabaş")

print(isinstance(kopek, Kopek))   # True
print(isinstance(kopek, Hayvan))  # True → Kopek, Hayvan'dan türediği için
print(isinstance(kopek, Kedi))    # False
print(issubclass(Kopek, Hayvan))  # True
print(hasattr(kopek, "ad"))       # True
print(hasattr(kopek, "yas"))      # False
