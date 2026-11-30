j = {0:"dimanche",1:"lundi",2:"mardi",3:"mercrudy",4:"jeudi",5:"vendredi",6:"samedi"}
try:
    a = int(input("donner index: "))
    print(j[a])
except KeyError:
    print("mal valeur")
