#? FONKSİYON
#* Tekrar tekrar kullanılacak kodları bir isim altında toplamamızı sağlar
#* def ile tanımlanır, adıyla ve () ile çağrılır

# def fonksiyon_adi(parametreler):
#     işlemler
#
# fonksiyon_adi(argümanlar)

def selamla(isim):
    print(f"Merhaba {isim}!")

selamla("Veysel")


#? return
#* Fonksiyonun sonucunu geri döndürür, return'den sonraki kodlar çalışmaz
#* return yazılmazsa fonksiyon None döndürür
#* Birden fazla değer döndürülebilir (tuple olarak döner)

def kare(x):
    return x * x

print(kare(5))  # 25

def bol(a, b):
    return a // b, a % b

bolum, kalan = bol(17, 5)
print(bolum, kalan)  # 3 2


#? VARSAYILAN (DEFAULT) PARAMETRE
#* Değer gönderilmezse varsayılan değer kullanılır

def ulke_yaz(ulke="Türkiye"):
    print(f"Benim ülkem: {ulke}")

ulke_yaz()           # Türkiye
ulke_yaz("İsviçre")  # İsviçre


#? KEYWORD (İSİMLİ) ARGÜMAN
#* Parametre adı yazılarak değer gönderilirse sıra önemli olmaz

def bilgi(ad, soyad, yas):
    print(ad, soyad, yas)

bilgi(yas=19, soyad="KUŞ", ad="Veysel")


#? *args
#* Kaç argüman geleceği belli değilse kullanılır
#* Gelen tüm argümanlar tuple olarak toplanır

def topla(*args):
    print(args)  # (1, 2, 3, 4)
    return sum(args)

print(topla(1, 2, 3, 4))


#? **kwargs
#* Kaç tane isimli argüman geleceği belli değilse kullanılır
#* Gelen argümanlar dictionary olarak toplanır

def profil(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

profil(ad="Veysel", sehir="Kahramanmaraş", dil="Python")

#* * → normal argümanlar (tuple), ** → key=value argümanlar (dict)


#? FONKSİYONU PARAMETRE OLARAK GÖNDERME
#* Python'da fonksiyonlar da bir değerdir, başka fonksiyona gönderilebilir

def yedi_ile_carp(sayi):
    return sayi * 7

def uygula(fonksiyon, deger):
    return fonksiyon(deger)

print(uygula(yedi_ile_carp, 10))  # 70


#? İÇ İÇE FONKSİYON
#* Fonksiyon içinde fonksiyon tanımlanabilir, içteki fonksiyon dışarıdan çağrılamaz

def dis_fonksiyon(isim):
    def selam():
        return f"Hello {isim}"
    return selam()

print(dis_fonksiyon("Veysel"))


#? RECURSION (Özyinelemeli Fonksiyon)
#* Fonksiyonun kendi kendini çağırmasıdır
#! Mutlaka bir durma koşulu olmalıdır, yoksa RecursionError hatası oluşur

def faktoriyel(n):
    if n < 0:
        raise ValueError("Faktöriyel negatif sayılar için tanımlı değildir.")  #* raise ile kendimiz hata oluştururuz
    if n <= 1:
        return 1
    return n * faktoriyel(n - 1)

print(faktoriyel(5))  # 120


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(10):
    print(fibonacci(i), end=" ")  # 0 1 1 2 3 5 8 13 21 34
print()
