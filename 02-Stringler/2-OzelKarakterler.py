#? KAÇIŞ (ESCAPE) KARAKTERLERİ
#* \ ile başlayan özel karakterlerdir

print("Merhaba\nDünya")      #* \n → Alt satıra geçer
print("Ad:\tVeysel")         #* \t → Tab boşluğu bırakır
print("Onun adı \"Ali\"")    #* \" ve \' → Aynı tırnak içinde tırnak kullanmayı sağlar
print("C:\\Users\\veysel")   #* \\ → Backslash yazar


#? RAW STRING
#* Başına r yazılan stringlerde \ karakteri özel anlam taşımaz
#* Dosya yollarında ve Regex'te kullanılır

print(r"C:\Users\new_folder")  # \n alt satır olarak algılanmaz


#? ÇOK SATIRLI STRING
#* Üç tırnak ile yazılır, satır sonları korunur

metin = """Birinci satır
İkinci satır"""
print(metin)
