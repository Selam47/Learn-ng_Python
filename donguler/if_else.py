
# username= "selamk"
# password=  "123"


# if username=="selamk":
#     if password=="1232":
#      print("Hoşgeldiniz")
#     else :
#        print("Parola Yanlış")
# else:
    # print("USER NAME YANLIŞ")
        # *************************************************************
# # # x=int(input("x : "))
# # # y=int(input("y: "))

# # # if x<y:
# # #     print("y xden büyüktür")
# # # elif x>y:
# # #     print("x y ye eşit")
# # # else :
# # #     print("x büyüktür y")
#       ****************************************************************************************

# name=input("Aday: ")
# age= int(input("Yaşınız: "))
# education=input("Durumunuz: ")

# if (age>18) and(education=="lise" and "üni") :

#     print(f"Sayın {name} Ehliyeti aldınız")
# else:
#     print("Geçemediniz.")


import datetime
tarih = datetime.datetime(2022, 1, 1)
simdi = datetime.datetime.now()

fark = simdi - tarih

yil_farki = fark.days // 365 
dakika_farki = fark.total_seconds() // 60  

print(f"Yıl farkı: {yil_farki}, Dakika farkı: {dakika_farki}")
