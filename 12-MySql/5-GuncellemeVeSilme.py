#? GÜNCELLEME (UPDATE) VE SİLME (DELETE)
#! Önce 2. ve 3. dosyalar çalıştırılmalıdır

import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="okul"
)

my_cursor = connection.cursor()


def listele():
    my_cursor.execute("SELECT id, ad, yas, sehir FROM ogrenciler")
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

#* Birden fazla sütun aynı anda güncellenebilir
#* Sütunun kendi değeri üzerinden işlem yapılabilir (yas = yas + 1)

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

my_cursor.execute("DELETE FROM ogrenciler WHERE ad = %s", ("Can",))
connection.commit()

print("Silinen kayıt:", my_cursor.rowcount)  #* 0 ise koşula uyan kayıt yoktur

listele()


print("------------------------------------------")
#? rollback() → DEĞİŞİKLİĞİ GERİ ALMA
#* commit() yapılmamış değişiklikler rollback() ile geri alınabilir
#* Birbirine bağlı işlemlerde (örn. para transferi) biri hata verirse hepsini geri almak için kullanılır

try:
    my_cursor.execute("UPDATE ogrenciler SET ortalama = 100")  #* WHERE unutuldu → herkes değişti

    #* Sadece 1 kişinin değişmesi gerekiyordu, fazlası değiştiyse hata oluşturuyoruz
    if my_cursor.rowcount > 1:
        raise ValueError(f"{my_cursor.rowcount} kayıt değişti, 1 olmalıydı")

    connection.commit()

except ValueError as hata:
    connection.rollback()
    print("Hata:", hata, "→ değişiklikler geri alındı")

my_cursor.execute("SELECT ad, ortalama FROM ogrenciler")
print(my_cursor.fetchall())  #* Ortalamalar değişmemiş olmalı


my_cursor.close()
connection.close()
