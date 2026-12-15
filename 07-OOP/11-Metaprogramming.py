#? METAPROGRAMMING (Meta Programlama)
#* Kodun, çalışma sırasında (runtime) başka kodları / sınıfları incelemesi, oluşturması veya değiştirmesidir
#* Framework'lerde (Django, Flask vb.) arka planda sıkça kullanılır


#? 1. getattr(), hasattr(), setattr(), delattr()
#* Özellik adını string olarak vererek dinamik işlem yapmayı sağlar
print("\n-------- 1. Dinamik Özellik Erişimi --------\n")

class Araba:
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model


araba = Araba("Toyota", "Corolla")

print(hasattr(araba, "marka"))                  #* Özellik var mı           → True
print(getattr(araba, "marka"))                  #* Değeri oku               → Toyota
print(getattr(araba, "renk", "Bilinmiyor"))     #* Yoksa varsayılan değer   → Bilinmiyor

setattr(araba, "renk", "Beyaz")                 #* Özellik ekle / değiştir
print(araba.renk)

delattr(araba, "renk")                          #* Özelliği sil
print(hasattr(araba, "renk"))                   # False

#* Gerçek kullanım: Dictionary'deki verileri nesneye aktarma
veri = {"yil": 2024, "km": 15000}
for key, value in veri.items():
    setattr(araba, key, value)
print(araba.yil, araba.km)


#? 2. getattr() ile Dinamik Metot Çağırma
#* Metot adı string olarak gelirse (örn. kullanıcı seçimi) ilgili metot bulunup çağrılabilir
print("\n-------- 2. Dinamik Metot Çağırma --------\n")

class HesapMakinesi:
    def topla(self, a, b):
        return a + b

    def carp(self, a, b):
        return a * b


hm = HesapMakinesi()

islem = "carp"
metot = getattr(hm, islem)
print(f"{islem}(5, 3) = {metot(5, 3)}")

#* dir(nesne) → Nesnenin tüm özellik ve metotlarını listeler
for isim in dir(hm):
    if not isim.startswith("_"):
        print(f"  → {isim}(10, 5) = {getattr(hm, isim)(10, 5)}")


#? 3. type() ile Dinamik Sınıf Oluşturma
#* type(nesne) tipini verir, type(ad, miras_tuple, ozellik_dict) ise YENİ SINIF oluşturur
print("\n-------- 3. type() ile Sınıf Oluşturma --------\n")

class Kisi:
    def __init__(self, ad):
        self.ad = ad

    def selam(self):
        return f"Merhaba, ben {self.ad}"

#* class Ogrenci(Kisi): okul = "KSÜ" ile aynıdır
Ogrenci = type(
    "Ogrenci",
    (Kisi,),
    {
        "okul": "KSÜ",
        "bilgi": lambda self: f"{self.ad} - {self.okul}"
    }
)

o = Ogrenci("Veysel")
print(o.selam())  #* Kisi'den miras
print(o.bilgi())  #* Dinamik eklenen metot
print(type(o))


#? 4. __new__ ve Singleton
#* __new__ nesneyi OLUŞTURUR, __init__ oluşan nesneye değer VERİR (__new__ önce çalışır)
#* Singleton: Bir sınıftan sadece TEK nesne oluşturulmasını sağlayan tasarım kalıbıdır (örn. veritabanı bağlantısı)
print("\n-------- 4. __new__ ve Singleton --------\n")

class Veritabani:
    _ornek = None

    def __new__(cls, *args, **kwargs):
        if cls._ornek is None:
            cls._ornek = super().__new__(cls)  #* Sadece ilk seferde nesne oluşturulur
        return cls._ornek                       #* Sonraki seferlerde aynı nesne döner

    def __init__(self, ad):
        self.ad = ad


db1 = Veritabani("İlk")
db2 = Veritabani("İkinci")

print(db1 is db2)      # True → aynı nesne
print(db1.ad)          # İkinci → __init__ her seferinde çalıştı


#? 5. Monkey Patching
#* Var olan bir sınıfa çalışma sırasında metot / özellik eklemek veya değiştirmektir
#! Kodu takip etmeyi zorlaştırdığı için dikkatli kullanılmalıdır (genelde testlerde kullanılır)
print("\n-------- 5. Monkey Patching --------\n")

class Hayvan:
    pass

def ses_cikar(self):
    return "Ses çıkarıyor!"

Hayvan.ses_cikar = ses_cikar  #* Sınıfa sonradan metot eklendi
Hayvan.tur = "Memeli"         #* Sınıfa sonradan özellik eklendi

h = Hayvan()
print(h.ses_cikar(), h.tur)


#? 6. Sınıf Decorator'ı
#* Decorator'lar sınıflara da uygulanabilir. Sınıfı alır, değiştirip geri döndürür
print("\n-------- 6. Sınıf Decorator'ı --------\n")

def olusturma_zamani_ekle(cls):
    eski_init = cls.__init__

    def yeni_init(self, *args, **kwargs):
        from datetime import datetime
        self.olusturma_zamani = datetime.now().strftime("%H:%M:%S")
        eski_init(self, *args, **kwargs)

    cls.__init__ = yeni_init
    return cls

@olusturma_zamani_ekle
class Kullanici:
    def __init__(self, ad):
        self.ad = ad


k = Kullanici("Veysel")
print(k.ad, k.olusturma_zamani)


#? 7. __init_subclass__
#* Sınıftan yeni bir alt sınıf TANIMLANDIĞINDA otomatik çalışır
#* Alt sınıfları otomatik kaydetmek (eklenti sistemi) için kullanılır
print("\n-------- 7. __init_subclass__ --------\n")

class Eklenti:
    eklentiler = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Eklenti.eklentiler.append(cls.__name__)

class SesEklentisi(Eklenti):
    pass

class VideoEklentisi(Eklenti):
    pass


print(Eklenti.eklentiler)  # ['SesEklentisi', 'VideoEklentisi']
