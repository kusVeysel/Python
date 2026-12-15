#? TRY - EXCEPT - ELSE - FINALLY
#* try     → Hata çıkabilecek kod yazılır
#* except  → Hata oluşursa çalışır, program durmaz
#* else    → Hata OLUŞMAZSA çalışır
#* finally → Her durumda çalışır (dosya / bağlantı kapatma gibi işlemler için)

#* Aşağıdaki döngü aynı kodu 3 farklı değerle çalıştırıp her durumda ne olduğunu gösterir

for deger in ["4", "abc", "0"]:
    print(f"\nDeğer: {deger!r}")

    try:
        sayi = int(deger)
        sonuc = 100 / sayi

    except ValueError:              #* Sadece ValueError yakalanır
        print("Sayı formatı hatalı.")

    except ZeroDivisionError as hata:  #* as ile hata mesajına ulaşılır
        print("Sıfıra bölünemez:", hata)

    else:
        print("İşlem başarılı, sonuç:", sonuc)

    finally:
        print("finally her durumda çalıştı.")


#? BİRDEN FAZLA HATAYI TEK except İLE YAKALAMA
print("------------------------------------------")

try:
    liste = [1, 2, 3]
    print(liste[10])
except (IndexError, KeyError) as hata:
    print("Erişim hatası:", hata)


#? GENEL YAKALAMA
#* Exception → Neredeyse tüm hataları yakalar
#! Sadece "except:" veya "except Exception:" yazmak hataları gizleyebilir
#! Mümkün olduğunca hangi hatanın beklendiği belirtilmelidir

try:
    sonuc = 10 + "20"
except Exception as hata:
    print(f"Bir hata oluştu → {type(hata).__name__}: {hata}")


#? İÇ İÇE KULLANIM: Fonksiyon içinde hata yönetimi
print("------------------------------------------")

def guvenli_bolme(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

print(guvenli_bolme(10, 2))  # 5.0
print(guvenli_bolme(10, 0))  # None


#? KULLANICIDAN DOĞRU DEĞER ALANA KADAR SORMA
#* while True + try-except ile kullanıcı hatalı değer girdikçe tekrar sorulur
print("------------------------------------------")

while True:
    try:
        sayi = int(input("1-100 arasında sayı girin: "))

        if 1 <= sayi <= 100:
            print("Geçerli sayı:", sayi)
            break

        print("Sayı 1-100 arasında olmalı.")

    except ValueError:
        print("Lütfen sadece sayı girin.")
