# Analyse de texte
texte = input("Entre un mot ou une phrase : ")

# Les chaînes sont immuables : ces opérations créent de nouvelles chaînes
majuscules = texte.upper()
minuscules = texte.lower()
inverse = texte[::-1]

print(f"Original   : {texte}")
print(f"Longueur   : {len(texte)}")
print(f"Majuscules : {majuscules}")
print(f"Minuscules : {minuscules}")
print(f"Inversé    : {inverse}")

# Palindrome : on ignore la casse, les espaces et la ponctuation
nettoye = "".join(c for c in minuscules if c.isalnum())
if nettoye and nettoye == nettoye[::-1]:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")
