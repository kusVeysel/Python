#? DEĞİŞKEN OLUŞTURMA
#* Python'da değişkenin tipi yazılmaz, atanan değer değişkenin tipini belirler
#* Aynı değişkene sonradan farklı tipte değer atanabilir

a = 1         # a şu an int
a = "veysel"  # a şu an str

print(f"a → {a}, tipi → {type(a)}")


#? İSİMLENDİRME KURALLARI
#* Harf, rakam ve "_" içerebilir
#* Rakamla başlayamaz
#* Python anahtar kelimeleri (if, for, class ...) isim olarak kullanılamaz
#* Büyük-küçük harf duyarlıdır (isim ve Isim farklı değişkenlerdir)

# 1degisken  → yanlış
# degisken1  → doğru
# ogrenci_adi → Python'da önerilen yazım şekli (snake_case)


#? ÇOKLU ATAMA

x, y, z = 1, 2, 3
print(x, y, z)

#* İki değişkenin değerini yer değiştirme
x, y = y, x
print(x, y)  # 2 1


#? UNPACKING (Değerleri Açma)
#* Bir listenin/tuple'ın elemanları sırasıyla değişkenlere atanır
#* Değişken sayısı eleman sayısına eşit olmalıdır

renkler = ["beyaz", "kırmızı", "gri"]
r1, r2, r3 = renkler
print(r1, r2, r3)

#* * ile kalan elemanlar liste olarak toplanır
ilk, *kalanlar = [10, 20, 30, 40]
print(ilk)       # 10
print(kalanlar)  # [20, 30, 40]


#? GLOBAL / LOCAL DEĞİŞKENLER
#* Global: Fonksiyon dışında tanımlanır, her yerden okunabilir
#* Local: Fonksiyon içinde tanımlanır, sadece o fonksiyon içinde kullanılabilir
#* global anahtar kelimesi ile fonksiyon içinden global değişken oluşturulabilir / değiştirilebilir

metin = "global değişken"

def fonksiyon():
    yerel = "local değişken"  # dışarıdan erişilemez
    global sayac
    sayac = 1
    print(metin, "-", yerel)

fonksiyon()
print(sayac)  # global yapıldığı için dışarıdan erişilebildi
