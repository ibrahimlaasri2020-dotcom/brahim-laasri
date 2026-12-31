a=input("Donner une chaîne : ")
s=''
b=inverse = ""
for i in range(len(a)-1,-1,-1):
    inverse = f"{inverse}{a[i]}"
    if a==b:
        s=s+1
print(f"la chaîne inversée est : {inverse}")