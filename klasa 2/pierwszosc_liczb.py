#Pierwszość liczb:
#Algorytm łopatologiczny
def czy_pierwsza(n):
    dzielniki = 0
    #Zliczamy dzielniki liczby n:
    for i in range(1, n+1):
        if n % i == 0: #czy liczba jest podzielna przez i
            dzielniki += 1
    #jeśli są dokładnie dwa dzielniki to liczba n jest pierwsza
    if dzielniki == 2:
        return True
    else:
        return False

print(czy_pierwsza(3))


def czy_pierwsza2(n):
    if n == 1:
        return False
    else:
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                return False
        return True


def rozklad(n):
    wynik = []
    d = 2
    while n > 1:
        while n % d == 0:
            n = n // d
            wynik.append(d)
        d += 1
    return wynik

print(rozklad(1001))