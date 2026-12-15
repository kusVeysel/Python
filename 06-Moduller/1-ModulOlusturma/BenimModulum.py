#? MODÜL
#* Her .py dosyası bir modüldür
#* İçindeki değişken, fonksiyon ve sınıflar başka dosyalarda import edilerek kullanılabilir
#* Bu dosya Kod.py tarafından import ediliyor

sayi = 7

def selamla(isim="Python"):
    return f"Hello {isim}"

kisi = {
    "ad": "Veysel",
    "yas": 19,
    "ulke": "Türkiye"
}


#? if __name__ == "__main__"
#* Bu blok sadece dosya DOĞRUDAN çalıştırıldığında çalışır
#* Dosya başka bir yerden import edildiğinde çalışmaz
#* Modülü test etmek için kullanılır

if __name__ == "__main__":
    print("BenimModulum doğrudan çalıştırıldı")
    print(selamla("Test"))
