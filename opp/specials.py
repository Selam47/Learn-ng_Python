myList=["mazda","bmw","lexus"]

print(len(myList))

class Movie():
    def __init__(self,title,director,duration):
        self.title=title
        self.director=director
        self.duration=duration
        print("Obje oluşturuldu")

    def __str__(self):
        return f"{self.title}by  {self.director} time {self.duration}"
    def __len__(self):
        return self.duration 
    
    def __del__(self):
        print("Movie silindi")
 
m=Movie("film adı","yapımcı","süre")

print(str(m))
