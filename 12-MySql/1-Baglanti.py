#? MYSQL İLE PYTHON
#* MySQL, verileri tablolar halinde saklayan bir veritabanı sistemidir
#* Python'dan MySQL'e bağlanıp SQL komutları çalıştırmak için mysql-connector-python modülü kullanılır
#* Bilgisayarda MySQL Server kurulu ve çalışıyor olmalıdır

#* Kurulum (terminale yazılır):
# pip install mysql-connector-python

#* Temel kavramlar:
#* Veritabanı (database) → Tabloların bulunduğu klasör gibi düşünülebilir       (örn. okul)
#* Tablo (table)         → Verilerin satır ve sütunlar halinde tutulduğu yer   (örn. ogrenciler)
#* Sütun (column)        → Tablodaki bir bilgi türü                           (örn. ad, yas)
#* Satır (row / kayıt)   → Tablodaki tek bir veri                             (örn. Ali, 20)

import mysql.connector


#? BAĞLANTI KURMA
#* connect() ile MySQL sunucusuna bağlanılır
#* host     → MySQL'in çalıştığı bilgisayar (kendi bilgisayarımız için localhost)
#* user     → Kullanıcı adı
#* password → MySQL kurulurken belirlenen şifre

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456"
)

print("Bağlantı kuruldu:", connection.is_connected())


#? CURSOR (İMLEÇ)
#* SQL komutları cursor üzerinden çalıştırılır
#* execute("SQL komutu") → Komutu çalıştırır
#* Sonuçlar cursor üzerinden okunur

my_cursor = connection.cursor()

my_cursor.execute("SHOW DATABASES")  #* Sunucudaki tüm veritabanlarını listeler

for db in my_cursor:
    print(db)  #* Her satır tuple olarak gelir: ('okul',)


#? BAĞLANTIYI KAPATMA
#* İş bitince önce cursor, sonra bağlantı kapatılır

my_cursor.close()
connection.close()


print("------------------------------------------")
#? HATA YÖNETİMİ
#* Şifre yanlışsa, MySQL çalışmıyorsa veya veritabanı yoksa mysql.connector.Error oluşur

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="yanlis_sifre"
    )
except mysql.connector.Error as hata:
    print("Bağlantı hatası:", hata)
