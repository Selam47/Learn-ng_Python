# #class
# class Person:

#     #class attributes
#     addres="no information"
#     #constructor(yapıcı metod)

#     def __init__(self,name,age):

#         #object attributes
#         self.name=name
#         self.age=age
#         print("İnit denemesi")
    
# #object (instance)

# p1=Person(name="Selam",age=20)

# print(f"Mühendis {p1.name} {p1.age} yasındadır,address: {p1.addres}")

###################################################################

class math:
    pi=3.14

    def __init__(self,  yaricap=1):
        self.yaricap=yaricap
    
    def cevreHesapla(self):
        return 2*self.pi*self.yaricap
    
    def alanHesapla(self):
        return self.pi*(self.yaricap**2)
    

c1=math()
c2=math(5)

print(f"ALAN c1 {c1.alanHesapla()}, ÇEVRE c1 {c1.cevreHesapla()}")
print(f"ALAN c2 {c2.alanHesapla()}, ÇEVRE c2 {c2.cevreHesapla()}")

    



