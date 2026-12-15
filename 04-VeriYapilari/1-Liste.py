#? LİSTE (list)
#* Sıralıdır: Elemanlar eklendiği sırayla durur, index ile erişilir
#* Değiştirilebilir: Eleman eklenebilir, silinebilir, güncellenebilir
#* Tekrar eden eleman olabilir

meyveler = ["Elma", "Armut", "Kiraz"]

print(meyveler[0])     # Elma
print(meyveler[-1])    # Kiraz
print(meyveler[0:2])   # ['Elma', 'Armut'] → slicing string'deki gibi çalışır
print(len(meyveler))   # 3

meyveler[1] = "Ayva"   #* Eleman güncelleme
print(meyveler)


#? EKLEME

meyveler.append("Muz")         #* append(x)    → Sona ekler
meyveler.insert(1, "Limon")    #* insert(i, x) → Belirtilen index'e ekler
meyveler.extend(["Üzüm", "Nar"])  #* extend(liste) → Başka listenin elemanlarını sona ekler
print(meyveler)

#* + ile iki liste birleştirilebilir
print([1, 2] + [3, 4])  # [1, 2, 3, 4]


#? SİLME

silinen = meyveler.pop()       #* pop()    → Son elemanı siler ve döndürür
meyveler.pop(0)                #* pop(i)   → Belirtilen index'teki elemanı siler
meyveler.remove("Muz")         #* remove(x)→ Değeri x olan İLK elemanı siler (yoksa hata verir)
del meyveler[0]                #* del      → index veya aralık siler: del liste[1:3]
print(meyveler, "- silinen:", silinen)

meyveler.clear()               #* clear()  → Tüm elemanları siler
print(meyveler)  # []


#? SIRALAMA

sayilar = [5, 2, 9, 1]

sayilar.sort()                 #* sort() → Listeyi küçükten büyüğe sıralar (listeyi değiştirir)
print(sayilar)
sayilar.sort(reverse=True)     #* reverse=True → Büyükten küçüğe
print(sayilar)
sayilar.reverse()              #* reverse() → Sırayı ters çevirir
print(sayilar)

#* sorted(liste) → Listeyi değiştirmeden sıralanmış YENİ liste döndürür
print(sorted([3, 1, 2]))


#? ARAMA VE SAYMA

harfler = ["a", "b", "a", "c"]

print(harfler.index("b"))  #* index(x) → x'in ilk index'i
print(harfler.count("a"))  #* count(x) → x kaç kez geçiyor
print("c" in harfler)      #* in       → listede var mı


#? HAZIR FONKSİYONLAR

notlar = [70, 85, 90, 60]

print(sum(notlar))   # toplam
print(max(notlar))   # en büyük
print(min(notlar))   # en küçük
print(sum(notlar) / len(notlar))  # ortalama


#? KOPYALAMA
#! liste2 = liste1 KOPYA OLUŞTURMAZ, ikisi aynı listeyi gösterir
#* copy() ile ayrı bir kopya oluşturulur

a = [1, 2, 3]
b = a
c = a.copy()

a.append(4)
print(b)  # [1, 2, 3, 4] → a değişince b de değişti
print(c)  # [1, 2, 3]    → kopya etkilenmedi

#! copy() sığ (shallow) kopyadır: Liste içinde liste varsa iç listeler yine ortak kalır


#? İÇ İÇE LİSTE

matris = [[1, 2], [3, 4]]
print(matris[1][0])  # 3
