#? POSTGRESQL İLE PYTHON
#* PostgreSQL, MySQL gibi verileri tablolar halinde saklayan açık kaynaklı bir veritabanı sistemidir
#* Python'dan PostgreSQL'e bağlanmak için psycopg2 modülü kullanılır
#* Bilgisayarda PostgreSQL kurulu ve çalışıyor olmalıdır

#* Kurulum (terminale yazılır):
# pip install psycopg2
#* Kurulumda hata alınırsa derleme gerektirmeyen sürüm kullanılabilir:
# pip install psycopg2-binary

#* Temel kavramlar MySQL ile aynıdır: veritabanı → tablo → sütun / satır
#* Kullanım da büyük oranda aynıdır: connect → cursor → execute → commit → close

import psycopg2


#? BAĞLANTI KURMA
#* host     → PostgreSQL'in çalıştığı bilgisayar (kendi bilgisayarımız için localhost)
#* port     → Varsayılan port 5432'dir (MySQL'de 3306)
#* user     → Varsayılan kullanıcı postgres'tir (MySQL'de root)
#* password → PostgreSQL kurulurken belirlenen şifre
#* dbname   → Bağlanılacak veritabanı
#! MySQL'den farklı olarak PostgreSQL'de bağlantı her zaman bir veritabanına yapılır
#* Kurulumla gelen hazır veritabanı: postgres

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="postgres",
    dbname="postgres"
)

print("Bağlantı kuruldu:", connection.closed == 0)  #* closed → 0 ise bağlantı açık


#? CURSOR (İMLEÇ)
#* SQL komutları cursor üzerinden çalıştırılır

my_cursor = connection.cursor()

my_cursor.execute("SELECT version()")  #* PostgreSQL sürümünü döndürür
print(my_cursor.fetchone()[0])

#* PostgreSQL'de SHOW DATABASES yoktur, veritabanları pg_database tablosundan okunur
my_cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false")

for db in my_cursor:
    print(db)  #* Her satır tuple olarak gelir: ('postgres',)


#? BAĞLANTIYI KAPATMA

my_cursor.close()
connection.close()


print("------------------------------------------")
#? with İLE KULLANIM
#* with connection.cursor() → Blok bitince cursor otomatik kapanır
#! with connection → Blok hatasız biterse commit, hata olursa rollback yapar ama bağlantıyı KAPATMAZ

connection = psycopg2.connect(host="localhost", user="postgres", password="postgres", dbname="postgres")

with connection:
    with connection.cursor() as my_cursor:
        my_cursor.execute("SELECT current_database(), current_user")
        print(my_cursor.fetchone())

connection.close()  #* Bağlantı yine elle kapatılır


print("------------------------------------------")
#? HATA YÖNETİMİ
#* Şifre yanlışsa, PostgreSQL çalışmıyorsa veya veritabanı yoksa psycopg2.OperationalError oluşur
#* psycopg2.Error → Tüm psycopg2 hatalarını yakalar

try:
    connection = psycopg2.connect(
        host="localhost",
        user="postgres",
        password="yanlis_sifre",
        dbname="postgres"
    )
except psycopg2.OperationalError as hata:
    print("Bağlantı hatası:", hata)
