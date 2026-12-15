#? REGEX (Regular Expression / Düzenli İfadeler)
#* Metin içinde belirli bir deseni (pattern) aramak, kontrol etmek, değiştirmek ve bölmek için kullanılır
#* Örn: E-posta formatı doğru mu, metindeki tüm telefon numaralarını bul, fazla boşlukları sil
#* Python'da "re" modülü ile kullanılır

import re

#? RAW STRING
#* Regex desenleri r"" ile yazılır. Böylece \d gibi ifadeler Python tarafından bozulmaz


#? REGEX KARAKTERLERİ

#* .        → \n hariç herhangi bir karakter            a.c    → abc, a1c, a-c
#* ^        → Metnin başı                                ^Merhaba
#* $        → Metnin sonu                                dünya$
#* [abc]    → a, b veya c'den biri
#* [^abc]   → a, b, c DIŞINDAKİ bir karakter
#* [a-z]    → Aralık: küçük harf  ([A-Z] büyük harf, [0-9] rakam)
#* |        → VEYA                                       kedi|köpek
#* ()       → Grup oluşturur ve eşleşen kısmı yakalar    (ha)+  → ha, haha
#* \        → Özel karakteri normal karakter yapar       \.  \+  \(

#* TEKRAR BELİRTEÇLERİ (kendinden önceki karakter / grup için)
#* *        → 0 veya daha fazla                          ab*    → a, ab, abb
#* +        → 1 veya daha fazla                          ab+    → ab, abb
#* ?        → 0 veya 1 (opsiyonel)                       https? → http, https
#* {n}      → Tam n kez                                  \d{3}  → 123
#* {n,}     → En az n kez
#* {n,m}    → n ile m arası                              \d{2,4}

#* ÖZEL KARAKTER SINIFLARI
#* \d → Rakam [0-9]                 \D → Rakam olmayan
#* \w → Harf, rakam, _              \W → \w olmayan (boşluk, noktalama)
#* \s → Boşluk, tab, \n             \S → Boşluk olmayan
#* \b → Kelime sınırı               \bcat\b → "cat" bulunur, "category" bulunmaz


print("------------------------------------------")
#? re.findall(desen, metin)
#* Eşleşen TÜM sonuçları liste olarak döndürür (en çok kullanılan)

metin = "Ali 20 yaşında, Ahmet 25 yaşında."
print(re.findall(r"\d+", metin))  # ['20', '25']

#* Desende grup varsa sadece grupları döndürür
print(re.findall(r"(\w+) (\d+)", metin))  # [('Ali', '20'), ('Ahmet', '25')]


#? re.search(desen, metin)
#* İLK eşleşmeyi Match nesnesi olarak döndürür, yoksa None döner

sonuc = re.search(r"\d+", metin)

if sonuc:
    print(sonuc.group())  #* group() → Eşleşen metin          → 20
    print(sonuc.span())   #* span()  → (başlangıç, bitiş) index → (4, 6)


#? re.match(desen, metin)
#* Sadece metnin BAŞINDA arar

print(re.match(r"Ali", metin))    # Match nesnesi
print(re.match(r"Ahmet", metin))  # None → başta değil


#? re.fullmatch(desen, metin)
#* Metnin TAMAMI desene uyuyor mu kontrol eder (doğrulama işlemlerinde kullanılır)

print(re.fullmatch(r"\d+", "12345"))   # Match
print(re.fullmatch(r"\d+", "123a45"))  # None


#? re.finditer(desen, metin)
#* findall gibi tüm eşleşmeleri bulur ama Match nesneleri döndürür (konum bilgisi de alınabilir)

for m in re.finditer(r"\d+", metin):
    print(m.group(), m.start(), m.end())


#? re.sub(desen, yeni, metin)
#* Eşleşen kısımları değiştirir

print(re.sub(r"\d", "*", "Telefon: 555-123-4567"))           # Telefon: ***-***-****
print(re.sub(r"\s+", " ", "Merhaba    dünya.     Python"))   #* Fazla boşlukları teke indirir
print(re.sub(r"<.*?>", "", "<p>Merhaba <b>dünya</b></p>"))   #* HTML etiketlerini siler


#? re.split(desen, metin)
#* Desene göre böler

print(re.split(r"[,; ]+", "Elma,Armut;Muz Portakal"))  # ['Elma', 'Armut', 'Muz', 'Portakal']


#? re.compile(desen)
#* Aynı desen birçok kez kullanılacaksa önceden derlenir

desen = re.compile(r"\d+")
print(desen.findall("Ali 20, Ahmet 25"))
print(desen.findall("Veli 30, Ayşe 35"))


print("------------------------------------------")
#? GRUPLAR
#* group(0) / group() → Tüm eşleşme
#* group(1), group(2) → 1., 2. parantez
#* groups()           → Tüm gruplar tuple olarak
#* (?P<isim>...)      → İsimli grup, group("isim") ile alınır
#* groupdict()        → İsimli gruplar dictionary olarak

metin = "Ad: Ali, Yaş: 25"

sonuc = re.search(r"Ad: (?P<isim>\w+), Yaş: (?P<yas>\d+)", metin)

print(sonuc.group(1), sonuc.group(2))  # Ali 25
print(sonuc.groups())                  # ('Ali', '25')
print(sonuc.group("isim"))             # Ali
print(sonuc.groupdict())               # {'isim': 'Ali', 'yas': '25'}

#* (?:...) → Gruplar ama yakalamaz (sadece gruplama için)
print(re.findall(r"(?:http|https)://\S+", "Site: https://example.com"))


#? GREEDY / LAZY
#* Varsayılan olarak *, + mümkün olan EN UZUN eşleşmeyi alır (greedy)
#* Sonuna ? eklenirse EN KISA eşleşmeyi alır (lazy)

html = "<div>Merhaba</div><div>Dünya</div>"
print(re.findall(r"<div>.*</div>", html))   # tek uzun eşleşme
print(re.findall(r"<div>.*?</div>", html))  # iki ayrı eşleşme


#? LOOKAHEAD / LOOKBEHIND
#* Kontrol eder ama kontrol edilen kısmı sonuca DAHİL ETMEZ
#* (?=...)  → Sonrasında ... var         (?!...)  → Sonrasında ... yok
#* (?<=...) → Öncesinde ... var          (?<!...) → Öncesinde ... yok

print(re.findall(r"\d+(?=TL)", "100TL 200USD 300TL"))  # ['100', '300']
print(re.findall(r"(?<=₺)\d+", "₺100 $200 ₺300"))      # ['100', '300']


#? FLAGS
#* re.IGNORECASE (re.I) → Büyük-küçük harf ayrımı yapmaz
#* re.MULTILINE  (re.M) → ^ ve $ her satırın başı/sonu için çalışır
#* re.DOTALL     (re.S) → . karakteri \n'i de kapsar
#* Birden fazla flag | ile birleştirilir

metin = "Python\nPYTHON\npython"
print(re.findall(r"^python$", metin, re.IGNORECASE | re.MULTILINE))


#? re.escape()
#* Aranacak metinde . + * gibi özel karakterler varsa onları normal karaktere çevirir

print(re.search(re.escape("10.50"), "fiyat: 10.50 TL"))


print("------------------------------------------")
#? DOĞRULAMA ÖRNEKLERİ

def kontrol(ad, desen, deger):
    durum = "geçerli" if re.fullmatch(desen, deger) else "geçersiz"
    print(f"{ad:<14}{deger:<20}{durum}")

kontrol("E-posta", r"[\w.-]+@[\w.-]+\.\w+", "test@example.com")
kontrol("Telefon", r"05\d{9}", "05551234567")
kontrol("Posta kodu", r"\d{5}", "06100")
kontrol("Tarih", r"\d{2}/\d{2}/\d{4}", "11/09/2026")
kontrol("Kullanıcı adı", r"[A-Za-z0-9_]{3,20}", "veysel_123")
kontrol("IP", r"\d{1,3}(\.\d{1,3}){3}", "192.168.1.10")

#* Şifre: en az 8 karakter, en az 1 büyük harf, 1 küçük harf, 1 rakam (lookahead ile)
kontrol("Şifre", r"(?=.*[A-Z])(?=.*[a-z])(?=.*\d).{8,}", "Python123")


#? METİNDEN BİLGİ ÇIKARMA

metin = """
Ad: Veysel
Email: test@example.com
Telefon: 05551234567
Web: https://example.com ve https://github.com/test
"""

email = re.search(r"Email:\s*([\w.-]+@[\w.-]+\.\w+)", metin)
telefon = re.search(r"Telefon:\s*(05\d{9})", metin)

print("Email:", email.group(1))
print("Telefon:", telefon.group(1))
print("Linkler:", re.findall(r"https?://\S+", metin))


#? re.error
#* Hatalı yazılmış regex deseni bu hatayı verir

try:
    re.compile(r"[abc")
except re.error as hata:
    print("Geçersiz Regex:", hata)
