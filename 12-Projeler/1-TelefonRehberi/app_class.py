#? TELEFON REHBERİ - Sınıf
#* Kişiler Dosyalar/phonebook.txt dosyasında "ad,soyad,telefon" şeklinde satır satır tutulur

import os


class PhoneBook:
    FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Dosyalar", "phonebook.txt")

    def __init__(self):
        #* Dosya yoksa boş olarak oluşturulur
        if not os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "w", encoding="utf-8"):
                pass

    def add_contact(self, firstname, lastname, phone):
        with open(self.FILE_NAME, "a", encoding="utf-8") as f:
            f.write(f"{firstname},{lastname},{phone}\n")
        print(f"{firstname} {lastname} telefon rehberine eklendi")

    def list_contacts(self):
        with open(self.FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()

        if not lines:
            print("Telefon rehberi boş")
            return

        print("\nTelefon rehberi:")
        for line in lines:
            firstname, lastname, phone = line.strip().split(",")
            print(f"{firstname} {lastname} - {phone}")

    def delete_contact(self, name):
        with open(self.FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()

        contact_found = False

        #* Silinecek kişi hariç tüm satırlar dosyaya yeniden yazılır
        with open(self.FILE_NAME, "w", encoding="utf-8") as f:
            for line in lines:
                firstname = line.split(",")[0]
                if firstname.lower() != name.lower():
                    f.write(line)
                else:
                    contact_found = True

        if contact_found:
            print(f"{name} telefon rehberinden silindi")
        else:
            print(f"{name} telefon rehberinde bulunamadı")
