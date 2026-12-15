from zad1 import liczba

lista = [3, 7, 8, 1, 9]
krotka = (3, 7, 8, 1, 9)
napis = 'matematyka'

'''lista2 = [(1, 2), (4, 5), (1, 2)]
print(set(lista2))'''

lista[3] = 9  # Lista jest mutowalna
# krotka[3] = 9 #Krotka jest niemutowalna
# napis[3] = 'm'

# Zadanie 2.2.
liczba = 5
print(id(liczba))
liczba = 10
print(id(liczba))

# Zadanie 2.3.
krotka2 = (3, 11, 9, [6, 7, 1])
print(id(krotka2))
krotka2[3].append(27)
print(id(krotka2))
