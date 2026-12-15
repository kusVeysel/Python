#? RAISE
#* Belirlediğimiz durumda kendimiz hata oluştururuz
#* Fonksiyona hatalı değer gelirse işlemi durdurup çağıran yere haber vermek için kullanılır

def yas_kontrol(yas):
    if yas < 0:
        raise ValueError("Yaş negatif olamaz.")
    if yas < 18:
        raise ValueError("Yaş 18'den küçük olamaz.")
    return "İşleme devam edilebilir."


for yas in [25, 15, -3]:
    try:
        print(yas, "→", yas_kontrol(yas))
    except ValueError as hata:
        print(yas, "→ Hata:", hata)


#? KENDİ HATA SINIFIMIZ
#* Exception sınıfından miras alınarak özel hata türü oluşturulur
#* Böylece kendi hatalarımızı diğer hatalardan ayırıp ayrı yakalayabiliriz
print("------------------------------------------")

class YetersizBakiyeHatasi(Exception):
    pass


def para_cek(bakiye, miktar):
    if miktar > bakiye:
        raise YetersizBakiyeHatasi(f"Bakiye: {bakiye} TL, çekilmek istenen: {miktar} TL")
    return bakiye - miktar


try:
    para_cek(500, 1000)
except YetersizBakiyeHatasi as hata:
    print("Yetersiz bakiye!", hata)


#? assert
#* Koşul False ise AssertionError oluşturur
#* Geliştirme / test aşamasında "bu durum kesinlikle doğru olmalı" kontrolü için kullanılır

try:
    notlar = [70, 80]
    assert len(notlar) > 0, "Not listesi boş olamaz"
    assert all(0 <= n <= 100 for n in notlar), "Notlar 0-100 arasında olmalı"
    print("Kontroller geçti")
except AssertionError as hata:
    print("Assert hatası:", hata)
