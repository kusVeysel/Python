#? DICTIONARY (dict)
#* Anahtar (key) - değer (value) çiftlerinden oluşur
#* Sıralıdır: Eklendiği sırayla durur
#* Değiştirilebilir
#* Key'ler benzersizdir: Aynı key tekrar yazılırsa eski değerin üzerine yazılır

araba = {
    "marka": "skoda",
    "model": "octavia",
    "renkler": ["kırmızı", "siyah"],
    "yil": 2019
}

#* 2. oluşturma yöntemi
kisi = dict(ad="Veysel", yas=19, ulke="Türkiye")


#? DEĞERE ERİŞME
#* dict["key"]     → Key yoksa KeyError hatası verir
#* dict.get("key") → Key yoksa None (veya verilen varsayılan değeri) döndürür

print(araba["marka"])
print(kisi.get("ad"))
print(kisi.get("meslek", "Belirtilmemiş"))


#? EKLEME / GÜNCELLEME
#* Key varsa değeri günceller, yoksa yeni key-value ekler

kisi["ogrenci"] = True
kisi["yas"] = 20

#* update() → Birden fazla key-value ekler / günceller
kisi.update({"sehir": "Kahramanmaraş", "yas": 21})
print(kisi)


#? SİLME

silinen = araba.pop("renkler")  #* pop(key)  → Key'i siler, değerini döndürür
son = araba.popitem()           #* popitem() → Son eklenen çifti siler, (key, value) döndürür
del araba["model"]              #* del       → Key'i siler
print(araba, "-", silinen, "-", son)

araba.clear()                   #* clear()   → Tüm elemanları siler


#? keys() / values() / items()

print(kisi.keys())    #* Tüm key'ler
print(kisi.values())  #* Tüm değerler
print(kisi.items())   #* (key, value) çiftleri

#* Döngüde kullanımı
for key, value in kisi.items():
    print(f"{key}: {value}")

#* Key var mı kontrolü
print("ad" in kisi)  # True


#? KOPYALAMA
#! yeni = kisi KOPYA OLUŞTURMAZ, copy() veya dict() kullanılır

kopya = kisi.copy()
kopya2 = dict(kisi)


#? DİĞER METOTLAR

#* setdefault(key, değer) → Key varsa değerini döndürür, yoksa ekler ve değeri döndürür
print(kisi.setdefault("ad", "Ahmet"))   # Veysel (zaten vardı)
print(kisi.setdefault("dil", "Python")) # Python (yeni eklendi)

#* fromkeys(keyler, değer) → Verilen key'lerle, hepsi aynı değere sahip dict oluşturur
print(dict.fromkeys(["a", "b", "c"], 0))  # {'a': 0, 'b': 0, 'c': 0}


#? İÇ İÇE DICTIONARY

arkadaslar = {
    "arkadas1": {"ad": "Mehmet", "yil": 2006},
    "arkadas2": {"ad": "Eren", "yil": 2009}
}

print(arkadaslar["arkadas1"]["ad"])

for key, bilgi in arkadaslar.items():
    print(key, "→", bilgi["ad"], bilgi["yil"])


#? DICT COMPREHENSION

kareler = {x: x ** 2 for x in range(1, 5)}
print(kareler)  # {1: 1, 2: 4, 3: 9, 4: 16}
