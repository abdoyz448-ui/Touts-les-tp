patient_a = [36.8, 37.2, 37.0, 36.9]
patient_b = [37.1, 38.0, 37.5, 37.3]

moyenne_a = sum(patient_a) / len(patient_a)
moyenne_b = sum(patient_b) / len(patient_b)

print(f"la moyenne de temperature du patient A est : {moyenne_a:.2f}")
print(f"la moyenne de temperature du patient B est : {moyenne_b:.2f}")
print(
    f"la temperature maximale du patient A est : {max(patient_a)} "
    f"et la temperature minimale du patient A est : {min(patient_a)}"
)
print(
    f"la temperature maximale du patient B est : {max(patient_b)} "
    f"et la temperature minimale du patient B est : {min(patient_b)}"
)

temperatures = patient_a + patient_b
print("les temperatures superieures ou egales a 37.5 sont :")
for temperature in temperatures:
    if temperature >= 37.5:
        print(temperature)

print(f"les temperatures du patient A triees sont : {sorted(patient_a)}")
print(f"les temperatures du patient B triees sont : {sorted(patient_b)}")
