phrase=input("tapez une phrase :")
v="aeiouy"
nv=0
for c in phrase :
    if c.lower() in v :
        nv=nv+1
print("number of vowels :",nv)
      