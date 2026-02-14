# def greeting(name):
    
#     print('Hello',name)

# sayHello=greeting


# del sayHello
# print(greeting)

###########################################################

# def outer(num1):
#     print("DENEME")
#     def inner(num1):    
#         print("inner")
#         return num1 + 1
#     num2= inner(num1)
#     print(num1,num2)

# outer(10)

def fact(number):

    if not (isinstance(number,int)):
        raise TypeError("Number must be an integer")
    
    if not (number>=0):
        raise ValueError("Number must be an ZERO OR POSİTİVE")


    def inner(number):
        if number <= 1:
        
          return 1
        return number * inner(number - 1) 
    
    return inner(number)
try:

    print(fact(9))

except Exception as ex:
    print(ex)

# BAŞTAN KENDİN YAP !!