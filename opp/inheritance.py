#inheritance (Kalıtım)

#Person => name,lname,age

#Student(Person) alınabilir

class Person():
    def __init__(self,marka,model):
        self.marka=marka
        self.model=model
    
        print("Person created")

    def who_am_i(self):
        print("I am a person")


class Student(Person):
    def __init__(self,marka,model):
        Person.__init__(self,marka,model)
        print("Student Created")

p1=Person("Mazda","6")
s1=Student("BMW","E47")


print(p1.marka,p1.model)
print(s1.marka,s1.model)

p1.who_am_i()
s1.who_am_i()