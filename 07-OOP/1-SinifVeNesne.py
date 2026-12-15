#? SINIF (class) VE NESNE (object)
#* Sınıf: Bir şablondur. Nesnelerin hangi özelliklere ve metotlara sahip olacağını belirler
#* Nesne: Sınıftan üretilen somut örnektir (instance)
#* Örn: Araba bir sınıftır, "beyaz Skoda Superb" o sınıftan üretilmiş bir nesnedir

#? __init__ (Constructor / Yapıcı Metot)
#* Nesne oluşturulduğunda otomatik çalışır
#* Nesneye başlangıç değerlerini vermek için kullanılır

#? self
#* Oluşturulan nesnenin kendisini temsil eder
#* self.marka → o nesnenin marka özelliği,  marka → constructor'a gönderilen parametre
#* Sınıf içindeki her metodun ilk parametresi self olmalıdır


class Arac:
    tekerlek = 4  #* Class attribute → Tüm nesneler için ORTAK değer

    def __init__(self, marka, model, renk):
        self.marka = marka  #* Instance attribute → Her nesneye ÖZEL değer
        self.model = model
        self.renk = renk

    def bilgi(self):  #* Metot → Sınıf içindeki fonksiyon
        return f"{self.marka} {self.model} ({self.renk})"


arac1 = Arac("Skoda", "Superb", "Beyaz")
arac2 = Arac("Honda", "Civic", "Yeşil")

print(arac1.marka)       #* Özelliğe erişim
print(arac2.bilgi())     #* Metot çağırma
print(arac1.tekerlek, arac2.tekerlek)  # ortak değer

arac1.renk = "Siyah"     #* Özellik güncelleme
print(arac1.bilgi())


#? __str__ / __repr__
#* __str__  → print(nesne) yazıldığında ne görüneceğini belirler (kullanıcı için okunabilir metin)
#* __repr__ → Nesnenin geliştirici için açıklayıcı gösterimi (debug, liste içinde yazdırma)
#* Yazılmazlarsa print(nesne) → <__main__.Kisi object at 0x...> gibi anlamsız bir çıktı verir

class Kisi:
    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas

    def __str__(self):
        return f"{self.ad}, {self.yas} yaşında"

    def __repr__(self):
        return f"Kisi(ad={self.ad!r}, yas={self.yas!r})"


k1 = Kisi("Veysel", 19)
print(k1)          #* __str__ çalışır
print(repr(k1))    #* __repr__ çalışır
print([k1])        #* Liste içindeki nesneler __repr__ ile yazdırılır

#* __init__, __str__ gibi Dunder (sihirli) metotlar Python tarafından otomatik çağrılır
#* Kendi yazdığımız metotları (bilgi() gibi) ise nesne üzerinden kendimiz çağırırız
