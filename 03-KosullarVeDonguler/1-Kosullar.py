#? IF - ELIF - ELSE
#* if   → Koşul doğruysa çalışır
#* elif → Önceki koşullar yanlışsa ve bu koşul doğruysa çalışır (istenildiği kadar yazılabilir)
#* else → Hiçbir koşul doğru değilse çalışır
#! Python'da bloklar girinti (4 boşluk) ile belirlenir. Girinti hatalı olursa kod çalışmaz

sayi1 = 10
sayi2 = 5

if sayi1 > sayi2:
    print("sayi1 daha büyük")
elif sayi1 == sayi2:
    print("sayılar eşit")
else:
    print("sayi1 daha küçük")


#? BİRDEN FAZLA KOŞUL
#* and / or / not ile koşullar birleştirilebilir

yas = 20
ehliyet = True

if yas >= 18 and ehliyet:
    print("Araba kullanabilir")


#? BOŞ / DOLU KONTROLÜ
#* 0, "", [], {}, None → False kabul edilir. Bu yüzden doğrudan if içinde kullanılabilir

liste = []

if not liste:
    print("Liste boş")


#? TERNARY (Tek Satırda if-else)
#* değişken = doğruysa_değer if koşul else yanlışsa_değer

sayi = 7
sonuc = "pozitif" if sayi > 0 else "pozitif değil"
print(sonuc)
