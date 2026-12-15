#? ASCII / UNICODE
#* Bilgisayar her karakteri bir sayı olarak saklar
#* ASCII: İngilizce karakterleri kapsayan 128 karakterlik tablo (Türkçe karakterler yoktur)
#* Unicode (UTF-8): Dünyadaki tüm dillerin karakterlerini kapsar

#* ord() → Karakterin sayı karşılığını verir
#* chr() → Sayının karakter karşılığını verir

print(ord("A"))  # 65
print(chr(65))   # A
print(ord("Ş"))  # 350


#? SAYI TABANI DÖNÜŞÜMLERİ

print(bin(70))          #* 10'luk → 2'lik   : 0b1000110
print(hex(255))         #* 10'luk → 16'lık  : 0xff
print(int("ff", 16))    #* 16'lık → 10'luk  : 255
print(int("1010", 2))   #* 2'lik  → 10'luk  : 10


#? encode() / decode()
#* encode() → str'yi bytes'a çevirir
#* decode() → bytes'ı str'ye çevirir
#* Dosya okuma/yazma ve internetten veri alırken karşımıza çıkar

metin = "Şükrü"

veri = metin.encode("utf-8")
print(veri)                  # b'\xc5\x9e\xc3\xbckr\xc3\xbc'
print(veri.decode("utf-8"))  # Şükrü

#* ASCII'ye çevrilemeyen karakterler için errors parametresi kullanılır
print(metin.encode("ascii", errors="ignore"))   #* b'kr'   → çevrilemeyenleri atlar
print(metin.encode("ascii", errors="replace"))  #* b'?kr?' → yerine ? koyar
