# import random

# result=random.randint(0,6)

# hak=input("Kaç hak kullanmak istersiniz: ")

# sayac=0
# while hak>0:
#     hak-=1
#     sayac+=1
#     puan=(hak*20)+20
#     tahmin=int(input("Tahmininiz: "))

#     if result == tahmin: 
#         print(f"Tebrikler {sayac} denemede bildiniz!!!. Aldıgınız puan: {puan} ")
#         break

#     elif  result>tahmin:
#         print("Yukarı")
#     elif result<tahmin:
#         print("Aşagı")
    
#     if hak==0:
#         print(f"Hakkınız doldu. Bilemediniz. Random sayi: {result}")


#Asal sayi UYGULAMASI

sayi = int(input("Sayınız: "))

if sayi == 1:
    print("1 asal değildir.")
else:
    for j in range(2, sayi):
        if sayi % j == 0:
            print(f"{sayi} asal değildir.")
            break
    else:
        print(f"{sayi} asaldır.")

