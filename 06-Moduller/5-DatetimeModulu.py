#? DATETIME MODÜLÜ
#* Tarih, saat ve tarihler arası fark işlemlerini yapar

from datetime import date, datetime, time, timedelta
import time as time_modulu


#? ŞU ANKİ TARİH VE SAAT

simdi = datetime.now()

print(simdi)              #* Yerel tarih ve saat
print(simdi.date())       #* Sadece tarih
print(simdi.time())       #* Sadece saat
print(date.today())       #* Bugünün tarihi

print(simdi.year, simdi.month, simdi.day)
print(simdi.hour, simdi.minute, simdi.second)
print(simdi.weekday())    #* Haftanın günü: Pazartesi 0, Pazar 6


#? TARİH OLUŞTURMA

tarih = date(2026, 8, 11)
saat = time(21, 58)
tarih_saat = datetime(2026, 8, 11, 21, 58)

print(tarih, saat, tarih_saat)


#? strftime() → TARİHİ METNE ÇEVİRME
#* %d gün, %m ay, %Y yıl, %H saat, %M dakika, %S saniye
#* %A gün adı, %B ay adı (İngilizce)

print(simdi.strftime("%d/%m/%Y"))   # 16/12/2026
print(simdi.strftime("%H:%M:%S"))   # 14:05:30
print(simdi.strftime("%d %B %Y, %A"))


#? strptime() → METNİ TARİHE ÇEVİRME
#* Metin hangi formatta yazıldıysa aynı format verilmelidir

metin = "11/08/2026 21:42"
cevrilen = datetime.strptime(metin, "%d/%m/%Y %H:%M")
print(cevrilen, type(cevrilen))


#? timedelta → TARİHE GÜN / SAAT EKLEME - ÇIKARMA

print(simdi + timedelta(days=7))          #* 7 gün sonrası
print(simdi - timedelta(hours=5))         #* 5 saat öncesi


#? İKİ TARİH ARASINDAKİ FARK
#* İki tarih çıkarılırsa timedelta döner

dogum = date(2007, 5, 19)
fark = date.today() - dogum

print(fark.days, "gün")
print(fark.days // 365, "yaşında (yaklaşık)")


#? replace() → TARİHİN BİR KISMINI DEĞİŞTİRME
print(simdi.replace(hour=7, minute=0))


#? TIMESTAMP
#* 1 Ocak 1970'ten beri geçen saniye sayısıdır, sistemlerde tarih saklamak için kullanılır

ts = simdi.timestamp()
print(ts)
print(datetime.fromtimestamp(ts))


#? SÜRE ÖLÇME (time modülü)
#* time.perf_counter() → Kodun ne kadar sürdüğünü ölçmek için kullanılır
#* time.sleep(saniye)  → Programı belirtilen süre bekletir

baslangic = time_modulu.perf_counter()
time_modulu.sleep(0.5)
print(f"Geçen süre: {time_modulu.perf_counter() - baslangic:.2f} saniye")
