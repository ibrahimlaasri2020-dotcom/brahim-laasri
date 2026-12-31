patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
fusion = patient_A + patient_B
print("Fusion :", fusion)
print("Moyenne :", round(sum(fusion) / len(fusion), 2))
print("Maximum :", max(fusion))
print("Minimum :", min(fusion))
print("Supérieures à 37.5 :", [m for m in fusion if m > 37.5])
triee = sorted(fusion)
print("Liste triée :", triee)


