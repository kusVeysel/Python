#? ARİTMETİK OPERATÖRLER

print("7 + 2 =", 7 + 2)    #* toplama
print("7 - 2 =", 7 - 2)    #* çıkarma
print("7 * 2 =", 7 * 2)    #* çarpma
print("7 / 2 =", 7 / 2)    #* bölme (sonuç her zaman float)
print("7 // 2 =", 7 // 2)  #* tam bölme (aşağı yuvarlar)
print("7 % 2 =", 7 % 2)    #* mod (kalan)
print("7 ** 2 =", 7 ** 2)  #* üs alma


#? ATAMA OPERATÖRLERİ
#* a += 4  →  a = a + 4  (diğerleri de aynı mantık: -=, *=, /=, //=, %=, **=)

sayi = 4
sayi += 4
print("sayi += 4 →", sayi)  # 8
sayi *= 2
print("sayi *= 2 →", sayi)  # 16


#? KARŞILAŞTIRMA OPERATÖRLERİ
#* Sonuç her zaman True / False olur

print("4 == 2 →", 4 == 2)  #* eşit mi
print("4 != 2 →", 4 != 2)  #* eşit değil mi
print("4 > 2 →", 4 > 2)    #* büyük mü
print("4 < 2 →", 4 < 2)    #* küçük mü
print("4 >= 2 →", 4 >= 2)  #* büyük veya eşit mi
print("4 <= 2 →", 4 <= 2)  #* küçük veya eşit mi

#* Zincirleme karşılaştırma yapılabilir
yas = 20
print(18 <= yas < 65)  # True


#? MANTIKSAL OPERATÖRLER

print(True and False)  #* and → ikisi de True ise True
print(True or False)   #* or  → biri True ise True
print(not True)        #* not → tersini alır


#? ÜYELİK VE KİMLİK OPERATÖRLERİ

print("a" in "elma")         #* in     → içinde var mı
print(5 not in [1, 2, 3])    #* not in → içinde yok mu

x = None
print(x is None)             #* is → aynı nesne mi (None kontrolü için kullanılır)
