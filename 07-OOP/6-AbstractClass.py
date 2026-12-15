#? ABSTRACT CLASS (Soyut Sınıf)
#* Nesne üretmek için değil, alt sınıflara ŞABLON olmak için kullanılır
#* @abstractmethod ile işaretlenen metotlar alt sınıflarda yazılmak ZORUNDADIR
#* Abstract class'tan doğrudan nesne oluşturulamaz → Sekil() hata verir
#* abc modülündeki ABC sınıfından miras alınarak oluşturulur

from abc import ABC, abstractmethod


class Sekil(ABC):
    @abstractmethod
    def alan(self):
        pass

    @abstractmethod
    def cevre(self):
        pass


class Dikdortgen(Sekil):
    def __init__(self, en, boy):
        self.en = en
        self.boy = boy

    def alan(self):
        return self.en * self.boy

    def cevre(self):
        return 2 * (self.en + self.boy)


class Daire(Sekil):
    def __init__(self, yaricap):
        self.yaricap = yaricap

    def alan(self):
        return round(3.14 * self.yaricap ** 2, 2)

    def cevre(self):
        return round(2 * 3.14 * self.yaricap, 2)


for sekil in [Dikdortgen(4, 7), Daire(3)]:
    print(f"{type(sekil).__name__} → alan: {sekil.alan()}, çevre: {sekil.cevre()}")


#! Abstract metotlardan biri yazılmazsa o sınıftan nesne oluşturulamaz

class Ucgen(Sekil):
    def alan(self):
        return 10
    # cevre() yazılmadı

try:
    u = Ucgen()
except TypeError as hata:
    print("Hata:", hata)
