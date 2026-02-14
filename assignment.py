import datetime

tarih=input("Aracınız hangi tarihte trafige çıktı?: ")
tarih=tarih.split(".")

trafigecikis=datetime.datetime(int(tarih[0]),int(tarih[1]),int(tarih[2]))

simdi=datetime.datetime.now()
fark=simdi-trafigecikis

days=fark.days

print(days)

if(days < 365):

    print("1. bakım aralığı")
elif(365<days<720):
    print("2. bakım aralığı")
elif(720<days<365*3):
    print("3. bakım aralığı")

elif (days>365*3):
    print("88. BAKIM ARALIGI")    
