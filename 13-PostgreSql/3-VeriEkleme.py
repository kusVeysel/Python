#? VERİ EKLEME (INSERT)
#* INSERT INTO tablo (sütun1, sütun2) VALUES (değer1, değer2)
#! Önce 2-VeritabaniVeTablo.py çalıştırılmalıdır
#! Bu dosya her çalıştığında aynı kayıtlar tekrar eklenir. Sıfırlamak için 2. dosyayı tekrar çalıştırın

import psycopg2

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    user="postgres",
    password="postgres",
    dbname="okul"
)

my_cursor = connection.cursor()


#? TEK KAYIT EKLEME
#* Değerlerin yerine %s yazılır, değerler ayrı bir tuple olarak verilir (MySQL ile aynı)
#* id yazılmaz, SERIAL olduğu için otomatik verilir

sql = "INSERT INTO ogrenciler (ad, soyad, yas, sehir, ortalama) VALUES (%s, %s, %s, %s, %s)"
degerler = ("Veysel", "KUŞ", 19, "Kahramanmaraş", 85.5)

my_cursor.execute(sql, degerler)

#! commit() yapılmadan değişiklikler veritabanına KAYDEDİLMEZ
connection.commit()

print("Eklenen kayıt sayısı:", my_cursor.rowcount)


#? RETURNING → EKLENEN KAYDIN id'SİNİ ALMA
#! MySQL'deki lastrowid PostgreSQL'de çalışmaz (0 döner)
#* Bunun yerine sorgunun sonuna RETURNING sütun yazılır ve sonuç fetchone() ile okunur

my_cursor.execute(
    "INSERT INTO ogrenciler (ad, soyad, yas) VALUES (%s, %s, %s) RETURNING id",
    ("Elif", "Arslan", 20)
)
yeni_id = my_cursor.fetchone()[0]
connection.commit()

print("Eklenen kaydın id'si:", yeni_id)


#? NEDEN %s KULLANILIR? (SQL Injection)
#! Değerler asla f-string veya + ile SQL komutunun içine yazılmamalıdır
#* %s kullanıldığında değerler güvenli şekilde komuta yerleştirilir

# ad = input("Ad: ")
# my_cursor.execute(f"INSERT INTO ogrenciler (ad) VALUES ('{ad}')")   → YANLIŞ
# my_cursor.execute("INSERT INTO ogrenciler (ad) VALUES (%s)", (ad,))  → DOĞRU

#! Tek değer gönderilirken de tuple olmalıdır: (ad,) → sondaki virgül unutulmamalı


#? ÇOKLU KAYIT EKLEME
#* executemany(sql, liste) → Listedeki her tuple için komutu çalıştırır

ogrenciler = [
    ("Ali", "Yılmaz", 20, "Ankara", 72.25),
    ("Ayşe", "Demir", 22, "İzmir", 91.00),
    ("Mehmet", "Kaya", 21, "İstanbul", 64.75),
    ("Zeynep", "Çelik", 19, "Ankara", 88.50),
    ("Eren", "Şahin", 23, "Kahramanmaraş", 55.00)
]

my_cursor.executemany(sql, ogrenciler)
connection.commit()

print(len(ogrenciler), "kayıt eklendi")  #* executemany sonrası rowcount güvenilir değildir


#? SADECE BAZI SÜTUNLARA EKLEME
#* Yazılmayan sütunlar NULL (boş) veya DEFAULT değerini alır

my_cursor.execute(
    "INSERT INTO ogrenciler (ad, soyad) VALUES (%s, %s)",
    ("Can", "Aydın")
)
connection.commit()


my_cursor.close()
connection.close()
