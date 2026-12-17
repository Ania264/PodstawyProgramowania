#Zadanie 5.1
def generator_liczb():
    liczba = 1
    while liczba < 100:
        yield liczba
        liczba += 2

gen1 = generator = generator_liczb()
"""print(next(gen1))
print(next(gen1))
print(next(gen1))
print(next(gen1))"""

for x in gen1:
    print(x)

#Zadanie 5.3
def liczby_pierwsze():
    lista = []
    liczba = 2
    while True:
        czy_pierwsza = True
        for p in lista:
            if liczba % p == 0:
                czy_pierwsza = False
        if czy_pierwsza == True:
            lista.append(liczba)
            yield liczba
        liczba += 1


gen2 = liczby_pierwsze()
print(next(gen2))
print(next(gen2))
