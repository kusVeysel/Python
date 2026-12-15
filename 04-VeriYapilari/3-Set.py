#? SET
#* Sırasızdır: Index ile erişilemez, yazdırıldığında sıra farklı gelebilir
#* Tekrar eden eleman olamaz: Aynı eleman bir kez tutulur
#* Eleman eklenip silinebilir ama var olan eleman değiştirilemez
#* Tekrarları silmek ve küme işlemleri (kesişim, birleşim, fark) için kullanılır

#! Boş set {} ile değil set() ile oluşturulur. {} boş dictionary oluşturur

meyveler = {"Elma", "Armut", "Elma"}
print(meyveler)  # {'Elma', 'Armut'} → tekrar eden Elma bir kez yazıldı

#* Listedeki tekrarları silme
sayilar = [1, 2, 2, 3, 3, 3]
print(list(set(sayilar)))  # [1, 2, 3]


#? EKLEME

meyveler.add("Kiraz")                 #* add(x)    → Tek eleman ekler
meyveler.update(["Muz", "Ayva"])      #* update(x) → Başka bir dizinin elemanlarını ekler
print(meyveler)


#? SİLME

meyveler.remove("Muz")    #* remove(x)  → Siler, eleman yoksa HATA verir
meyveler.discard("Nar")   #* discard(x) → Siler, eleman yoksa hata VERMEZ
silinen = meyveler.pop()  #* pop()      → Rastgele bir elemanı siler ve döndürür
print(meyveler, "- silinen:", silinen)

meyveler.clear()          #* clear()    → Tüm elemanları siler
print(meyveler)  # set()


#? KÜME İŞLEMLERİ
#* Her işlemin metot ve operatör ile yazımı vardır

a = {1, 2, 3, 4, 5, 6}
b = {1, 2, 3, 5, 7}

print(a & b)  #* intersection()         → Kesişim: ikisinde de olanlar        {1, 2, 3, 5}
print(a | b)  #* union()                → Birleşim: tüm elemanlar             {1, 2, 3, 4, 5, 6, 7}
print(a - b)  #* difference()           → Fark: a'da olup b'de olmayanlar     {4, 6}
print(a ^ b)  #* symmetric_difference() → Sadece birinde olanlar              {4, 6, 7}

print(a.intersection(b))  # metot ile yazımı

#* _update ile biten metotlar yeni set döndürmez, var olan seti değiştirir
#* intersection_update(), difference_update(), symmetric_difference_update()


#? KONTROL METOTLARI

x = {1, 2}
y = {1, 2, 3}

print(x.issubset(y))     #* issubset()   → x'in tüm elemanları y'de var mı (alt küme mi)   True
print(y.issuperset(x))   #* issuperset() → y, x'in tüm elemanlarını kapsıyor mu             True
print(x.isdisjoint({9})) #* isdisjoint() → Hiç ortak eleman yok mu                          True
