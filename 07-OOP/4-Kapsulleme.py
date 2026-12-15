#? ENCAPSULATION (Kapsülleme)
#* Sınıfın verilerini dışarıdan doğrudan erişime / değiştirmeye karşı korumaktır
#* Veriye sadece sınıfın izin verdiği metotlarla erişilir

#* Public      → isim     : Her yerden erişilebilir
#* Protected   → _isim    : Sadece sınıf içinden ve alt sınıflardan kullanılmalıdır
#*                           (Gerçek bir engel yoktur, "dışarıdan kullanma" anlamına gelen bir isimlendirme kuralıdır)
#* Private     → __isim   : Dışarıdan doğrudan erişilemez (Python ismi _SinifAdi__isim olarak değiştirir: name mangling)
#! Python'da Java/C#'taki gibi kesin erişim engeli yoktur, bu kurallar geliştiriciler arası bir anlaşmadır


#? PROTECTED

class Hayvan:
    def __init__(self, ad, tur):
        self.ad = ad        #* public
        self._tur = tur     #* protected

    def _ses(self):         #* protected metot
        return "Hayvan sesi"

class Kopek(Hayvan):
    def __init__(self, ad, cins):
        super().__init__(ad, "Köpek")
        self.cins = cins

    def bilgi(self):
        return f"{self.ad}, {self.cins}, {self._tur}, {self._ses()}"  #* alt sınıftan erişim doğru kullanım


kopek = Kopek("Kurt", "Golden Retriever")
print(kopek.bilgi())
print(kopek._tur)  #* Erişilebilir ama yanlış kullanım


#? PRIVATE
print("------------------------------------------")

class BankaHesabi:
    def __init__(self, hesap_no, bakiye):
        self.hesap_no = hesap_no   #* public
        self.__bakiye = bakiye     #* private → dışarıdan değiştirilemesin

    def para_yatir(self, miktar):
        if miktar <= 0:
            return "Geçersiz miktar!"
        self.__bakiye += miktar
        return f"Yatırılan: {miktar} TL"

    def para_cek(self, miktar):
        if miktar > self.__bakiye:
            return "Yetersiz bakiye!"
        self.__bakiye -= miktar
        return f"Çekilen: {miktar} TL"

    def bakiye_goster(self):
        return f"Bakiye: {self.__bakiye} TL"


hesap = BankaHesabi("12345678", 2000)

print(hesap.para_yatir(700))
print(hesap.para_cek(5000))
print(hesap.bakiye_goster())   #* Private veriye public metot üzerinden kontrollü erişim

# print(hesap.__bakiye)        #* AttributeError → doğrudan erişilemez
# hesap.__bakiye = 1000000     #* Gerçek bakiyeyi DEĞİŞTİRMEZ, nesneye yeni bir özellik ekler
