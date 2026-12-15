#? REQUESTS MODÜLÜ
#* requests, Python ile internet üzerindeki sitelere ve API'lere HTTP istekleri göndermek için kullanılan bir modüldür
#* Bir web sayfasının içeriğini almak, bir API'den veri çekmek veya bir API'ye veri göndermek için kullanılır
#* Python'ın kendi içinde gelen bir modül değildir, ayrıca kurulması gerekir

#* Kurulum (terminale yazılır):
# pip install requests

import requests


#? API NEDİR?
#* API (Application Programming Interface), programların birbiriyle konuşmasını sağlayan bir arayüzdür
#* Biz bir adrese (URL) istek göndeririz, karşı taraf bize genellikle JSON formatında veri döndürür
#* Bu dosyada örnekler için ücretsiz test API'si olan jsonplaceholder kullanılmıştır
# Örnek: https://jsonplaceholder.typicode.com/users → Kullanıcı listesini döndürür


#? İLK ÖRNEK

my_url = 'https://jsonplaceholder.typicode.com/users'

result = requests.get(my_url).json()
print(len(result), "kullanıcı geldi")
print(result[0]["name"])


#? HTTP METOTLARI
#* İstek gönderirken ne yapmak istediğimizi HTTP metodu ile belirtiriz

#* GET    → Veri almak için kullanılır                    → requests.get()
#* POST   → Yeni veri göndermek / oluşturmak için         → requests.post()
#* PUT    → Var olan veriyi TAMAMEN güncellemek için      → requests.put()
#* PATCH  → Var olan verinin bir KISMINI güncellemek için → requests.patch()
#* DELETE → Veriyi silmek için                            → requests.delete()


#? HTTP DURUM KODLARI (STATUS CODE)
#* Sunucu her isteğe bir durum kodu ile cevap verir. Bu kod isteğin başarılı olup olmadığını gösterir

#* 1xx → Bilgilendirme
#* 2xx → Başarılı
# 200 OK         → İstek başarılı
# 201 Created    → Yeni veri başarıyla oluşturuldu (genelde POST sonrası)
# 204 No Content → İstek başarılı fakat geri dönen içerik yok

#* 3xx → Yönlendirme
# 301 Moved Permanently → Adres kalıcı olarak değişti

#* 4xx → İstemci (bizim) kaynaklı hata
# 400 Bad Request  → Hatalı istek
# 401 Unauthorized → Kimlik doğrulama gerekli
# 403 Forbidden    → Erişim izni yok
# 404 Not Found    → Aranan sayfa/veri bulunamadı

#* 5xx → Sunucu kaynaklı hata
# 500 Internal Server Error → Sunucuda hata oluştu
# 503 Service Unavailable   → Sunucu şu anda hizmet veremiyor


print("------------------------------------------")
#? GET İSTEĞİ
#* requests.get() bir Response (cevap) nesnesi döndürür
#* Sunucudan gelen tüm bilgiler bu nesnenin içindedir

response = requests.get("https://jsonplaceholder.typicode.com/users/1")

print(type(response))  # <class 'requests.models.Response'>


#? RESPONSE NESNESİNİN ÖZELLİKLERİ

#* status_code → Sunucunun döndürdüğü durum kodu
print(response.status_code)  # 200

#* ok → Durum kodu 400'den küçükse True, değilse False döndürür
print(response.ok)  # True

#* reason → Durum kodunun yazı ile açıklaması
print(response.reason)  # OK

#* url → İsteğin gönderildiği adres
print(response.url)

#* headers → Sunucunun gönderdiği başlık bilgileri (dict gibi kullanılır)
print(response.headers["Content-Type"])

#* encoding → Gelen içeriğin karakter kodlaması
print(response.encoding)

#* elapsed → İsteğin ne kadar sürede cevaplandığı
print(response.elapsed)

#* text → Gelen içeriği str olarak döndürür
print(response.text[:100])  # ilk 100 karakter

#* content → Gelen içeriği bytes olarak döndürür (resim, pdf gibi dosyalarda kullanılır)
print(response.content[:100])

#* json() → Gelen JSON içeriğini Python veri türüne (dict / list) çevirir
#* 10-RegexVeJson/2-Json.py dosyasındaki json.loads(response.text) ile aynı işi yapar
user = response.json()

print(type(user))  # dict
print(user["name"])
print(user["email"])
print(user["address"]["city"])


print("------------------------------------------")
#? JSON VERİSİ ÜZERİNDE DÖNGÜ
#* Gelen veri bir liste ise for döngüsü ile tek tek elemanlarına ulaşabiliriz

users = requests.get("https://jsonplaceholder.typicode.com/users").json()

print(type(users))  # list

for user in users:
    print(user["id"], user["name"], "-", user["company"]["name"])


print("------------------------------------------")
#? PARAMS (URL PARAMETRELERİ)
#* URL'nin sonuna ?anahtar=değer şeklinde parametre ekleyerek filtreleme yapabiliriz
#* Bunu elle yazmak yerine params parametresine dict vererek yapmak daha temizdir

# Elle yazım:
# https://jsonplaceholder.typicode.com/posts?userId=1

parametreler = {
    "userId": 1
}

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params=parametreler
)

#* requests parametreleri URL'ye kendisi ekler
print(response.url)
# https://jsonplaceholder.typicode.com/posts?userId=1

for post in response.json():
    print(post["id"], post["title"])


print("------------------------------------------")
#? HEADERS (BAŞLIK BİLGİLERİ)
#* İstekle birlikte ek bilgiler göndermek için headers kullanılır
#* Örneğin hangi tarayıcıdan istek attığımızı (User-Agent) veya API anahtarını (Authorization) gönderebiliriz
#* Bazı siteler User-Agent olmadan gelen istekleri engelleyebilir

basliklar = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1",
    headers=basliklar
)

#* response.request → Bizim gönderdiğimiz isteğin bilgilerini tutar
print(response.request.headers)

#* API anahtarı gerektiren servislerde genellikle şu şekilde kullanılır:
# headers = {"Authorization": "Bearer API_ANAHTARINIZ"}


print("------------------------------------------")
#? TIMEOUT
#* Sunucu cevap vermezse programımız sonsuza kadar bekleyebilir
#* timeout ile en fazla kaç saniye bekleneceğini belirtiriz
#* Gerçek projelerde her istekte timeout kullanılması önerilir

response = requests.get(
    "https://jsonplaceholder.typicode.com/users",
    timeout=5
)

print(response.status_code)


print("------------------------------------------")
#? POST İSTEĞİ
#* Sunucuya yeni veri göndermek için kullanılır
#* json= parametresi ile dict gönderirsek requests onu otomatik olarak JSON'a çevirir
#* jsonplaceholder bir test API'si olduğu için veriyi gerçekten kaydetmez, sadece kaydetmiş gibi cevap döndürür

yeni_post = {
    "title": "Python Requests",
    "body": "requests modülü ile POST isteği gönderiyorum",
    "userId": 1
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=yeni_post
)

print(response.status_code)  # 201 → Created
print(response.json())


#* json= ve data= farkı
#* json= → Veriyi JSON formatında gönderir (API'lerde genelde bu kullanılır)
#* data= → Veriyi form verisi olarak gönderir (HTML formları gibi)

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    data={"title": "Form verisi", "userId": 1}
)

print(response.json())


print("------------------------------------------")
#? PUT İSTEĞİ
#* Var olan veriyi tamamen günceller
#* Gönderilmeyen alanlar silinmiş kabul edilir

guncel_post = {
    "id": 1,
    "title": "Yeni Başlık",
    "body": "Yeni içerik",
    "userId": 1
}

response = requests.put(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=guncel_post
)

print(response.status_code)
print(response.json())


#? PATCH İSTEĞİ
#* Var olan verinin sadece belirtilen alanlarını günceller

response = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1",
    json={"title": "Sadece başlık değişti"}
)

print(response.status_code)
print(response.json())


#? DELETE İSTEĞİ
#* Veriyi siler

response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")

print(response.status_code)  # 200


print("------------------------------------------")
#? DURUM KODUNU KONTROL ETME
#* Olmayan bir veri istenirse sunucu 404 döndürür
#* requests bu durumda hata VERMEZ, kontrolü bizim yapmamız gerekir

response = requests.get("https://jsonplaceholder.typicode.com/users/999")

if response.status_code == 200:
    print(response.json())
else:
    print("Hata kodu:", response.status_code)  # 404


#? raise_for_status()
#* Durum kodu 4xx veya 5xx ise HTTPError hatası oluşturur
#* Başarılı ise hiçbir şey yapmaz

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users/999")
    response.raise_for_status()

except requests.exceptions.HTTPError as hata:
    print("HTTP hatası:", hata)


print("------------------------------------------")
#? REQUESTS EXCEPTION TÜRLERİ
#* İnternet istekleri birçok sebeple başarısız olabilir (internet yok, site kapalı, geç cevap...)
#* Bu yüzden istekler 09-HataYonetimi klasöründeki gibi try-except içinde yazılmalıdır

#* requests.exceptions.ConnectionError → Sunucuya bağlanılamadığında (internet yok, adres yanlış)
#* requests.exceptions.Timeout         → Sunucu timeout süresi içinde cevap vermediğinde
#* requests.exceptions.HTTPError       → raise_for_status() ile 4xx / 5xx durumunda
#* requests.exceptions.RequestException → Tüm requests hatalarının üst sınıfıdır

try:
    #* timeout çok küçük verildiği için Timeout hatası oluşacaktır
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=0.001
    )

except requests.exceptions.Timeout:
    print("Sunucu zamanında cevap vermedi.")

except requests.exceptions.ConnectionError:
    print("Bağlantı kurulamadı.")


try:
    response = requests.get("https://boyle-bir-site-yok-12345.com", timeout=5)

except requests.exceptions.ConnectionError:
    print("Bağlantı kurulamadı, adres yanlış olabilir.")


#* Tüm hataları tek seferde yakalamak için RequestException kullanılabilir

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5)
    response.raise_for_status()
    print("İstek başarılı.")

except requests.exceptions.RequestException as hata:
    print("İstek sırasında hata oluştu:", hata)


print("------------------------------------------")
#? SESSION
#* Aynı siteye birden fazla istek atacaksak Session kullanmak daha hızlıdır
#* Bağlantıyı tekrar tekrar kurmaz, headers ve cookie bilgilerini her istekte otomatik gönderir
#* with ile kullanılırsa iş bitince session otomatik kapanır

with requests.Session() as session:

    session.headers.update({"User-Agent": "Mozilla/5.0"})

    for i in range(1, 4):
        user = session.get(f"https://jsonplaceholder.typicode.com/users/{i}", timeout=5).json()
        print(user["name"])


print("------------------------------------------")
#? DOSYA İNDİRME
#* Resim, pdf gibi dosyalar bytes olarak gelir, bu yüzden response.content kullanılır
#* Dosyaya yazarken "wb" (write binary) modu kullanılır

# response = requests.get("https://site.com/resim.jpg", timeout=10)
#
# with open("resim.jpg", "wb") as f:
#     f.write(response.content)


#? GELEN VERİYİ JSON DOSYASINA KAYDETME
#* requests ile alınan veriyi json modülü ile dosyaya kaydedebiliriz

import json
import os

users = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5).json()

kisa_liste = []

for user in users:
    kisa_liste.append({
        "isim": user["name"],
        "email": user["email"],
        "sehir": user["address"]["city"]
    })

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.json"), "w", encoding="utf-8") as f:
    json.dump(kisa_liste, f, ensure_ascii=False, indent=4)

print("users.json dosyası oluşturuldu.")


print("------------------------------------------")
#? ÖRNEK: KULLANICININ GÖNDERİLERİNİ LİSTELEME

def kullanici_gonderileri(user_id):

    try:
        user = requests.get(
            f"https://jsonplaceholder.typicode.com/users/{user_id}",
            timeout=5
        )
        user.raise_for_status()

        posts = requests.get(
            "https://jsonplaceholder.typicode.com/posts",
            params={"userId": user_id},
            timeout=5
        )
        posts.raise_for_status()

    except requests.exceptions.HTTPError:
        print("Kullanıcı bulunamadı.")
        return

    except requests.exceptions.RequestException as hata:
        print("Bağlantı hatası:", hata)
        return

    print(user.json()["name"], "kullanıcısının gönderileri:")

    for post in posts.json():
        print("-", post["title"])


kullanici_gonderileri(2)
kullanici_gonderileri(999)


#? Kısa Mantık

#* requests.get()     : Veri al
#* requests.post()    : Veri gönder / oluştur
#* requests.put()     : Verinin tamamını güncelle
#* requests.patch()   : Verinin bir kısmını güncelle
#* requests.delete()  : Veri sil

#* response.status_code : Durum kodu
#* response.text        : İçerik (str)
#* response.content     : İçerik (bytes)
#* response.json()      : İçerik (dict / list)

#* params=  : URL parametreleri
#* headers= : Başlık bilgileri
#* json=    : JSON veri gönderme
#* timeout= : Maksimum bekleme süresi
