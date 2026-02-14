# x= 10

# if x>5 :
#     raise Exception("X 5 den büyük deger alamaz")

def check_password(psw):

    import re
    if len(psw)<8:
        raise Exception("Parola 7 harften büyük olmalı")

    elif not re.search("[a-z]",psw):
        raise Exception("Parola küçük harf içermeli")
    
    elif not re.search("[A-Z]",psw):
        raise Exception("Parola büyük harf içermeli")   
    
    
password=("1234XY23434a")

try:
    check_password(password)
except Exception as ex:
    print(ex)

else :print("Geçerli parola")

finally :
    print("Validation tamamlandı.")