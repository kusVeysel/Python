#? IMPORT ŞEKİLLERİ
#* Modül ile aynı klasörde olmalıdır

#* import modul              → modul.isim şeklinde kullanılır
#* import modul as kisa_ad   → kisa_ad.isim şeklinde kullanılır
#* from modul import isim    → Sadece istenen alınır, doğrudan isim ile kullanılır
#* from modul import *       → Hepsi alınır, doğrudan isimle kullanılır
#!   (* önerilmez: hangi ismin nereden geldiği belli olmaz, isimler çakışabilir)

import BenimModulum as bm
from BenimModulum import selamla

print(bm.sayi)
print(bm.selamla("CSharp"))
print(selamla("Java"))

print(f"ad: {bm.kisi['ad']}")
print(f"yaş: {bm.kisi['yas']}")
print(f"ülke: {bm.kisi['ulke']}")
