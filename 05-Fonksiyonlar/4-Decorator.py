#? DECORATOR (Süsleyici)
#* Bir fonksiyonun kodunu değiştirmeden ona yeni özellik eklememizi sağlar
#* Fonksiyonu alır, onu saran (wrapper) yeni bir fonksiyon döndürür

#* @decorator yazımı aslında şuna eşittir:
#*   fonksiyon = decorator(fonksiyon)

#* *args, **kwargs → wrapper her türlü parametreyi alıp orijinal fonksiyona iletebilsin diye kullanılır
#* @wraps(func)    → Orijinal fonksiyonun adını (__name__) ve açıklamasını (__doc__) korur

from functools import wraps
import time


#? 1. Örnek - Temel Yapı
print("\n-------- 1. Örnek --------\n")

def log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"{func.__name__} başladı")   #* Fonksiyondan önce
        sonuc = func(*args, **kwargs)        #* Orijinal fonksiyon çalışır
        print(f"{func.__name__} bitti")      #* Fonksiyondan sonra
        return sonuc                         #* Orijinal fonksiyonun sonucu döndürülür
    return wrapper  #* Fonksiyonun kendisi döndürülür, çağrılmaz (wrapper() değil)

@log
def mesaj():
    print("Örnek fonksiyon çalışıyor")

mesaj()
print(mesaj.__name__)  #* @wraps olmasaydı "wrapper" yazardı


#? 2. Örnek - Yetki Kontrolü
#* Gerçek projelerde sayfa / API erişim kontrolünde kullanılır
print("\n-------- 2. Örnek --------\n")

def yetki_kontrol(func):
    @wraps(func)
    def wrapper(kullanici, *args, **kwargs):
        if not kullanici.get("yetki", False):
            print(f"{kullanici['ad']} için erişim reddedildi!")
            return  #* Yetki yoksa fonksiyon hiç çalışmaz
        return func(kullanici, *args, **kwargs)
    return wrapper

@yetki_kontrol
def hesabi_goster(kullanici):
    print(f"Hoş geldin, {kullanici['ad']}")

hesabi_goster({"ad": "Veysel", "yetki": True})
hesabi_goster({"ad": "Abuzer", "yetki": False})


#? 3. Örnek - Süre Ölçme
#* Performans testlerinde kullanılır
print("\n-------- 3. Örnek --------\n")

def sure_olc(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        baslangic = time.perf_counter()
        sonuc = func(*args, **kwargs)
        print(f"{func.__name__} {time.perf_counter() - baslangic:.4f} saniyede tamamlandı")
        return sonuc
    return wrapper

@sure_olc
def toplam(n):
    return sum(range(n))

print(toplam(1_000_000))


#? 4. Örnek - Decorator Zincirleme
#* Üst üste yazılan decorator'lar aşağıdan yukarıya uygulanır
#* @A @B fonksiyon → A(B(fonksiyon))
print("\n-------- 4. Örnek --------\n")

def kalin(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def italik(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<i>{func(*args, **kwargs)}</i>"
    return wrapper

@kalin
@italik
def merhaba(isim):
    return f"Merhaba {isim}"

print(merhaba("Veysel"))  # <b><i>Merhaba Veysel</i></b>


#? 5. Örnek - Parametre Alan Decorator
#* Decorator'a parametre verilecekse 3 katmanlı yapı kullanılır
print("\n-------- 5. Örnek --------\n")

def tekrarla(kez):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(kez):
                sonuc = func(*args, **kwargs)
            return sonuc
        return wrapper
    return decorator

@tekrarla(kez=3)  #* tekrarla(3) decorator döndürür, o da fonksiyona uygulanır
def selam(isim):
    print(f"Selam {isim}!")

selam("Veysel")
