print()
print("===== Recherche de motif =====")
texte = input("Chaîne principale : ")
motif = input("Motif à chercher  : ")
texte = texte.upper()
motif = motif.upper()

trouve = False
position = -1

for i in range(len(texte) - len(motif) + 1):
    j = 0
    while j < len(motif) and texte[i + j] == motif[j]:
        j = j + 1
    if j == len(motif):         
        trouve = True
        position = i
        break                   
if trouve:
    print("Motif trouvé à l'indice", position, "(position", position + 1, "en comptant à partir de 1)")
else:
    print("Motif non trouvé")
