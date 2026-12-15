#? BEAUTIFULSOUP4 MODÜLÜ
#* BeautifulSoup, HTML ve XML dosyalarının içinden veri ayıklamak (parse etmek) için kullanılan bir modüldür
#* Bir web sayfasındaki başlıkları, linkleri, tabloları, fiyatları vb. bilgileri çekmek için kullanılır
#* Web sayfalarından bu şekilde veri toplamaya Web Scraping (Web Kazıma) denir
#* Python'ın kendi içinde gelen bir modül değildir, ayrıca kurulması gerekir

#* Kurulum (terminale yazılır):
# pip install beautifulsoup4

#* Genellikle requests ile birlikte kullanılır:
#* requests      → Sayfanın HTML kodunu internetten indirir (1-RequestsModulu.py)
#* BeautifulSoup → İndirilen HTML kodunun içinden istediğimiz veriyi bulur

from bs4 import BeautifulSoup
import requests


#? HTML YAPISI HATIRLATMA
#* HTML, etiketlerden (tag) oluşur
# <etiket özellik="değer">İçerik</etiket>

# Örnek: <a href="https://google.com" class="link">Google</a>
# a          → etiket adı (tag)
# href,class → özellikler (attribute)
# Google     → etiketin içindeki metin (text)


#? ÖRNEK HTML
#* Konuları internete bağlı kalmadan anlatmak için örnek bir HTML metni kullanıyoruz
#* Gerçek bir sitede bu metin requests.get(url).text ile gelir

html = """
<html>
<head>
    <title>Python Kursu</title>
</head>
<body>
    <h1 id="baslik">Python Öğreniyorum</h1>

    <p class="aciklama">Bu sayfa BeautifulSoup örneği içindir.</p>
    <p class="aciklama kalin">İkinci paragraf.</p>
    <p>Sınıfı olmayan paragraf.</p>

    <div id="dersler">
        <ul>
            <li class="ders">Değişkenler</li>
            <li class="ders">Döngüler</li>
            <li class="ders aktif">Fonksiyonlar</li>
            <li class="ders">OOP</li>
        </ul>
    </div>

    <div id="linkler">
        <a href="https://www.python.org" class="link">Python</a>
        <a href="https://github.com" class="link" target="_blank">GitHub</a>
        <a href="/iletisim">İletişim</a>
    </div>

    <img src="logo.png" alt="Python Logosu">

    <table id="ogrenciler">
        <tr>
            <th>Ad</th>
            <th>Yaş</th>
            <th>Şehir</th>
        </tr>
        <tr>
            <td>Ali</td>
            <td>20</td>
            <td>Ankara</td>
        </tr>
        <tr>
            <td>Ayşe</td>
            <td>22</td>
            <td>İzmir</td>
        </tr>
        <tr>
            <td>Veysel</td>
            <td>19</td>
            <td>Kahramanmaraş</td>
        </tr>
    </table>
</body>
</html>
"""


#? BEAUTIFULSOUP NESNESİ OLUŞTURMA
#* BeautifulSoup(html_metni, "parser") şeklinde kullanılır
#* Parser, HTML metnini okuyup ağaç yapısına çeviren araçtır

#* "html.parser" → Python ile birlikte gelir, ek kurulum gerektirmez
#* "lxml"        → Daha hızlıdır, pip install lxml ile kurulmalıdır
#* "html5lib"    → Tarayıcı gibi çok esnek çalışır, yavaştır, pip install html5lib ile kurulmalıdır

soup = BeautifulSoup(html, "html.parser")

print(type(soup))  # <class 'bs4.BeautifulSoup'>


#? PRETTIFY
#* HTML kodunu düzenli ve girintili şekilde string olarak döndürür

print(soup.prettify())


print("------------------------------------------")
#? ETİKETE NOKTA İLE ERİŞME
#* soup.etiket_adi şeklinde yazılırsa sayfadaki İLK eşleşen etiket döndürülür

print(soup.title)  # <title>Python Kursu</title>
print(soup.h1)     # <h1 id="baslik">Python Öğreniyorum</h1>
print(soup.p)      # Sadece ilk <p> etiketi gelir

#* Nokta ile iç içe ilerlenebilir
print(soup.head.title)


#? ETİKET BİLGİLERİ

#* name → Etiketin adı
print(soup.h1.name)  # h1

#* text → Etiketin içindeki tüm metin (iç içe etiketlerin metinleri dahil)
print(soup.h1.text)  # Python Öğreniyorum

#* string → Etiketin içinde sadece tek bir metin varsa onu döndürür
#* İçinde birden fazla etiket varsa None döndürür
print(soup.title.string)  # Python Kursu
print(soup.ul.string)     # None

#* get_text() → text ile aynıdır, ek olarak parametre alabilir
#* strip=True → Baştaki ve sondaki boşlukları temizler
#* separator  → İç içe metinlerin arasına konacak karakteri belirler
print(soup.ul.get_text(separator=", ", strip=True))
# Değişkenler, Döngüler, Fonksiyonlar, OOP


print("------------------------------------------")
#? ATTRIBUTE (ÖZELLİK) DEĞERLERİNE ERİŞME

link = soup.a

#* etiket["özellik"] → Özellik yoksa KeyError verir
print(link["href"])  # https://www.python.org

#* etiket.get("özellik") → Özellik yoksa None döndürür (daha güvenlidir)
print(link.get("href"))
print(link.get("target"))  # None

#* attrs → Tüm özellikleri dict olarak döndürür
print(link.attrs)  # {'href': 'https://www.python.org', 'class': ['link']}

#* class birden fazla değer alabildiği için her zaman liste olarak döner
print(soup.find("p", class_="kalin")["class"])  # ['aciklama', 'kalin']

print(soup.img["src"], "-", soup.img["alt"])


print("------------------------------------------")
#? FIND
#* Aranan şarta uyan İLK etiketi döndürür
#* Bulamazsa None döndürür

print(soup.find("p"))

#* id ile arama
print(soup.find(id="baslik"))

#* class ile arama
#* class Python'da özel bir kelime olduğu için class_ şeklinde yazılır
print(soup.find("p", class_="aciklama"))

#* attrs ile arama (her türlü özellik için kullanılabilir)
print(soup.find("a", attrs={"target": "_blank"}))

#* Bulunamazsa None döner, bu yüzden kullanmadan önce kontrol etmek iyi olur
sonuc = soup.find("span")

if sonuc:
    print(sonuc.text)
else:
    print("Etiket bulunamadı.")


print("------------------------------------------")
#? FIND_ALL
#* Aranan şarta uyan TÜM etiketleri liste olarak döndürür
#* Bulamazsa boş liste döndürür

paragraflar = soup.find_all("p")

print(len(paragraflar))  # 3

for p in paragraflar:
    print(p.text)


#* class ile arama
dersler = soup.find_all("li", class_="ders")

for ders in dersler:
    print(ders.text)


#* limit → En fazla kaç sonuç döneceğini belirler
print(soup.find_all("li", limit=2))


#* Birden fazla etiketi aynı anda aramak için liste verilebilir
for etiket in soup.find_all(["h1", "title"]):
    print(etiket.name, ":", etiket.text)


#* string → Etiketin içindeki metne göre arama yapar
print(soup.find_all("li", string="OOP"))


#* Özellik değeri yerine True verilirse o özelliğe sahip tüm etiketler gelir
for a in soup.find_all("a", href=True):
    print(a["href"])


#* find_all() yerine soup() şeklinde kısa yazım da kullanılabilir
print(soup("li"))


print("------------------------------------------")
#? BİR ETİKETİN İÇİNDE ARAMA
#* find ve find_all sadece soup üzerinde değil, her etiket üzerinde kullanılabilir
#* Böylece arama sadece o etiketin içinde yapılır

linkler_div = soup.find("div", id="linkler")

for a in linkler_div.find_all("a"):
    print(a.text, "→", a.get("href"))


print("------------------------------------------")
#? SELECT / SELECT_ONE (CSS SEÇİCİLERİ)
#* HTML elemanlarını CSS seçicileri ile bulmamızı sağlar
#* select()     → Uyan TÜM elemanları liste olarak döndürür (find_all gibi)
#* select_one() → Uyan İLK elemanı döndürür (find gibi)

#* CSS seçicileri:
# etiket          → li
# .class          → .ders
# #id             → #baslik
# etiket.class    → li.aktif
# ata cocuk       → div ul li (div içindeki ul içindeki li)
# ata > cocuk     → ul > li  (sadece doğrudan çocuk)
# [özellik]       → a[href]
# [özellik=değer] → a[target="_blank"]

print(soup.select_one("#baslik").text)

print(soup.select_one("li.aktif").text)  # Fonksiyonlar

for li in soup.select("#dersler ul > li"):
    print(li.text)

for a in soup.select('a[target="_blank"]'):
    print(a["href"])

#* href değeri https ile başlayan linkler
for a in soup.select('a[href^="https"]'):
    print(a["href"])


print("------------------------------------------")
#? AĞAÇ YAPISINDA GEZİNME
#* HTML iç içe etiketlerden oluşan bir ağaç yapısıdır
#* Bir etiketten yola çıkarak üstündeki, altındaki veya yanındaki etiketlere ulaşabiliriz

aktif = soup.find("li", class_="aktif")

#* parent → Bir üstteki (kapsayan) etiket
print(aktif.parent.name)  # ul

#* find_parent() → Yukarı doğru şarta uyan ilk etiketi arar
print(aktif.find_parent("div")["id"])  # dersler

#* find_next_sibling() → Aynı seviyedeki bir sonraki etiket
print(aktif.find_next_sibling("li").text)  # OOP

#* find_previous_sibling() → Aynı seviyedeki bir önceki etiket
print(aktif.find_previous_sibling("li").text)  # Döngüler

#* children → Doğrudan alt etiketler (iterator döndürür)
#* HTML'deki boşluklar ve alt satırlar da metin olarak sayıldığı için name kontrolü yapılır
for cocuk in soup.ul.children:
    if cocuk.name:
        print(cocuk.text)

#* contents → Doğrudan alt elemanları liste olarak döndürür
print(len(soup.ul.contents))

#* find_next() → Belgede kendisinden sonra gelen ilk uygun etiketi bulur
print(soup.h1.find_next("p").text)

#* NOT: next_sibling / previous_sibling da vardır fakat aradaki boşlukları (\n) da döndürebilir
#* Bu yüzden find_next_sibling() kullanmak daha güvenlidir


print("------------------------------------------")
#? TABLO VERİSİ ÇEKME

tablo = soup.find("table", id="ogrenciler")

satirlar = tablo.find_all("tr")

#* İlk satır başlık satırıdır
basliklar = [th.text for th in satirlar[0].find_all("th")]
print(basliklar)

ogrenciler = []

for satir in satirlar[1:]:
    hucreler = [td.text for td in satir.find_all("td")]

    #* zip ile başlıkları ve hücreleri eşleştirip dict oluşturuyoruz
    ogrenciler.append(dict(zip(basliklar, hucreler)))

for ogrenci in ogrenciler:
    print(ogrenci)


print("------------------------------------------")
#? HTML DEĞİŞTİRME
#* BeautifulSoup ile sadece veri okunmaz, HTML üzerinde değişiklik de yapılabilir

baslik = soup.find("h1")

#* Metni değiştirme
baslik.string = "BeautifulSoup Öğreniyorum"

#* Özellik ekleme / değiştirme
baslik["class"] = "ana-baslik"

print(baslik)

#* Özellik silme
del baslik["class"]

#* Yeni etiket oluşturma ve ekleme
yeni_ders = soup.new_tag("li", attrs={"class": "ders"})
yeni_ders.string = "Web Scraping"
soup.ul.append(yeni_ders)

print(soup.ul.get_text(separator=", ", strip=True))

#* Etiketi silme
soup.find("p").decompose()

print(len(soup.find_all("p")))  # 2


print("------------------------------------------")
#? GERÇEK BİR SİTEDEN VERİ ÇEKME
#* Adımlar:
#* 1) requests ile sayfanın HTML kodu indirilir
#* 2) BeautifulSoup ile HTML parse edilir
#* 3) Tarayıcıda sayfaya sağ tık → "İncele" (F12) ile istenen verinin hangi etiket ve class içinde olduğuna bakılır
#* 4) find / find_all / select ile veri çekilir

#* quotes.toscrape.com ve books.toscrape.com web scraping çalışmak için yapılmış sitelerdir

url = "https://quotes.toscrape.com"

try:
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
    response.raise_for_status()

except requests.exceptions.RequestException as hata:
    print("Sayfa alınamadı:", hata)

else:
    soup = BeautifulSoup(response.text, "html.parser")

    #* Her söz <div class="quote"> içinde bulunuyor
    for quote in soup.find_all("div", class_="quote"):

        soz = quote.find("span", class_="text").text
        yazar = quote.find("small", class_="author").text
        etiketler = [a.text for a in quote.find_all("a", class_="tag")]

        print(soz)
        print("-", yazar, etiketler)
        print()


print("------------------------------------------")
#? ÖRNEK: KİTAP ADLARINI VE FİYATLARINI ÇEKİP JSON'A KAYDETME

import json
import os

url = "https://books.toscrape.com"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

except requests.exceptions.RequestException as hata:
    print("Sayfa alınamadı:", hata)

else:
    #* response.content verilirse BeautifulSoup karakter kodlamasını kendisi algılar
    #* Böylece £ gibi özel karakterler bozuk görünmez
    soup = BeautifulSoup(response.content, "html.parser")

    kitaplar = []

    for kitap in soup.select("article.product_pod"):

        #* Kitap adının tamamı <a> etiketinin title özelliğinde bulunuyor
        ad = kitap.h3.a["title"]
        fiyat = kitap.select_one("p.price_color").text
        stok = kitap.select_one("p.instock.availability").get_text(strip=True)

        kitaplar.append({
            "ad": ad,
            "fiyat": fiyat,
            "stok": stok
        })

    for kitap in kitaplar[:5]:
        print(kitap["ad"], "→", kitap["fiyat"])

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitaplar.json"), "w", encoding="utf-8") as f:
        json.dump(kitaplar, f, ensure_ascii=False, indent=4)

    print(len(kitaplar), "kitap kitaplar.json dosyasına kaydedildi.")


#? DİKKAT EDİLMESİ GEREKENLER
#* Her site veri çekilmesine izin vermez. Sitenin kullanım şartlarına ve site.com/robots.txt dosyasına bakılmalıdır
#* Siteye çok kısa sürede çok fazla istek atılmamalıdır, gerekirse istekler arasında time.sleep() ile beklenmelidir
#* Sitenin HTML yapısı değişirse yazdığımız kod çalışmayabilir
#* JavaScript ile sonradan yüklenen içerikler requests ile gelmez (bunlar için Selenium / Playwright gibi araçlar kullanılır)
#* Site bir API sunuyorsa HTML kazımak yerine API kullanmak her zaman daha iyidir (1-RequestsModulu.py)


#? Kısa Mantık

#* BeautifulSoup(html, "html.parser") : HTML'i parse eder
#* soup.etiket         : İlk eşleşen etiket
#* find()              : İlk eşleşen etiket (yoksa None)
#* find_all()          : Tüm eşleşen etiketler (liste)
#* select_one()        : CSS seçici ile ilk eleman
#* select()            : CSS seçici ile tüm elemanlar (liste)
#* .text / get_text()  : Etiketin içindeki metin
#* ["özellik"] / get() : Özellik değeri (href, src, class ...)
#* parent / children   : Ağaç yapısında gezinme
