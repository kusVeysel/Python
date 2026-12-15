#? @property (Getter / Setter / Deleter)
#* Bir metodu, parantez kullanmadan özellik (attribute) gibi kullanmamızı sağlar
#* Değer okunurken / atanırken kontrol yapmak için kullanılır (örn. yaş negatif olamaz)

#* Getter  → @property                : Değer okunurken çalışır       → nesne.yas
#* Setter  → @ozellik_adi.setter      : Değer atanırken çalışır       → nesne.yas = 20
#* Deleter → @ozellik_adi.deleter     : Değer silinirken çalışır      → del nesne.yas

#! Asıl veri genellikle _ ile başlayan bir değişkende tutulur (_yas)
#! Property ile aynı ismi kullanmak (self.yas) sonsuz döngüye neden olur


class Kisi:
    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas  #* Burada da setter çalışır, böylece ilk değer de kontrol edilir

    @property
    def yas(self):  #* Getter
        return self._yas

    @yas.setter
    def yas(self, yeni_yas):  #* Setter
        if yeni_yas < 0:
            raise ValueError("Yaş negatif olamaz!")
        self._yas = yeni_yas

    @yas.deleter
    def yas(self):  #* Deleter
        print("Yaş siliniyor...")
        del self._yas

    @property
    def bilgi(self):  #* Sadece getter varsa özellik salt okunurdur (değer atanamaz)
        return f"{self.ad}, {self._yas} yaşında"


k1 = Kisi("Veysel", 19)

print(k1.yas)     #* Getter çalışır (parantez yok)
k1.yas = 20       #* Setter çalışır
print(k1.bilgi)

try:
    k1.yas = -5   #* Setter içindeki kontrol hata verir
except ValueError as hata:
    print("Hata:", hata)

del k1.yas        #* Deleter çalışır
