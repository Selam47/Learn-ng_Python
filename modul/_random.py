import random

# result=dir(random)

# result=int(random.uniform(2,5))
# names=["Selam","Deniz","Furkan"]

# result=names[random.randint(0,len(names))]


liste=list(range(10))

random.shuffle(liste)
result=liste

print(result)