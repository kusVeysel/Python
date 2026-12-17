#? VERİTABANI VE TABLO OLUŞTURMA
#! Bu dosya çalıştırıldığında ogrenciler tablosu silinip baştan oluşturulur (örnekleri sıfırlamak için kullanılabilir)

import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456"
)

my_cursor = connection.cursor()


#? VERİTABANI OLUŞTURMA
#* CREATE DATABASE ad                → Veritabanı oluşturur (zaten varsa hata verir)
#* CREATE DATABASE IF NOT EXISTS ad  → Sadece yoksa oluşturur
#* utf8mb4 → Türkçe karakterlerin ve emojilerin doğru saklanmasını sağlar

my_cursor.execute("CREATE DATABASE IF NOT EXISTS okul CHARACTER SET utf8mb4")

#* USE ad → Bundan sonraki komutlar bu veritabanında çalışır
my_cursor.execute("USE okul")

#* Not: Sonraki dosyalarda veritabanı doğrudan bağlantıda seçilir:
#* mysql.connector.connect(..., database="okul")


#? SIK KULLANILAN VERİ TİPLERİ
#* INT           → Tam sayı                        (yaş, adet)
#* DECIMAL(5,2)  → Ondalıklı sayı, toplam 5 basamak, virgülden sonra 2   (not, fiyat)
#* VARCHAR(50)   → En fazla 50 karakterlik metin    (ad, e-posta)
#* TEXT          → Uzun metin                       (açıklama)
#* DATE          → Tarih (YYYY-MM-DD)               (doğum tarihi)
#* DATETIME      → Tarih ve saat
#* BOOLEAN       → True / False (MySQL'de 1 / 0 olarak saklanır)


#? SÜTUN ÖZELLİKLERİ
#* PRIMARY KEY     → Her satırı benzersiz olarak tanımlayan sütun (genelde id)
#* AUTO_INCREMENT  → Değer verilmezse otomatik artan sayı (1, 2, 3 ...)
#* NOT NULL        → Boş bırakılamaz
#* DEFAULT değer   → Değer verilmezse kullanılacak varsayılan değer
#* UNIQUE          → Aynı değer iki kez olamaz (örn. e-posta)


#? TABLO OLUŞTURMA

my_cursor.execute("DROP TABLE IF EXISTS ogrenciler")  #* Tablo varsa siler (örnek her çalıştığında temiz başlasın diye)

my_cursor.execute("""
    CREATE TABLE ogrenciler (
        id INT AUTO_INCREMENT PRIMARY KEY,
        ad VARCHAR(50) NOT NULL,
        soyad VARCHAR(50) NOT NULL,
        yas INT,
        sehir VARCHAR(50),
        ortalama DECIMAL(5,2) DEFAULT 0
    )
""")

print("ogrenciler tablosu oluşturuldu")


#? TABLOLARI LİSTELEME

my_cursor.execute("SHOW TABLES")

for tablo in my_cursor:
    print(tablo)


#? TABLO YAPISINI GÖRME
#* DESCRIBE tablo → Sütunları ve özelliklerini gösterir

my_cursor.execute("DESCRIBE ogrenciler")

for sutun in my_cursor:
    print(sutun[0], "-", sutun[1])  #* sütun adı - veri tipi


#? SÜTUN EKLEME / SİLME
#* ALTER TABLE ile var olan tablo değiştirilir

my_cursor.execute("ALTER TABLE ogrenciler ADD email VARCHAR(100)")   #* Sütun ekler
my_cursor.execute("ALTER TABLE ogrenciler DROP COLUMN email")        #* Sütun siler


#? SİLME KOMUTLARI
#! Geri alınamaz, dikkatli kullanılmalıdır
#* DROP TABLE tablo        → Tabloyu tamamen siler
#* DROP DATABASE veritabani → Veritabanını içindeki tüm tablolarla siler


my_cursor.close()
connection.close()
