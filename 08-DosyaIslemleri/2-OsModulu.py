#? OS MODÜLÜ
#* Dosya ve klasörlerle ilgili işletim sistemi işlemlerini yapar (kontrol, silme, listeleme, klasör oluşturma)

import os

KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Dosyalar")


#? os.path.join()
#* Yolları işletim sistemine uygun şekilde birleştirir (Windows'ta \, Linux/Mac'te /)
dosya = os.path.join(KLASOR, "deneme.txt")
print(dosya)


#? os.getcwd()
#* Programın çalıştığı klasörü verir (relative yollar bu klasöre göre aranır)
print(os.getcwd())


#? os.path.exists() / isfile() / isdir()
#* exists → Dosya veya klasör var mı
#* isfile → Dosya mı,  isdir → Klasör mü

print(os.path.exists(KLASOR))   # True
print(os.path.isdir(KLASOR))    # True
print(os.path.isfile(dosya))    # False (henüz oluşturulmadı)


#? os.path.basename() / splitext()
#* Yoldan dosya adını ve uzantısını ayırır

print(os.path.basename(dosya))   # deneme.txt
print(os.path.splitext("resim.png"))  # ('resim', '.png')


#? os.path.getsize()
#* Dosya boyutunu byte olarak verir

with open(dosya, "w", encoding="utf-8") as f:
    f.write("Merhaba")

print(os.path.getsize(dosya), "byte")


#? os.rename() / os.remove()
#* rename → Dosyayı yeniden adlandırır / taşır
#* remove → Dosyayı siler (dosya yoksa FileNotFoundError verir)

yeni_ad = os.path.join(KLASOR, "deneme2.txt")
os.rename(dosya, yeni_ad)

if os.path.exists(yeni_ad):
    os.remove(yeni_ad)
    print("Dosya silindi")


#? os.listdir()
#* Klasördeki dosya ve klasörleri liste olarak verir

print(os.listdir(KLASOR))

#* Sadece .txt dosyalarını listeleme
print([d for d in os.listdir(KLASOR) if d.endswith(".txt")])


#? os.mkdir() / os.makedirs() / os.rmdir()
#* mkdir    → Klasör oluşturur (zaten varsa FileExistsError verir)
#* makedirs → İç içe klasörleri tek seferde oluşturur, exist_ok=True ise varsa hata vermez
#* rmdir    → BOŞ klasörü siler (içi doluysa silmez)

yeni_klasor = os.path.join(KLASOR, "yeniKlasor", "alt")

os.makedirs(yeni_klasor, exist_ok=True)
print(os.path.exists(yeni_klasor))

os.rmdir(yeni_klasor)
os.rmdir(os.path.dirname(yeni_klasor))
print(os.path.exists(yeni_klasor))

#* İçi dolu klasörü silmek için: import shutil → shutil.rmtree(klasor_yolu)
