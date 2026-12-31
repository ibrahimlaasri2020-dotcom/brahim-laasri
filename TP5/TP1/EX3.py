print("="*60)    

 
eq=["ECG", "IRM", "Scanner", "Echographe", "Moniteur multiparamétrique"]
#1
print(eq)
#2
eq.append("Défibrillateur")
print(eq)
#3
eq.remove("Scanner")
print(eq)
#4
e.index("ECG")
if "ECG" in eq:
	print(True)
else:
	print(False)

#5
for i in range(len(eq)):
	if len(eq[i]) > 8:
		print(eq[i])

#6
print(len(eq))
#7
eq2=eq.copy()
print(eq)
#8
print(eq)
print(eq2)