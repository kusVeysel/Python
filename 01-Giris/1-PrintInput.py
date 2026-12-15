#? print()
#* Ekrana çıktı vermek için kullanılır

print("Python Giriş")

#* , ile birleştirilirse aralarına otomatik boşluk koyar
#* + ile birleştirilirse boşluk koymaz (sadece str + str birleşir)

ad = "Şebnem"
soyad = "Ferah"

print(ad, soyad)   # Şebnem Ferah
print(ad + soyad)  # ŞebnemFerah

#* sep → Değerlerin arasına konacak karakter (varsayılan boşluk)
#* end → Satırın sonuna konacak karakter (varsayılan \n)

print("2026", "12", "16", sep="-")  # 2026-12-16
print("Aynı", end=" ")
print("satır")


#? input()
#* Kullanıcıdan değer alır, parantez içindeki metni ekrana yazar
#! input() HER ZAMAN str döndürür. Sayı ile işlem yapılacaksa int() / float() ile çevrilmelidir

sayi = input("Bir sayı girin: ")

print(type(sayi))            # <class 'str'>
print(int(sayi) * 2)
