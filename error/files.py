
# file = open("newfile.txt","w",encoding="utf-8")

# file.write("Selam Kaya")

# file.close()
##########################################################


# try:
#     f = open("newfile.txt","r")
#     print(f)

# except FileNotFoundError:
#     print("Dosya okuma hatası")

# finally:
#     print("Dosya yazıldı")


# fi=open("newfile.txt","r")

# for i in fi:
#     print(i,end="")

# fi.close()


with open("newfile.txt","r+",encoding="utf-8") as file :
    file.write("deneme")

with open("newfile.txt","r+",encoding="utf-8") as file :
    print(file.read())