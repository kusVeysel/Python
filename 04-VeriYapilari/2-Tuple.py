#? TUPLE
#* Sıralıdır: Elemanlar eklendiği sırayla durur, index ile erişilir
#* Değiştirilemez: Oluşturulduktan sonra eleman eklenemez, silinemez, güncellenemez
#* Tekrar eden eleman olabilir
#* Değişmemesi gereken veriler için kullanılır (örn. koordinat, RGB renk, ay isimleri)

meyveler = ("çilek", "armut", "elma", "ayva", "muz")

print(meyveler[0])
print(meyveler[1:3])
print(len(meyveler))

#! Tek elemanlı tuple oluştururken sona virgül konmalıdır
a = ("karpuz",)  # tuple
b = ("kavun")    # str
print(type(a), type(b))


#? METOTLAR
#* Değiştirilemediği için sadece 2 metodu vardır

sayilar = (1, 2, 2, 3)
print(sayilar.count(2))  #* count(x) → x kaç kez geçiyor
print(sayilar.index(3))  #* index(x) → x'in ilk index'i


#? TEKRARLAMA VE BİRLEŞTİRME

print((1, 2) * 2)      # (1, 2, 1, 2)
print((1, 2) + (3,))   # (1, 2, 3)


#? UNPACKING
#* * ile kalan elemanlar liste olarak toplanır

x, y, *z = meyveler
print(x)  # çilek
print(y)  # armut
print(z)  # ['elma', 'ayva', 'muz']


#? TUPLE ↔ LİSTE
#* Tuple değiştirilmek istenirse listeye çevrilip tekrar tuple yapılabilir

liste = list(meyveler)
liste.append("kiraz")
meyveler = tuple(liste)
print(meyveler)
