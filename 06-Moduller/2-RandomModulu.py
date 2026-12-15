#? RANDOM MODÜLÜ
#* Rastgele sayı üretmek ve rastgele seçim yapmak için kullanılır

import random


#? random()
#* 0 ile 1 arasında (1 dahil değil) rastgele float üretir
print(random.random())


#? randint(başlangıç, bitiş)
#* İki sayı arasında rastgele tam sayı üretir (ikisi de DAHİL)
print(random.randint(1, 10))


#? randrange(başlangıç, bitiş, adım)
#* range() gibi çalışır, bitiş dahil değildir
print(random.randrange(0, 101, 10))  # 0, 10, 20 ... 100'den biri


#? uniform(başlangıç, bitiş)
#* İki sayı arasında rastgele float üretir
print(round(random.uniform(10, 30), 2))


#? choice(dizi)
#* Diziden rastgele 1 eleman seçer
renkler = ["beyaz", "kırmızı", "yeşil", "sarı", "siyah"]
print(random.choice(renkler))


#? choices(dizi, weights=[...], k=adet)
#* Diziden k adet seçim yapar, aynı eleman birden fazla gelebilir
#* weights → Seçilme ağırlıkları (büyük olan daha çok gelir)
print(random.choices(["kiraz", "çilek", "muz"], weights=[10, 3, 1], k=5))


#? sample(dizi, k=adet)
#* Diziden TEKRARSIZ k adet eleman seçer (örn. loto, kura çekimi)
print(random.sample(range(1, 50), k=6))


#? shuffle(liste)
#* Listeyi karıştırır, yeni liste döndürmez, var olan listeyi değiştirir
arabalar = ["skoda", "bmw", "audi", "nissan", "toyota"]
random.shuffle(arabalar)
print(arabalar)


#? seed(sayi)
#* Aynı seed verilirse her çalıştırmada AYNI rastgele sayılar üretilir
#* Test yaparken sonuçların tekrarlanabilir olması için kullanılır
random.seed(42)
print(random.randint(1, 100), random.randint(1, 100))  # her seferinde aynı


#? ÖRNEK: Rastgele şifre üretme
import string

karakterler = string.ascii_letters + string.digits  # a-z A-Z 0-9
sifre = "".join(random.choices(karakterler, k=10))
print(sifre)
