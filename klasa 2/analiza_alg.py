#Analiza algorytmów
#Zad. 4
ile = 0
def Algo(n):
    global ile
    if n<= 2:
        return 1
    else:
        p = 1
        k = n
        while k - p > 1:
            ile += 1
            s = (p + k) // 2
            if s * s <= n:
                p = s
            else:
                k = s
        return p

n = 63
print(Algo(n))


#Zad 4.2
print(ile)

#Zad 2
zmiana_p, zmiana_k = 0, 0
T = [0, 3, 5, 7, 8, 90, 13, 33, 37, 40, 43]
n = len(T) - 1
ile_w = 0
def F(T, x):
    global zmiana_p, zmiana_k, ile_w
    p = 1
    k = n
    while p <= k:
        ile_w += 1
        s = (p + k) // 2
        if T[s] == x:
            return True
        else:
            if T[s] < x:
                p = s + 1
                zmiana_p += 1
            else:
                k = s - 1
                zmiana_k += 1
    return False


print(F(T, 43))
print(zmiana_p)
print(zmiana_k)

#A. True
#B. dla x = 7, p zmieni się 0 razy, a k zmieni się 1 raz
# dla x = 43, p zmieni się 2 razy, a k zmieni się 0 razy
#C. s najpierw będzie 5, później 2

#Zad. 2.2
#T = list(range(101))
T = [x for x in range(0, 101)]
print(T)
x = 101
n = len(T) - 1
ile_w = 0
F(T, x)
print(ile_w)

#Zad. 2.3 - wynik będzie False

#Zad. 3
n = 10
P = [0] * (n + 1)
S = [0] * (n + 1)
for i in range(1, n +1):
    P[i] = 1
    S[i] = 0
for j in range(2, n + 1):
    if P[j] == 1:
        i = j * j
        while i <= n:
            P[i] = 0
            i = i + j
    S[j] = S[j - 1] + P[j]

print(P[1:])
print(S[1:])