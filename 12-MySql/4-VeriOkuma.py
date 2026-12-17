#? VERİ OKUMA (SELECT)
#* SELECT sütunlar FROM tablo
#! Önce 2. ve 3. dosyalar çalıştırılmalıdır

import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="okul"
)

my_cursor = connection.cursor()


#? TÜM KAYITLARI OKUMA
#* * → Tüm sütunlar
#* fetchall() → Tüm sonuçları liste olarak döndürür, her satır bir tuple'dır

my_cursor.execute("SELECT * FROM ogrenciler")
sonuclar = my_cursor.fetchall()

for ogrenci in sonuclar:
    print(ogrenci)  # (1, 'Veysel', 'KUŞ', 19, 'Kahramanmaraş', Decimal('85.50'))

#* DECIMAL sütunları Python'a Decimal türünde gelir, float() ile normal sayıya çevrilebilir
print(float(sonuclar[0][5]))  # 85.5


print("------------------------------------------")
#? BELİRLİ SÜTUNLARI OKUMA

my_cursor.execute("SELECT ad, soyad FROM ogrenciler")

for ad, soyad in my_cursor.fetchall():
    print(ad, soyad)


print("------------------------------------------")
#? fetchone() / fetchmany()
#* fetchone()   → Sadece ilk satırı döndürür (sonuç yoksa None)
#* fetchmany(n) → İlk n satırı döndürür

my_cursor.execute("SELECT ad, ortalama FROM ogrenciler")
print(my_cursor.fetchone())
print(my_cursor.fetchmany(2))
my_cursor.fetchall()  #* Okunmayan sonuçlar kalırsa yeni sorgu hata verebilir, bu yüzden kalanlar da okunur


print("------------------------------------------")
#? WHERE → KOŞULLU OKUMA
#* Karşılaştırma: =  !=  >  <  >=  <=
#* Birleştirme: AND, OR
#* Değerler yine %s ile verilir

my_cursor.execute("SELECT ad, sehir FROM ogrenciler WHERE sehir = %s", ("Ankara",))
print(my_cursor.fetchall())

my_cursor.execute("SELECT ad, yas FROM ogrenciler WHERE yas >= %s AND yas <= %s", (20, 22))
print(my_cursor.fetchall())

#* IS NULL → Boş olan değerler (= NULL çalışmaz)
my_cursor.execute("SELECT ad FROM ogrenciler WHERE yas IS NULL")
print(my_cursor.fetchall())


print("------------------------------------------")
#? LIKE → METİN İÇİNDE ARAMA
#* %  → Herhangi sayıda karakter
#* 'A%'  → A ile başlayanlar,  '%e'  → e ile bitenler,  '%li%' → içinde li geçenler

my_cursor.execute("SELECT ad FROM ogrenciler WHERE ad LIKE %s", ("A%",))
print(my_cursor.fetchall())


print("------------------------------------------")
#? ORDER BY → SIRALAMA
#* ASC → Küçükten büyüğe (varsayılan),  DESC → Büyükten küçüğe

#? LIMIT → SONUÇ SAYISINI SINIRLAMA

my_cursor.execute("SELECT ad, ortalama FROM ogrenciler ORDER BY ortalama DESC LIMIT 3")

print("En yüksek 3 ortalama:")
for ad, ortalama in my_cursor.fetchall():
    print(f"  {ad}: {ortalama}")


print("------------------------------------------")
#? HESAPLAMA FONKSİYONLARI
#* COUNT() → Kayıt sayısı,  AVG() → Ortalama,  SUM() → Toplam,  MAX() / MIN() → En büyük / küçük

my_cursor.execute("SELECT COUNT(*), AVG(ortalama), MAX(ortalama) FROM ogrenciler")
sayi, ortalama, en_yuksek = my_cursor.fetchone()
print(f"Öğrenci sayısı: {sayi}, Ortalama: {ortalama:.2f}, En yüksek: {en_yuksek}")


#? GROUP BY → GRUPLAYARAK HESAPLAMA
#* Aynı değere sahip satırları gruplayıp her grup için hesaplama yapar

my_cursor.execute("SELECT sehir, COUNT(*) FROM ogrenciler GROUP BY sehir")

for sehir, adet in my_cursor.fetchall():
    print(f"{sehir}: {adet} öğrenci")


print("------------------------------------------")
#? SONUÇLARI DICTIONARY OLARAK ALMA
#* cursor(dictionary=True) → Her satır tuple yerine dict olarak gelir, sütunlara adıyla erişilir

dict_cursor = connection.cursor(dictionary=True)
dict_cursor.execute("SELECT ad, soyad, sehir FROM ogrenciler LIMIT 2")

for ogrenci in dict_cursor.fetchall():
    print(ogrenci["ad"], ogrenci["soyad"], "-", ogrenci["sehir"])

dict_cursor.close()


my_cursor.close()
connection.close()
