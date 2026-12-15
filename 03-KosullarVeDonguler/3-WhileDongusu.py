#? WHILE DÖNGÜSÜ
#* Koşul doğru olduğu sürece çalışır
#* Kaç kez döneceği belli olmayan durumlarda kullanılır
#! Koşulu değiştiren bir işlem yazılmazsa döngü sonsuza kadar çalışır

# başlangıç_değeri
# while şart:
#     işlemler
#     değişim_miktarı

i = 1
while i <= 5:
    print(i, end=" ")
    i += 1
print()


#? break / continue

i = 0
while i < 7:
    i += 1
    if i == 3:
        continue  # 3 yazdırılmaz, döngünün başına döner
    if i == 6:
        break     # 6'ya gelince döngü biter
    print(i, end=" ")  # 1 2 4 5
print()


#? while True
#* Sonsuz döngü kurulur, istenen durumda break ile çıkılır
#* Kullanıcıdan doğru değer alınana kadar tekrar sormak için sık kullanılır

# while True:
#     isim = input("İsminizi giriniz: ")
#     if isim != "":
#         break
#     print("İsim boş olamaz!")
#
# print(f"Merhaba {isim}")
