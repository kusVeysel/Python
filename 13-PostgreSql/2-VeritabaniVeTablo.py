#? VERİTABANI VE TABLO OLUŞTURMA
#! Bu dosya çalıştırıldığında ogrenciler tablosu silinip baştan oluşturulur (örnekleri sıfırlamak için kullanılabilir)

import psycopg2

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="postgres",
    dbname="postgres"
)


#? AUTOCOMMIT
#* PostgreSQL'de her komut bir transaction (işlem bloğu) içinde çalışır ve commit() bekler
#! CREATE DATABASE transaction içinde çalışamaz, bu yüzden autocommit açılır
#* autocommit = True → Her komut anında kaydedilir, commit() gerekmez

connection.autocommit = True
my_cursor = connection.cursor()


#? VERİTABANI OLUŞTURMA
#* PostgreSQL'de CREATE DATABASE IF NOT EXISTS YOKTUR
#* Bu yüzden önce veritabanının var olup olmadığı kontrol edilir

my_cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", ("okul",))

if my_cursor.fetchone() is None:
    my_cursor.execute("CREATE DATABASE okul ENCODING 'UTF8'")  #* UTF8 → Türkçe karakterler sorunsuz saklanır
    print("okul veritabanı oluşturuldu")
else:
    print("okul veritabanı zaten var")

my_cursor.close()
connection.close()


#? VERİTABANINA GEÇME
#! PostgreSQL'de USE komutu YOKTUR
#* Başka veritabanına geçmek için o veritabanına yeniden bağlanılır

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="postgres",
    dbname="okul"
)

my_cursor = connection.cursor()


#? SIK KULLANILAN VERİ TİPLERİ
#* INTEGER        → Tam sayı                                  (yaş, adet)
#* NUMERIC(5,2)   → Ondalıklı sayı, toplam 5 basamak, virgülden sonra 2   (not, fiyat)
#* VARCHAR(50)    → En fazla 50 karakterlik metin              (ad, e-posta)
#* TEXT           → Uzunluk sınırı olmayan metin               (açıklama)
#* DATE           → Tarih (YYYY-MM-DD)
#* TIMESTAMP      → Tarih ve saat (MySQL'deki DATETIME)
#* BOOLEAN        → Gerçek true / false (MySQL'deki gibi 1 / 0 değil)


#? SÜTUN ÖZELLİKLERİ
#* SERIAL          → Otomatik artan sayı (MySQL'deki AUTO_INCREMENT)
#* PRIMARY KEY     → Her satırı benzersiz olarak tanımlayan sütun
#* NOT NULL        → Boş bırakılamaz
#* DEFAULT değer   → Değer verilmezse kullanılacak varsayılan değer
#* UNIQUE          → Aynı değer iki kez olamaz


#? TABLO OLUŞTURMA

my_cursor.execute("DROP TABLE IF EXISTS ogrenciler")

my_cursor.execute("""
    CREATE TABLE ogrenciler (
        id SERIAL PRIMARY KEY,
        ad VARCHAR(50) NOT NULL,
        soyad VARCHAR(50) NOT NULL,
        yas INTEGER,
        sehir VARCHAR(50),
        ortalama NUMERIC(5,2) DEFAULT 0
    )
""")

connection.commit()  #! autocommit kapalıyken tablo işlemleri de commit() ister
print("ogrenciler tablosu oluşturuldu")


#? TABLOLARI LİSTELEME
#* PostgreSQL'de SHOW TABLES yoktur, bilgiler information_schema'dan okunur
#* public → Tabloların varsayılan olarak oluşturulduğu şema (schema)

my_cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'")
print(my_cursor.fetchall())


#? TABLO YAPISINI GÖRME
#* DESCRIBE yerine information_schema.columns kullanılır

my_cursor.execute("""
    SELECT column_name, data_type FROM information_schema.columns
    WHERE table_name = 'ogrenciler'
""")

for sutun_adi, veri_tipi in my_cursor.fetchall():
    print(sutun_adi, "-", veri_tipi)


#? SÜTUN EKLEME / SİLME

my_cursor.execute("ALTER TABLE ogrenciler ADD COLUMN email VARCHAR(100)")   #* Sütun ekler
my_cursor.execute("ALTER TABLE ogrenciler DROP COLUMN email")               #* Sütun siler
connection.commit()


#? SİLME KOMUTLARI
#! Geri alınamaz, dikkatli kullanılmalıdır
#* DROP TABLE tablo          → Tabloyu tamamen siler
#* DROP DATABASE veritabani  → Veritabanını siler (o veritabanına bağlıyken silinemez)


my_cursor.close()
connection.close()
