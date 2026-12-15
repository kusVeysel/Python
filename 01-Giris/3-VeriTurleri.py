#? VERİ TÜRLERİ

isim = "Veysel"                   #* str        → metin
yas = 24                          #* int        → tam sayı
kilo = 84.15                      #* float      → ondalıklı sayı
karmasik = 2j                     #* complex    → karmaşık sayı
liste = ["Elma", "Armut"]         #* list       → sıralı, değiştirilebilir
demet = ("Kırmızı", "Mavi")       #* tuple      → sıralı, değiştirilemez
aralik = range(7)                 #* range      → 0'dan 6'ya kadar sayılar
sozluk = {"ad": "Veysel"}         #* dict       → anahtar-değer çiftleri
kume = {"ad", "soyad"}            #* set        → sırasız, tekrarsız
dondurulmus = frozenset({"a"})    #* frozenset  → değiştirilemeyen set
dogru_mu = True                   #* bool       → True / False
bos = None                        #* NoneType   → değer yok (diğer dillerdeki null)


#? type()
#* Değişkenin tipini gösterir

print(type(isim))  # <class 'str'>
print(type(yas))   # <class 'int'>


#? CASTING (Tip Dönüşümü)

x = str(7)      # "7"
y = int("7")    # 7
z = float(7)    # 7.0

print(x, type(x))
print(y, type(y))
print(z, type(z))

print(int(9.8))      # 9 → ondalık kısmı atar, yuvarlamaz
print(bool(0))       # False → 0, "", [], None False sayılır
print(bool("abc"))   # True

#! int("abc") veya int("12.5") hata (ValueError) verir


#? E KULLANIMI
#* Bilimsel gösterimdir, sonuç float olur

print(2e4)    # 20000.0
print(5e-3)   # 0.005
