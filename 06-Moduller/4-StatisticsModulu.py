#? STATISTICS MODÜLÜ
#* Sayısal veriler üzerinde temel istatistik hesaplamaları yapar

import statistics

notlar = [70, 85, 90, 60, 85, 100, 75]


#? ORTALAMA VE MERKEZİ EĞİLİM
print(statistics.mean(notlar))       #* Aritmetik ortalama
print(statistics.median(notlar))     #* Medyan (ortanca): sıralanınca ortadaki değer
print(statistics.mode(notlar))       #* Mod: en sık tekrar eden değer
print(statistics.multimode([1, 1, 2, 2, 3]))  #* Eşit sıklıkta birden fazla mod varsa hepsini verir → [1, 2]


#? YAYILIM
#* Standart sapma: Verilerin ortalamadan ne kadar uzaklaştığını gösterir
#* p ile başlayanlar tüm veri (anakütle), diğerleri örneklem için kullanılır
print(statistics.stdev(notlar))      #* Örneklem standart sapması
print(statistics.pstdev(notlar))     #* Anakütle standart sapması
print(statistics.variance(notlar))   #* Varyans


#? ÇEYREKLİKLER
#* Veriyi 4 eşit parçaya bölen değerleri verir
print(statistics.quantiles(notlar, n=4))
