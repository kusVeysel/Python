#? STRING FORMATLAMA

isim = "Veysel KUŞ"
yas = 19
fiyat = 19.563480


#? f-string (En çok kullanılan ve önerilen yöntem)
#* Stringin başına f yazılır, değişkenler { } içine yazılır
#* { } içinde işlem de yapılabilir

print(f"Merhaba {isim}, yaşım {yas}")
print(f"5 yıl sonra {yas + 5} yaşında olacağım")


#? format()
#* Eski yöntemdir, { } yerlerine sırayla değer yerleştirir

print("Merhaba {}, yaşım {}".format(isim, yas))
print("Merhaba {0}, yaşım {1}. {0}".format(isim, yas))  # index ile


#? BİÇİMLENDİRME KURALLARI
#* { değer : kural } şeklinde yazılır, hem f-string hem format() ile çalışır

#* Ondalık basamak → .2f virgülden sonra 2 basamak gösterir
print(f"{fiyat:.2f}")        # 19.56

#* Binlik ayırıcı → , veya _
print(f"{1250000:,}")        # 1,250,000
print(f"{1250000:_}")        # 1_250_000

#* Yüzde → % sayıyı 100 ile çarpıp yüzde olarak yazar
print(f"{0.756:.1%}")        # 75.6%

#* İşaret → + pozitif sayının önüne de işaret koyar
print(f"{7:+}")              # +7

#* Hizalama → < sola, > sağa, ^ ortaya. Sayı toplam genişliktir
print(f"|{'Ad':<10}|")       # |Ad        |
print(f"|{'Ad':>10}|")       # |        Ad|
print(f"|{'Ad':^10}|")       # |    Ad    |
print(f"|{'Ad':*^10}|")      # |****Ad****| → boşluk yerine * ile doldurur

#* Başa sıfır ekleme
print(f"{7:03}")             # 007

#* Sayı tabanları → b: ikilik, o: sekizlik, x: onaltılık
print(f"{6:b} {19:o} {250:x}")  # 110 23 fa


#? ÖRNEK: TABLO ŞEKLİNDE YAZDIRMA

urunler = [("Kalem", 12.5), ("Defter", 45), ("Silgi", 7.25)]

for ad, tutar in urunler:
    print(f"{ad:<10}{tutar:>8.2f} TL")
