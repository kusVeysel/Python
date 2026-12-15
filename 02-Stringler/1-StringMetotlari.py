#? INDEX VE SLICING (Dilimleme)
#* metin[index]                  → Tek karakter alır (index 0'dan başlar, -1 son karakter)
#* metin[başlangıç:bitiş:adım]   → Başlangıç dahil, bitiş dahil değil

metin = "Python"

print(metin[0])     # P
print(metin[-1])    # n
print(metin[0:3])   # Pyt
print(metin[2:])    # thon
print(metin[::2])   # Pto  → 2'şer atlayarak
print(metin[::-1])  # nohtyP → ters çevirir

#! String değiştirilemez (immutable): metin[0] = "J" hata verir. Metotlar yeni bir string döndürür


#? len()
#* Uzunluğu döndürür
print(len("Python"))  # 6


#? BÜYÜK / KÜÇÜK HARF

print("python".upper())        #* upper()      → PYTHON
print("PYTHON".lower())        #* lower()      → python
print("pYTHON".capitalize())   #* capitalize() → Python (ilk harf büyük, diğerleri küçük)
print("selam dünya".title())   #* title()      → Selam Dünya (her kelimenin ilk harfi büyük)
print("PyThOn".swapcase())     #* swapcase()   → pYtHoN (büyükleri küçük, küçükleri büyük yapar)

#! Türkçe karakter uyarısı: "istanbul".upper() → "ISTANBUL" (İ değil I olur)


#? strip()
#* Baştaki ve sondaki boşlukları siler
#* lstrip() → sadece soldakileri, rstrip() → sadece sağdakileri siler
#* İçine karakter verilirse o karakterleri siler

print("   text   ".strip())   # "text"
print("***text***".strip("*"))  # "text"


#? replace(eski, yeni)
#* Metindeki ifadeyi başka bir ifadeyle değiştirir

print("Merhaba Dünya".replace("Dünya", "Python"))


#? split() / join()
#* split(ayraç)      → Metni ayraçtan böler, liste döndürür (ayraç verilmezse boşluklardan böler)
#* "ayraç".join(liste) → Listenin elemanlarını ayraç ile birleştirip string yapar
#* splitlines()      → Metni satırlardan (\n) böler

print("elma,armut,muz".split(","))         # ['elma', 'armut', 'muz']
print("-".join(["elma", "armut", "muz"]))  # elma-armut-muz
print("satır1\nsatır2".splitlines())       # ['satır1', 'satır2']


#? ARAMA
#* find(x)    → x'in ilk index'ini döndürür, bulamazsa -1 döner
#* rfind(x)   → Sağdan arar (son geçtiği index)
#* index(x)   → find gibi, bulamazsa HATA verir
#* count(x)   → x'in kaç kez geçtiğini sayar
#* in         → İçinde var mı (True / False)

metin = "texttext"

print(metin.find("x"))    # 2
print(metin.rfind("x"))   # 6
print(metin.find("z"))    # -1
print(metin.count("t"))   # 4
print("xt" in metin)      # True

#* startswith(x) / endswith(x) → x ile başlıyor / bitiyor mu
print("resim.png".endswith(".png"))  # True
print("https://site.com".startswith("https"))  # True


#? KONTROL METOTLARI (True / False döndürür)

print("abc".isalpha())     #* Sadece harf mi
print("123".isdigit())     #* Sadece rakam mı
print("abc123".isalnum())  #* Harf ve rakam mı (boşluk, özel karakter olmamalı)
print("abc".islower())     #* Tamamı küçük harf mi
print("ABC".isupper())     #* Tamamı büyük harf mi
print("   ".isspace())     #* Sadece boşluk mu


#? HİZALAMA VE DOLDURMA

print("text".center(10, "*"))  #* ***text***  → toplam 10 karakter, ortalar
print("text".ljust(10, "."))   #* text......  → sola yaslar
print("text".rjust(10, "."))   #* ......text  → sağa yaslar
print("7".zfill(3))            #* 007         → soluna 0 ekler


#? partition(x)
#* Metni x'ten 3'e ayırır: (öncesi, x, sonrası) tuple döner

print("ad=Veysel".partition("="))  # ('ad', '=', 'Veysel')


#? maketrans() / translate()
#* Karakter bazlı değiştirme kuralı oluşturur ve uygular
#* str.maketrans(değişecekler, yenileri, silinecekler)

kural = str.maketrans("çğıöşü", "cgiosu")
print("çiçek döşeği".translate(kural))  # cicek dosegi
