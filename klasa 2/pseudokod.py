#Pseudokod:
#Zad 1.1
x, y = 7, 9
z = 0
while y >= 1:
    if y % 2 == 1:
        z = z + x
    x = x + x
    y = y // 2

print(z)

#Zad 1.2
n = 28
p = 1
q = n

while p < q:
    s = (p+q) // 2
    if s*s*s < n:
        p = s +1
    else:
        q = s


#Zad 1.3
def ostatnia(x):
    return x % 10

def skróć(x):
    return x // 10

def dopisz(x):
    return x * 10

def f(a, b):
    if b == 0:
        return 0
    k = ostatnia(b)
    w = f(a, skróć(b))
    w = dopisz(w)
    while k > 0:
        w = w + a
        k = k - 1
    return w

print(f(4, 125))


#ZAD DOM

#Zad 1.2
n = 87654321012345678
b = 1
c = 0

while n > 0:
    a = n % 10
    n = n // 10
    if a % 2 == 0:
        c = c + b * (a // 2)
    else:
        c = c + b
    b = b * 10
print(c)

#n | c
#33658 | 11314
#542102 | 101101
#87654321012345678 | 41312111011121314

#Zad 1.4
T = '-defragmentacja'
n = len(T) - 1
S = [''] * (n + 1)
k = 3

a = n // k
c = n - a
for i in range(1, n + 1):
    if i % k == 0:
        b = i // k
        S[n - a + b] = T[i]
    else:
        S[c] = T[i]
        c = c - 1
print(''.join(S))


"""#Zad 1.4 nwm nie kumam
n = 14
T = [n]

a = n // k
c = n - a
for i in range(n):
    if i % k == 0:
        b = i // k
        #S[n - a + b] = T[i]
    else:
        #S[c] = T[i]
        c = c - 1"""


#Zad 1.5
A = [0, 1, 2, 5, 10]
n = len(A) - 1
s = 14
B = [False] * (s + 1)

def Tura(k):
    for i in range(s, A[k] - 1, -1):
        if B[i - A[k]] == True and B[i] == False:
            B[i] = True

B[0] = True
for k in range(1, n + 1):
    Tura(k)
print(B[s])
print(B)