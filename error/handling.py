while True:

    try:

     x=int(input("X: "))
     y=int(input("Y: "))
     print(x/y)

    except ZeroDivisionError:
     print("Y için 0 girilemez")


    except ValueError:
     print("Bir harf alamaz ")

    else :
     break