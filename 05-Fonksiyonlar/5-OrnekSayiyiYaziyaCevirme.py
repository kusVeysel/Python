#? ÖRNEK: 4 basamaklı bir sayıyı yazıya çevirme
#* Basamaklar // (tam bölme) ve % (mod) ile ayrılır

def sayiyi_yaziya_cevir(sayi):
    birler = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
    onlar = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]

    if not (1000 <= sayi <= 9999):
        return "4 basamaklı sayı giriniz!"

    birler_basamagi = sayi % 10
    onlar_basamagi = (sayi // 10) % 10
    yuzler_basamagi = (sayi // 100) % 10
    binler_basamagi = sayi // 1000

    sonuc = ""

    #* "bir bin" / "bir yüz" denmediği için 1 ise sadece "bin" / "yüz" yazılır
    if binler_basamagi > 1:
        sonuc += f"{birler[binler_basamagi]} "
    sonuc += "bin "

    if yuzler_basamagi > 0:
        if yuzler_basamagi > 1:
            sonuc += f"{birler[yuzler_basamagi]} "
        sonuc += "yüz "

    sonuc += f"{onlar[onlar_basamagi]} {birler[birler_basamagi]}"

    return " ".join(sonuc.split())  #* Fazla boşlukları temizler


for sayi in [1000, 1907, 2026, 9999, 150]:
    print(sayi, "→", sayiyi_yaziya_cevir(sayi))
