> [!CAUTION]
> Bu repository henüz tamamlanmamıştır. Çalışmanız ve örnek olması adına açılmıştır.

# Python Konu Anlatımı

Konular sırayla ilerler. Her dosya kendi başına çalıştırılabilir ve içinde açıklamalı örnekler vardır.

## 01 - Giriş
| Dosya | Özet |
|---|---|
| 1-PrintInput | `print()` (sep, end), `input()` ve input'un her zaman str döndürmesi |
| 2-Degiskenler | Değişken oluşturma, isimlendirme kuralları, çoklu atama, unpacking, global/local |
| 3-VeriTurleri | Tüm veri türleri, `type()`, tip dönüşümü (casting), bilimsel gösterim |
| 4-Operatorler | Aritmetik, atama, karşılaştırma, mantıksal, `in` / `is` operatörleri |

## 02 - Stringler
| Dosya | Özet |
|---|---|
| 1-StringMetotlari | Index/slicing, büyük-küçük harf, strip, split/join, arama, kontrol metotları, hizalama |
| 2-OzelKarakterler | `\n`, `\t`, `\"`, `\\`, raw string, çok satırlı string |
| 3-StringFormatlama | f-string, `format()`, ondalık, binlik ayırıcı, yüzde, hizalama |
| 4-KarakterKodlama | ASCII/Unicode, `ord()`/`chr()`, sayı tabanları, `encode()`/`decode()` |

## 03 - Koşullar ve Döngüler
| Dosya | Özet |
|---|---|
| 1-Kosullar | if/elif/else, birden fazla koşul, boş kontrolü, ternary |
| 2-ForDongusu | for, `range()`, break/continue, `enumerate()`, `zip()`, list comprehension |
| 3-WhileDongusu | while, break/continue, `while True` ile kullanıcıdan değer alma |

## 04 - Veri Yapıları
| Dosya | Özet |
|---|---|
| 1-Liste | Ekleme, silme, sıralama, arama, sum/max/min, kopyalama tuzağı |
| 2-Tuple | Değiştirilemezlik, tek elemanlı tuple, count/index, unpacking |
| 3-Set | Tekrarsızlık, ekleme/silme, kesişim, birleşim, fark, alt küme |
| 4-Dictionary | Erişim (`[]` / `get`), ekleme, silme, keys/values/items, iç içe dict, dict comprehension |

## 05 - Fonksiyonlar
| Dosya | Özet |
|---|---|
| 1-Fonksiyonlar | def, return, varsayılan ve isimli parametre, `*args`, `**kwargs`, recursion |
| 2-Lambda | Lambda yazımı, lambda içinde koşul, fonksiyondan lambda döndürme |
| 3-MapFilterSorted | `map()`, `filter()`, `sorted()` ve `key` parametresi |
| 4-Decorator | Decorator yapısı, `@wraps`, yetki kontrolü, süre ölçme, zincirleme, parametreli decorator |
| 5-OrnekSayiyiYaziyaCevirme | 4 basamaklı sayıyı yazıya çeviren örnek |

## 06 - Modüller
| Dosya | Özet |
|---|---|
| 1-ModulOlusturma/ | Kendi modülünü yazma, import şekilleri, `if __name__ == "__main__"` |
| 2-RandomModulu | randint, choice, choices, sample, shuffle, seed, rastgele şifre örneği |
| 3-MathModulu | Yuvarlama, kök, üs, logaritma, faktöriyel, EBOB/EKOK, trigonometri |
| 4-StatisticsModulu | Ortalama, medyan, mod, standart sapma, varyans |
| 5-DatetimeModulu | Şu anki tarih, strftime/strptime, timedelta, tarih farkı, süre ölçme |

## 07 - OOP
| Dosya | Özet |
|---|---|
| 1-SinifVeNesne | class, `__init__`, self, class/instance attribute, `__str__`/`__repr__` |
| 2-Kalitim | Inheritance, `super()`, method overriding, isinstance/issubclass/hasattr |
| 3-Polymorphism | Polymorphism ve duck typing |
| 4-Kapsulleme | Public / protected (`_`) / private (`__`) |
| 5-Property | `@property` ile getter, setter, deleter |
| 6-AbstractClass | `ABC`, `@abstractmethod` |
| 7-SihirliMetotlar | `__len__`, `__getitem__`, karşılaştırma, aritmetik, `__call__`, iterator, `__getattr__` |
| 8-StaticVeClassMethod | `@staticmethod`, `@classmethod`, alternatif constructor |
| 9-AggregationComposition | Sınıflar arası "has-a" ilişkileri |
| 10-IcIceSinif | Nested class |
| 11-Metaprogramming | getattr/setattr, `type()` ile sınıf, `__new__` ve Singleton, monkey patching, `__init_subclass__` |

## 08 - Dosya İşlemleri
| Dosya | Özet |
|---|---|
| 1-DosyaOkumaYazma | Açma modları, with, read/write, seek/tell, araya ekleme, binary mod |
| 2-OsModulu | os.path, dosya/klasör kontrolü, yeniden adlandırma, silme, listeleme, klasör oluşturma |

## 09 - Hata Yönetimi
| Dosya | Özet |
|---|---|
| 1-HataTurleri | En sık karşılaşılan hata türleri ve hata hiyerarşisi |
| 2-TryExcept | try/except/else/finally, birden fazla hata, doğru değer alana kadar sorma |
| 3-RaiseVeOzelHata | raise, kendi hata sınıfımız, assert |

## 10 - Regex ve JSON
| Dosya | Özet |
|---|---|
| 1-RegEx | Regex karakterleri, findall/search/sub/split, gruplar, lookahead, doğrulama örnekleri |
| 2-Json | dumps/loads, dump/load, JSON dosyası okuma, yazma ve güncelleme |

## 11 - Web İşlemleri
| Dosya | Özet |
|---|---|
| 1-RequestsModulu | HTTP metotları ve durum kodları, GET/POST/PUT/PATCH/DELETE, params, headers, hata yönetimi, Session |
| 2-BeautifulSoupModulu | HTML parse etme, find/find_all, CSS seçicileri, tablo verisi çekme, gerçek siteden veri çekme |

## 12 - MySQL
| Dosya | Özet |
|---|---|
| 1-Baglanti | MySQL'e bağlanma, cursor, veritabanlarını listeleme, bağlantı hatası yakalama |
| 2-VeritabaniVeTablo | Veritabanı ve tablo oluşturma, veri tipleri, PRIMARY KEY, AUTO_INCREMENT, ALTER TABLE |
| 3-VeriEkleme | INSERT, `%s` ile güvenli ekleme (SQL Injection), `commit()`, `executemany()` |
| 4-VeriOkuma | SELECT, fetchall/fetchone, WHERE, LIKE, ORDER BY, LIMIT, COUNT/AVG, GROUP BY |
| 5-GuncellemeVeSilme | UPDATE, DELETE, `rollback()` ile değişikliği geri alma |

## 13 - PostgreSQL
| Dosya | Özet |
|---|---|
| 1-Baglanti | psycopg2 ile bağlanma, port/dbname, veritabanlarını listeleme, `with` kullanımı, bağlantı hatası |
| 2-VeritabaniVeTablo | autocommit, USE yerine yeniden bağlanma, SERIAL, veri tipleri, information_schema |
| 3-VeriEkleme | INSERT, `%s` ile güvenli ekleme, `commit()`, `RETURNING id`, `executemany()` |
| 4-VeriOkuma | SELECT, fetchall/fetchone, WHERE, LIKE/ILIKE, ORDER BY, LIMIT, GROUP BY, RealDictCursor |
| 5-GuncellemeVeSilme | UPDATE, DELETE ... RETURNING, `rollback()`, hatadan sonra rollback zorunluluğu |

## 12 - Projeler
| Dosya | Özet |
|---|---|
| 1-TelefonRehberi/ | Dosyaya kayıt tutan, sınıf ile yazılmış telefon rehberi (`main.py` çalıştırılır) |
