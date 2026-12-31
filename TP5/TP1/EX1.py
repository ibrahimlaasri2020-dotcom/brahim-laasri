T=[36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(T)
print(T[0], T[-1])
print(T[2])
T.append(37.2)
print(T)
T.insert(1, 37.0)
print(T)
T.pop(3)
print(T)
print(len(T))
Z=sum(T)/len(T)
print(Z)
print(max(T))
print(min(T))
for i in range(len(T)):
    if T[i] > 37.5:
        print(T[i])