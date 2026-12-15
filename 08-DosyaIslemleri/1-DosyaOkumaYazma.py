#? DOSYA İŞLEMLERİ
#* Dosyalar open() ile açılır:  open("dosya_yolu", "mod", encoding="utf-8")
#* encoding="utf-8" → Türkçe karakterlerin (ç, ğ, ı, ö, ş, ü) doğru okunup yazılmasını sağlar

import os

#* __file__ → Çalışan bu .py dosyasının yolu
#* Böylece kod hangi klasörden çalıştırılırsa çalıştırılsın Dosyalar klasörü doğru bulunur
KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Dosyalar")
ORNEK = os.path.join(KLASOR, "ornek.txt")


#? DOSYA AÇMA MODLARI

#* r  → Okuma       : Dosya yoksa FileNotFoundError verir (varsayılan mod)
#* w  → Yazma       : Dosya yoksa oluşturur, VARSA İÇERİĞİN TAMAMINI SİLER ve yeniden yazar
#* a  → Sona ekleme : Dosya yoksa oluşturur, varsa içeriği korur ve sona ekler
#* x  → Oluşturma   : Yeni dosya oluşturur, dosya zaten varsa FileExistsError verir

#* + eklenirse hem okuma hem yazma yapılır:
#* r+ → Oku + yaz (dosya mevcut olmalı, içerik silinmez, imlecin olduğu yerin üzerine yazar)
#* w+ → Yaz + oku (içerik silinir)
#* a+ → Sona ekle + oku (imleç sondadır, okumak için seek(0) gerekir)

#* b eklenirse binary (byte) modda açılır: rb, wb, ab
#* Resim, PDF, video gibi metin olmayan dosyalar için kullanılır


#? WITH
#* with ile açılan dosya, blok bitince OTOMATİK kapanır (önerilen yöntem)
#* with kullanılmazsa iş bitince f.close() ile kapatılmalıdır

# f = open(ORNEK, "r", encoding="utf-8")
# print(f.read())
# f.close()


print("------------------------------------------")
#? write() / writelines()  → YAZMA
#* write(metin)       → Dosyaya string yazar
#* writelines(liste)  → Listedeki stringleri yazar
#! İkisi de otomatik alt satıra geçmez, \n kendimiz eklemeliyiz

with open(ORNEK, "w", encoding="utf-8") as f:
    f.write("Birinci satır\n")
    f.writelines(["İkinci satır\n", "Üçüncü satır\n"])


#? read() / readline() / readlines()  → OKUMA

with open(ORNEK, "r", encoding="utf-8") as f:
    print(f.read())          #* read()      → Dosyanın tamamını string olarak okur

with open(ORNEK, "r", encoding="utf-8") as f:
    print(f.readline())      #* readline()  → Bir satır okur, her çağrıda sonraki satıra geçer
    print(f.readlines())     #* readlines() → Kalan satırları liste olarak döndürür

#* En sık kullanılan yöntem: Dosya üzerinde for döngüsü ile satır satır okuma
#* Büyük dosyalarda tüm dosyayı belleğe almadığı için verimlidir
with open(ORNEK, "r", encoding="utf-8") as f:
    for satir in f:
        print(satir.strip())  #* strip() satır sonundaki \n'i siler


print("------------------------------------------")
#? seek() / tell()
#* Dosyada okuma/yazma bir imleç ile yapılır, okundukça imleç ilerler
#* tell()  → İmlecin konumunu verir (byte cinsinden)
#* seek(0) → İmleci dosyanın başına taşır (dosyayı tekrar okumak için)

with open(ORNEK, "r", encoding="utf-8") as f:
    print(f.read(7))   #* read(n) → n karakter okur
    print(f.tell())
    f.seek(0)
    print(f.read(7))


print("------------------------------------------")
#? a → SONA EKLEME

with open(ORNEK, "a", encoding="utf-8") as f:
    f.write("Sona eklenen satır\n")


#? r+ → OKU + YAZ

with open(ORNEK, "r+", encoding="utf-8") as f:
    icerik = f.read()
    f.write("r+ ile eklendi\n")  #* İmleç sonda olduğu için sona yazdı

with open(ORNEK, "r", encoding="utf-8") as f:
    print(f.read())


#? x → YENİ DOSYA OLUŞTURMA

yeni_dosya = os.path.join(KLASOR, "yeni_dosya.txt")

try:
    with open(yeni_dosya, "x", encoding="utf-8") as f:
        f.write("Yeni dosya oluşturuldu.")
    print("Dosya oluşturuldu")
except FileExistsError:
    print("Dosya zaten mevcut.")

os.remove(yeni_dosya)  #* Örnek her çalıştığında tekrar oluşturulabilsin diye siliniyor


print("------------------------------------------")
#? DOSYANIN BAŞINA / ORTASINA EKLEME
#* Dosyalarda doğrudan "başa ekle" veya "araya ekle" işlemi yoktur
#* Yöntem: İçeriği oku → Python'da değiştir → Dosyanın tamamını yeniden yaz

diller = os.path.join(KLASOR, "diller.txt")

with open(diller, "w", encoding="utf-8") as f:
    f.write("Python\nJava\nC#\n")

with open(diller, "r", encoding="utf-8") as f:
    satirlar = f.readlines()

satirlar.insert(0, "JavaScript\n")  #* Başa ekleme
satirlar.insert(2, "Go\n")          #* 2. index'e ekleme

with open(diller, "w", encoding="utf-8") as f:
    f.writelines(satirlar)

with open(diller, "r", encoding="utf-8") as f:
    print(f.read())


print("------------------------------------------")
#? BINARY MOD
#* Sonuç str değil bytes olur

with open(os.path.join(KLASOR, "resim.png"), "rb") as f:
    veri = f.read()

print(len(veri), "byte")
print(veri[:8])  #* İlk 8 byte (PNG dosyalarının imzası)

#* Dosya kopyalama
# with open("kaynak.png", "rb") as kaynak, open("kopya.png", "wb") as hedef:
#     hedef.write(kaynak.read())
