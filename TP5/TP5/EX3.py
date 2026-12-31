phrase = input("Saisir une phrase sur le domaine biomédical : ")
print("Majuscules :", phrase.upper())
print("Minuscules :", phrase.lower())
print("Nombre de caractères :", len(phrase))
mots = phrase.split()
print("Nombre de mots :", len(mots))
voyelles = 0
for c in phrase.lower():
    if c in "aeiouy":
        voyelles = voyelles + 1
print("Nombre de voyelles :", voyelles)
print("Mots :")
for mot in mots:
    print("-", mot)
plus_long = ""
for mot in mots:
    if len(mot) > len(plus_long):
        plus_long = mot
print("Mot le plus long :", plus_long)