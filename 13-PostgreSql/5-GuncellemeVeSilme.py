#? GÜNCELLEME (UPDATE) VE SİLME (DELETE)
#* Yazımı MySQL ile aynıdır
#! Önce 2. ve 3. dosyalar çalıştırılmalıdır

import psycopg2

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="postgres",
    dbname="okul"
)

my_cursor = connection.cursor()


def listele():
    my_cursor.execute("SELECT id, ad, yas, sehir FROM ogrenciler ORDER BY id")
    for satir in my_cursor.fetchall():
        print(" ", satir)


#? UPDATE
#* UPDATE tablo SET sütun = değer WHERE koşul
#! WHERE yazılmazsa TABLODAKİ TÜM SATIRLAR güncellenir

my_cursor.execute(
    "UPDATE ogrenciler SET sehir = %s WHERE ad = %s",
    ("Gaziantep", "Ali")
)
connection.commit()

print("Güncellenen kayıt:", my_cursor.rowcount)

my_cursor.execute(
    "UPDATE ogrenciler SET yas = yas + 1, ortalama = %s WHERE id = %s",
    (95.00, 1)
)
connection.commit()

listele()


print("------------------------------------------")
#? DELETE
#* DELETE FROM tablo WHERE koşul
#! WHERE yazılmazsa TABLODAKİ TÜM SATIRLAR silinir

#* RETURNING burada da kullanılabilir → Silinen kaydın bilgilerini döndürür
my_cursor.execute("DELETE FROM ogrenciler WHERE ad = %s RETURNING id, ad", ("Can",))
print("Silinen kayıtlar:", my_cursor.fetchall())  #* Boş liste ise koşula uyan kayıt yoktur
connection.commit()

listele()


print("------------------------------------------")
#? rollback() → DEĞİŞİKLİĞİ GERİ ALMA
#* commit() yapılmamış değişiklikler rollback() ile geri alınır

try:
    my_cursor.execute("UPDATE ogrenciler SET ortalama = 100")  #* WHERE unutuldu → herkes değişti

    if my_cursor.rowcount > 1:
        raise ValueError(f"{my_cursor.rowcount} kayıt değişti, 1 olmalıydı")

    connection.commit()

except ValueError as hata:
    connection.rollback()
    print("Hata:", hata, "→ değişiklikler geri alındı")

my_cursor.execute("SELECT ad, ortalama FROM ogrenciler ORDER BY id")
print(my_cursor.fetchall())  #* Ortalamalar değişmemiş olmalı


print("------------------------------------------")
#? HATADAN SONRA rollback() ZORUNLUDUR
#! PostgreSQL'de bir SQL komutu hata verirse rollback() yapılana kadar sonraki TÜM komutlar da hata verir
#* (current transaction is aborted ...) → MySQL'de böyle bir durum yoktur

try:
    my_cursor.execute("SELECT olmayan_sutun FROM ogrenciler")
except psycopg2.Error as hata:
    print("SQL hatası:", hata.pgerror.strip())
    connection.rollback()  #* Bu satır olmasaydı aşağıdaki sorgu da hata verirdi

my_cursor.execute("SELECT COUNT(*) FROM ogrenciler")
print("Kayıt sayısı:", my_cursor.fetchone()[0])


my_cursor.close()
connection.close()
