#? VERİ OKUMA (SELECT)
#* SELECT sütunlar FROM tablo
#* SELECT, WHERE, ORDER BY, LIMIT, COUNT, GROUP BY kullanımı MySQL ile aynıdır
#! Önce 2. ve 3. dosyalar çalıştırılmalıdır

import psycopg2
from psycopg2.extras import RealDictCursor

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="postgres",
    dbname="okul"
)

my_cursor = connection.cursor()


#? TÜM KAYITLARI OKUMA
#* fetchall() → Tüm sonuçları liste olarak döndürür, her satır bir tuple'dır

my_cursor.execute("SELECT * FROM ogrenciler ORDER BY id")
sonuclar = my_cursor.fetchall()

for ogrenci in sonuclar:
    print(ogrenci)  # (1, 'Veysel', 'KUŞ', 19, 'Kahramanmaraş', Decimal('85.50'))

#* NUMERIC sütunları Python'a Decimal türünde gelir, float() ile normal sayıya çevrilebilir
print(float(sonuclar[0][5]))  # 85.5


print("------------------------------------------")
#? fetchone() / fetchmany()
#* fetchone()   → Sadece ilk satırı döndürür (sonuç yoksa None)
#* fetchmany(n) → Sıradaki n satırı döndürür
#* MySQL'den farklı olarak okunmayan sonuçlar kalsa da yeni sorgu hata vermez

my_cursor.execute("SELECT ad, ortalama FROM ogrenciler")
print(my_cursor.fetchone())
print(my_cursor.fetchmany(2))


print("------------------------------------------")
#? WHERE → KOŞULLU OKUMA

my_cursor.execute("SELECT ad, sehir FROM ogrenciler WHERE sehir = %s", ("Ankara",))
print(my_cursor.fetchall())

my_cursor.execute("SELECT ad, yas FROM ogrenciler WHERE yas BETWEEN %s AND %s", (20, 22))  #* 20 ve 22 dahil
print(my_cursor.fetchall())

my_cursor.execute("SELECT ad FROM ogrenciler WHERE yas IS NULL")
print(my_cursor.fetchall())


print("------------------------------------------")
#? LIKE / ILIKE → METİN İÇİNDE ARAMA
#! PostgreSQL'de LIKE büyük-küçük harfe DUYARLIDIR ('a%' ile Ali bulunmaz)
#* ILIKE → Büyük-küçük harfe duyarsız arama (PostgreSQL'e özel)

my_cursor.execute("SELECT ad FROM ogrenciler WHERE ad LIKE %s", ("a%",))
print("LIKE :", my_cursor.fetchall())   # []

my_cursor.execute("SELECT ad FROM ogrenciler WHERE ad ILIKE %s", ("a%",))
print("ILIKE:", my_cursor.fetchall())   # [('Ali',), ('Ayşe',)]


print("------------------------------------------")
#? ORDER BY / LIMIT / OFFSET
#* OFFSET n → İlk n kaydı atlar (sayfalama için kullanılır)

my_cursor.execute("SELECT ad, ortalama FROM ogrenciler ORDER BY ortalama DESC LIMIT 3")

print("En yüksek 3 ortalama:")
for ad, ortalama in my_cursor.fetchall():
    print(f"  {ad}: {ortalama}")


print("------------------------------------------")
#? HESAPLAMA FONKSİYONLARI VE GROUP BY

my_cursor.execute("SELECT COUNT(*), AVG(ortalama), MAX(ortalama) FROM ogrenciler")
sayi, ortalama, en_yuksek = my_cursor.fetchone()
print(f"Öğrenci sayısı: {sayi}, Ortalama: {ortalama:.2f}, En yüksek: {en_yuksek}")

my_cursor.execute("SELECT sehir, COUNT(*) FROM ogrenciler GROUP BY sehir")

for sehir, adet in my_cursor.fetchall():
    print(f"{sehir}: {adet} öğrenci")


print("------------------------------------------")
#? SONUÇLARI DICTIONARY OLARAK ALMA
#* MySQL'deki cursor(dictionary=True) yerine RealDictCursor kullanılır

dict_cursor = connection.cursor(cursor_factory=RealDictCursor)
dict_cursor.execute("SELECT ad, soyad, sehir FROM ogrenciler LIMIT 2")

for ogrenci in dict_cursor.fetchall():
    print(ogrenci["ad"], ogrenci["soyad"], "-", ogrenci["sehir"])

dict_cursor.close()


my_cursor.close()
connection.close()
