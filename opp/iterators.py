liste = [1,2,3,4,5]

iterator= iter(liste)

while True:
    try:
        elements=next(iterator)
        print(elements)
    except StopIteration:
        break