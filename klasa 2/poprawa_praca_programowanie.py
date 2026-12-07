#zad. 8
'''glosy = []
glos = 'xd'
while glos != '':
    glos = input('Vote: ')
    if glos != '':
        glosy.append(glos)

for i in set(glosy):
    print(f'{i}: {glosy.count(i)}')'''

#sposób 2
'''slownik = {}
glos = 'xd'
while glos != '':
    glos = input('Vote: ')
    if glos != '':
        if glos in slownik:
            slownik[glos] += 1
        else:
            slownik[glos] = 1
print(slownik)

for g in slownik:
    print(f'{g}: {slownik[g]}')'''


#zad.
#sposób 1
lista2d = [[14, 6, 3,], [20, 4, 7], [11, 9, 5]]

wynik = []

"""for i in range(len(lista2d[0])):
    a = 0
    for j in range(len(lista2d)):
        a += lista2d[j][i]
    wynik.append(a)
print(wynik)
"""

#sposób 2
for i in range(len(lista2d[0])):
    a = 0
    for j in lista2d:
        a += j[i]
    wynik.append(a)
print(wynik)


#zad. 5
def report(points, maximum):
    wynik = points * 100 // maximum
    print(f" {points} / {maximum} points ({wynik}%)")
    if wynik >= 50:
        print("pass")
    else:
        print("Try again")

report(45, 60)


#zad. 4
"""tekst = ''
suma = 0

liczba = input('Price: ')
tekst = tekst + liczba
suma += int(liczba)

while liczba != '0':
    liczba = input('Price: ')
    if liczba != '0':
        tekst = tekst + " + " + liczba
        suma += int(liczba)

tekst = tekst + ' = ' + str(suma)
print(tekst)"""

liczby = []
liczba = input('Price: ')
liczby.append(liczba)

while liczba != '0':
    liczba = input('Price: ')
    if liczba != '0':
        liczby.append(liczba)

wyrazenie = ' + '.join(liczby)
suma = sum([int(l) for l in liczby])
print(f"{wyrazenie} = {suma}")