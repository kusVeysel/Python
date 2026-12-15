#? LAMBDA
#* Tek satırlık, isimsiz (anonim) fonksiyondur
#* return yazılmaz, ifadenin sonucu otomatik olarak döner
#* Genellikle map, filter, sorted gibi fonksiyonlara kısa işlem göndermek için kullanılır

# degisken = lambda parametreler: ifade

topla = lambda x: x + 10

# def topla(x):
#     return x + 10
#* ile aynıdır

print(topla(9))  # 19

carp = lambda a, b: a * b
print(carp(3, 4))  # 12


#? LAMBDA İÇİNDE KOŞUL

kontrol = lambda sayi: "pozitif" if sayi > 0 else "pozitif değil"
print(kontrol(-5))


#? FONKSİYONDAN LAMBDA DÖNDÜRME
#* Fonksiyon, ayarlanmış yeni bir fonksiyon üretebilir

def carpan(n):
    return lambda x: x * n

iki_kati = carpan(2)
uc_kati = carpan(3)

print(iki_kati(15))  # 30
print(uc_kati(15))   # 45
