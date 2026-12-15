#? NESTED CLASS (İç İçe Sınıf)
#* Bir sınıfın başka bir sınıfın içinde tanımlanmasıdır
#* İç sınıf sadece dış sınıfla birlikte anlam taşıyorsa kullanılır
#* İç sınıfa DisSinif.IcSinif şeklinde erişilir

class Araba:
    def __init__(self, marka, model, beygir, yakit):
        self.marka = marka
        self.model = model
        self.motor = Araba.Motor(beygir, yakit)  #* İç sınıftan nesne oluşturuluyor

    def detay(self):
        print(f"Araba: {self.marka} {self.model}")
        self.motor.goster()  #* İç sınıfın metodu çağrılıyor

    class Motor:
        def __init__(self, beygir, yakit):
            self.beygir = beygir
            self.yakit = yakit

        def goster(self):
            print(f"Motor: {self.beygir} HP, {self.yakit}")


a1 = Araba("BMW", "M3", 500, "Benzin")
a1.detay()

#* İç sınıf dışarıdan da kullanılabilir
motor = Araba.Motor(150, "Dizel")
motor.goster()
