#? map(fonksiyon, dizi)
#* Dizinin her elemanına fonksiyonu uygular
#* Sonuç map nesnesi döner, list() ile listeye çevrilir
#* Birden fazla dizi gönderilirse elemanları sırayla eşleştirir

def iki_kati(x):
    return x * 2

sayilar = [1, 2, 3, 4, 5]

print(list(map(iki_kati, sayilar)))  # [2, 4, 6, 8, 10]

#* lambda ile
print(list(map(lambda x: x * 2, sayilar)))

#* Birden fazla dizi
print(list(map(lambda x, y: x + y, [7, 3, 5], [34, 83, 4])))  # [41, 86, 9]

#* Sık kullanım: input'tan gelen sayıları int'e çevirme
print(list(map(int, "10 20 30".split())))  # [10, 20, 30]

#* Aynı işlem list comprehension ile de yapılabilir
print([x * 2 for x in sayilar])


#? filter(fonksiyon, dizi)
#* Fonksiyonun True döndürdüğü elemanları getirir (filtreler)

liste = [1, 2, 3, 4, 5, 6, 7, 8]

print(list(filter(lambda x: x % 2 == 0, liste)))  # [2, 4, 6, 8]


#? sorted(dizi, key=..., reverse=...)
#* Sıralanmış yeni liste döndürür
#* reverse=True → büyükten küçüğe
#* key → Neye göre sıralanacağını belirleyen fonksiyon

print(sorted(liste, reverse=True))

degerler = [1, 7, -2, -8, 4]
print(sorted(degerler, key=abs))  # mutlak değere göre: [1, -2, 4, 7, -8]

isimler = ["Ahmet", "Ali", "Mustafa"]
print(sorted(isimler, key=len))   # uzunluğa göre

ogrenciler = [("Ali", 85), ("Ayşe", 92), ("Veli", 70)]
print(sorted(ogrenciler, key=lambda x: x[1], reverse=True))  # nota göre
