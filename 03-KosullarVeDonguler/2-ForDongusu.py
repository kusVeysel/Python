#? FOR DÖNGÜSÜ
#* Bir dizinin (liste, string, tuple, range ...) elemanlarını sırayla tek tek dolaşır
#* Her turda sıradaki eleman değişkene atanır

# for degisken in dizi:
#     yapılacak işlemler

meyveler = ["Üzüm", "Portakal", "Çilek", "Ananas"]

for meyve in meyveler:
    print(meyve)


#? range()
#* range(bitiş)                 → 0'dan bitiş-1'e kadar
#* range(başlangıç, bitiş)      → başlangıç dahil, bitiş dahil değil
#* range(başlangıç, bitiş, adım)

for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4
print()

for i in range(10, 0, -2):
    print(i, end=" ")  # 10 8 6 4 2
print()


#? break / continue
#* break    → Döngüyü tamamen bitirir
#* continue → O turu atlar, döngünün başına döner

for meyve in meyveler:
    if meyve == "Portakal":
        continue  # Portakal yazdırılmaz
    if meyve == "Ananas":
        break     # Ananas'a gelince döngü biter
    print(meyve)


#? enumerate()
#* Elemanla birlikte index numarasını da verir

for index, meyve in enumerate(meyveler, start=1):
    print(index, meyve)


#? zip()
#* Birden fazla listeyi aynı anda dolaşır

isimler = ["Ali", "Ayşe"]
yaslar = [20, 22]

for isim, yas in zip(isimler, yaslar):
    print(isim, yas)


#? LIST COMPREHENSION
#* Döngü ile tek satırda liste oluşturma
#* [ifade for eleman in dizi if koşul]

kareler = [x ** 2 for x in range(1, 6)]
print(kareler)  # [1, 4, 9, 16, 25]

ciftler = [x for x in range(10) if x % 2 == 0]
print(ciftler)  # [0, 2, 4, 6, 8]


#? pass
#* Bloğun içi boş bırakılamaz. Sonra doldurulacak yerlerde pass yazılır

for i in range(3):
    pass
