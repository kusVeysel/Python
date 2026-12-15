#? JSON
#* JSON, verilerin saklanması ve programlar/API'ler arasında aktarılması için kullanılan metin formatıdır
#* Python dictionary'sine çok benzer: {"ad": "Veysel", "yas": 19}
#* JSON Python'a çevrildiğinde: object → dict, array → list, true → True, null → None olur

import json
import os

KLASOR = os.path.dirname(os.path.abspath(__file__))


kisi = {
    "ad": "Veysel",
    "yas": 19,
    "sehir": "Kahramanmaraş",
    "hobiler": ["Kod yazma", "Film İzleme", "Masa Tenisi"],
    "ogrenci": True
}


#? json.dumps() → Python verisi → JSON string

json_metin = json.dumps(
    kisi,
    ensure_ascii=False,  #* Türkçe karakterleri ş gibi kodlamadan, olduğu gibi yazar
    indent=4,            #* 4 boşluk girintili, okunabilir şekilde yazar
    sort_keys=True       #* Anahtarları alfabetik sıralar
)

print(json_metin)
print(type(json_metin))  # str


#? json.loads() → JSON string → Python verisi

metin = '{"ad": "Ali", "yas": 25, "aktif": true, "adres": null}'
veri = json.loads(metin)

print(veri)
print(type(veri))   # dict
print(veri["ad"])


print("------------------------------------------")
#? json.dump() → Python verisi → JSON DOSYASINA yazar

with open(os.path.join(KLASOR, "kisi.json"), "w", encoding="utf-8") as f:
    json.dump(kisi, f, ensure_ascii=False, indent=4)


#? json.load() → JSON DOSYASINI okur → Python verisi

with open(os.path.join(KLASOR, "data.json"), "r", encoding="utf-8") as f:
    veri = json.load(f)

print(veri["name"], veri["age"], veri["city"])

for hobi in veri["hobbies"]:
    print("-", hobi)


#? ÖRNEK: JSON dosyasındaki veriyi güncelleme
#* Oku → Python'da değiştir → Tekrar yaz

dosya = os.path.join(KLASOR, "kisi.json")

with open(dosya, "r", encoding="utf-8") as f:
    veri = json.load(f)

veri["yas"] += 1
veri["hobiler"].append("Kitap Okuma")

with open(dosya, "w", encoding="utf-8") as f:
    json.dump(veri, f, ensure_ascii=False, indent=4)

print(veri)


#? Kısa Mantık
#* s ile bitenler (dumps / loads) string ile, s'siz olanlar (dump / load) dosya ile çalışır

#* dumps() : Python → JSON string
#* loads() : JSON string → Python
#* dump()  : Python → JSON dosyası
#* load()  : JSON dosyası → Python
