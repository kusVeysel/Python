#? MATH MODÜLÜ
#* Matematiksel sabitleri ve fonksiyonları içerir

import math


#? SABİTLER
print(math.pi)   # 3.141592653589793
print(math.e)    # 2.718281828459045
print(math.inf)  # sonsuz


#? YUVARLAMA
print(math.ceil(1.1))    #* Yukarı yuvarlar        → 2
print(math.floor(1.9))   #* Aşağı yuvarlar         → 1
print(math.trunc(-4.7))  #* Ondalık kısmı atar     → -4

#* Python'un kendi round() fonksiyonu en yakına yuvarlar
print(round(3.14159, 2))  # 3.14
#! round() .5 durumunda en yakın ÇİFT sayıya yuvarlar: round(2.5) → 2, round(3.5) → 4


#? KÖK, ÜS, LOGARİTMA
print(math.sqrt(16))     #* Karekök          → 4.0
print(math.isqrt(10))    #* Tam sayı karekök → 3
print(math.pow(2, 10))   #* Üs alma (float)  → 1024.0  (2 ** 10 ile aynı)
print(math.log(8, 2))    #* log tabanı 2     → 3.0
print(math.log10(1000))  #* log tabanı 10    → 3.0
print(math.log(math.e))  #* Doğal logaritma  → 1.0


#? FAKTÖRİYEL, KOMBİNASYON, PERMÜTASYON
print(math.factorial(5))  #* 5!         → 120
print(math.comb(5, 2))    #* C(5,2)     → 10
print(math.perm(5, 2))    #* P(5,2)     → 20


#? EBOB, EKOK
print(math.gcd(12, 18))  #* EBOB → 6
print(math.lcm(12, 18))  #* EKOK → 36


#? MUTLAK DEĞER
print(abs(-7))         #* Python'un kendi fonksiyonu → 7
print(math.fabs(-7))   #* float döndürür            → 7.0


#? TRİGONOMETRİ
#! Fonksiyonlar açıyı derece değil RADYAN olarak alır
print(math.sin(math.radians(30)))  #* radians() → dereceyi radyana çevirir
print(math.cos(math.pi))           # -1.0
print(math.degrees(math.pi))       #* degrees() → radyanı dereceye çevirir → 180.0


#? DİĞER
print(math.hypot(3, 4))              #* Hipotenüs                         → 5.0
print(math.dist([0, 0], [3, 4]))     #* İki nokta arası uzaklık           → 5.0
print(math.prod([2, 3, 4]))          #* Elemanların çarpımı               → 24

#! Float işlemlerinde küçük hatalar olur: 0.1 + 0.2 == 0.3 → False
print(0.1 + 0.2)                     # 0.30000000000000004
print(math.isclose(0.1 + 0.2, 0.3))  #* Yakınlık kontrolü → True
