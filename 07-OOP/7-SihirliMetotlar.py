#? SİHİRLİ METOTLAR (Dunder Methods)
#* __metot__ şeklinde yazılan, Python'un belirli işlemlerde OTOMATİK çağırdığı metotlardır
#* Kendi sınıflarımızda yazarak nesnelerimizin len(), +, ==, [], for gibi işlemlerle çalışmasını sağlarız

#* len(nesne)        → nesne.__len__()
#* nesne[i]          → nesne.__getitem__(i)
#* nesne1 + nesne2   → nesne1.__add__(nesne2)
#* nesne1 == nesne2  → nesne1.__eq__(nesne2)
#* print(nesne)      → nesne.__str__()   (1-SinifVeNesne.py)


#? __len__, __getitem__, __setitem__, __delitem__
#* Nesnenin liste gibi kullanılmasını sağlar
print("------------------------------------------")

class OzelListe:
    def __init__(self, elemanlar):
        self.elemanlar = elemanlar

    def __len__(self):                     #* len(nesne)
        return len(self.elemanlar)

    def __getitem__(self, index):          #* nesne[index]
        return self.elemanlar[index]

    def __setitem__(self, index, deger):   #* nesne[index] = deger
        self.elemanlar[index] = deger

    def __delitem__(self, index):          #* del nesne[index]
        del self.elemanlar[index]


liste = OzelListe([1, 7, 19, 12, 5])

print(len(liste))   # 5
print(liste[3])     # 12
liste[3] = 100
print(liste[3])     # 100
del liste[3]
print(liste[3])     # 5 → silinen elemanın yerine sonraki geldi


#? KARŞILAŞTIRMA: __eq__, __ne__, __lt__, __le__, __gt__, __ge__
#* ==  !=  <  <=  >  >=  operatörlerinin nesnelerle çalışmasını sağlar
print("------------------------------------------")

class Ogrenci:
    def __init__(self, ad, notu):
        self.ad = ad
        self.notu = notu

    def __eq__(self, diger):   #* ==
        return self.notu == diger.notu

    def __lt__(self, diger):   #* <  (sorted() ve max() da bunu kullanır)
        return self.notu < diger.notu

    def __repr__(self):
        return f"{self.ad}({self.notu})"


o1 = Ogrenci("Ali", 70)
o2 = Ogrenci("Ayşe", 90)
o3 = Ogrenci("Veli", 80)

print(o1 == o2)            # False
print(o1 < o2)             # True
print(sorted([o2, o1, o3]))  # __lt__ sayesinde sıralanabildi
print(max([o1, o2, o3]))


#? ARİTMETİK: __add__, __sub__, __mul__, __truediv__ ...
#* +  -  *  /  operatörlerinin nesnelerle çalışmasını sağlar
#* Diğerleri: __floordiv__ (//), __mod__ (%), __pow__ (**), __neg__ (-nesne), __abs__ (abs())
print("------------------------------------------")

class Vektor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, diger):   #* +
        return Vektor(self.x + diger.x, self.y + diger.y)

    def __sub__(self, diger):   #* -
        return Vektor(self.x - diger.x, self.y - diger.y)

    def __mul__(self, sayi):    #* *
        return Vektor(self.x * sayi, self.y * sayi)

    def __str__(self):
        return f"({self.x}, {self.y})"


v1 = Vektor(2, 3)
v2 = Vektor(5, 1)

print(v1 + v2)  # (7, 4)
print(v1 - v2)  # (-3, 2)
print(v1 * 3)   # (6, 9)


#? __call__
#* Nesnenin fonksiyon gibi çağrılmasını sağlar → nesne()
print("------------------------------------------")

class Carpan:
    def __init__(self, katsayi):
        self.katsayi = katsayi

    def __call__(self, x):
        return x * self.katsayi


iki_kati = Carpan(2)
print(iki_kati(5))         # 10
print(callable(iki_kati))  # True


#? ITERATOR: iter(), next(), __iter__, __next__
#* iter(dizi) → Diziden bir iterator oluşturur
#* next(it)   → Iterator'ın sıradaki elemanını verir, eleman kalmazsa StopIteration hatası verir
#* for döngüsü arka planda bu şekilde çalışır
print("------------------------------------------")

meyveler = ("Üzüm", "Çilek", "İncir")
it = iter(meyveler)

print(next(it))  # Üzüm
print(next(it))  # Çilek
print(next(it))  # İncir

#* Kendi sınıfımızın for döngüsünde kullanılabilmesi için __iter__ ve __next__ yazılır

class Sayac:
    def __init__(self, maksimum):
        self.maksimum = maksimum
        self.simdiki = 0

    def __iter__(self):   #* iter(nesne) → iterator döndürür
        return self

    def __next__(self):   #* next(nesne) → sıradaki değeri döndürür
        if self.simdiki < self.maksimum:
            self.simdiki += 1
            return self.simdiki
        raise StopIteration  #* Döngünün bitmesini sağlar


for sayi in Sayac(5):
    print(sayi, end=" ")  # 1 2 3 4 5
print()


#? __getattr__
#* Nesnede OLMAYAN bir özelliğe erişilmeye çalışıldığında çalışır
print("------------------------------------------")

class Ayarlar:
    def __init__(self):
        self.tema = "koyu"

    def __getattr__(self, isim):
        return f"'{isim}' ayarı bulunamadı"


ayar = Ayarlar()
print(ayar.tema)  # koyu       → var olduğu için __getattr__ çalışmaz
print(ayar.dil)   # 'dil' ayarı bulunamadı
