

n = int(input("Entrer un nombre entier positif : "))

somme = 0
for d in range(1, n):         
    if n % d == 0:             
        somme = somme + d

if somme == n and n > 1:
    print(n, "est un nombre parfait")
else:
    print(n, "n'est pas un nombre parfait")




N = int(input("Entrer N : "))

print("Nombres parfaits entre 1 et", N, ":")
for nombre in range(1, N + 1):        
    somme = 0
    for d in range(1, nombre):          
        if nombre % d == 0:
            somme = somme + d
    if somme == nombre and nombre > 1:
        print(nombre)