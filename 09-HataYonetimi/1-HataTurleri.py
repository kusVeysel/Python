#? HATA (EXCEPTION) TÜRLERİ
#* Program çalışırken bir hata oluşursa Python bir exception oluşturur ve program durur
#* Hata mesajının son satırı hatanın türünü ve sebebini gösterir:  ValueError: invalid literal for int()
#* Aşağıdakiler en sık karşılaşılan hata türleridir (her örnek try-except ile yakalanmıştır)


#? ValueError
#* Tür doğru ama değer uygun değil
try:
    int("abc")
except ValueError as hata:
    print("ValueError:", hata)


#? TypeError
#* Uyumsuz türlerle işlem yapıldı
try:
    10 + "20"
except TypeError as hata:
    print("TypeError:", hata)


#? ZeroDivisionError
#* Sıfıra bölme
try:
    10 / 0
except ZeroDivisionError as hata:
    print("ZeroDivisionError:", hata)


#? IndexError
#* Listede olmayan index'e erişildi
try:
    [10, 20, 30][5]
except IndexError as hata:
    print("IndexError:", hata)


#? KeyError
#* Dictionary'de olmayan key'e erişildi
try:
    {"isim": "Ahmet"}["meslek"]
except KeyError as hata:
    print("KeyError:", hata)


#? AttributeError
#* Nesnede olmayan özellik / metot kullanıldı
try:
    sayi = 10
    sayi.append(20)
except AttributeError as hata:
    print("AttributeError:", hata)


#? NameError
#* Tanımlanmamış değişken kullanıldı
try:
    print(tanimsiz_degisken)
except NameError as hata:
    print("NameError:", hata)


#? FileNotFoundError
#* Olmayan dosya açılmaya çalışıldı
#* Benzerleri: FileExistsError (dosya zaten var), PermissionError (erişim izni yok)
try:
    open("olmayan_dosya.txt", "r")
except FileNotFoundError as hata:
    print("FileNotFoundError:", hata)


#? ModuleNotFoundError / ImportError
#* Olmayan modül veya modülde olmayan bir şey import edildi
try:
    import olmayan_modul
except ModuleNotFoundError as hata:
    print("ModuleNotFoundError:", hata)


#? RecursionError
#* Fonksiyon kendini durmadan çağırdı
def sonsuz():
    return sonsuz()

try:
    sonsuz()
except RecursionError as hata:
    print("RecursionError:", hata)


#? KOD ÇALIŞMADAN ÖNCE OLUŞAN HATALAR
#* SyntaxError      → Yazım kuralı hatası:      if True print("a")
#* IndentationError → Girinti (boşluk) hatası
#* Bu hatalar try-except ile yakalanmaz, kod düzeltilmelidir


#? HATA HİYERARŞİSİ
#* BaseException → Tüm hataların en üst sınıfı (KeyboardInterrupt (Ctrl+C) gibi sistem çıkışlarını da kapsar)
#*  └── Exception → Normal hataların üst sınıfı. Genel yakalama için bu kullanılır
#*       ├── ValueError, TypeError, KeyError, IndexError ...
#*       └── OSError → FileNotFoundError, PermissionError ...
