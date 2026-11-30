print()
print("===== un nombre est-il d'Armstrong ? =====")
n = int(input("Entrer un nombre entier positif : "))

nb_chiffres = len(str(n))     
copie = n
somme = 0
while copie > 0:
    chiffre = copie % 10                    
    somme = somme + chiffre ** nb_chiffres  
    copie = copie // 10                     

if somme == n:
    print(n, "est un nombre d'Armstrong")
else:
    print(n, "n'est pas un nombre d'Armstrong")


print()
print("=====  tous les nombres d'Armstrong de 1 à N =====")
N = int(input("Entrer N : "))

print("Nombres d'Armstrong entre 1 et", N, ":")
for nombre in range(1, N + 1):
    nb_chiffres = len(str(nombre))
    copie = nombre
    somme = 0
    while copie > 0:                        
        chiffre = copie % 10
        somme = somme + chiffre ** nb_chiffres
        copie = copie // 10
    if somme == nombre:
        print(nombre)
