# Étape 1 : créer des variables
entier = 42              # int
flottant = 3.14          # float
texte = "Python"         # str
vrai_ou_faux = True      # bool

# Étape 2 : vérifier les types
print(entier, "→", type(entier))
print(flottant, "→", type(flottant))
print(texte, "→", type(texte))
print(vrai_ou_faux, "→", type(vrai_ou_faux))

# Étape 3 : convertir une saisie
age_str = input("Quel âge as-tu ? ")
print("Tu as saisi :", age_str, "→", type(age_str))
try:
    age = int(age_str)
    print("Après conversion :", age, "→", type(age))
    print(f"Dans 5 ans tu auras {age + 5} ans.")
except ValueError:
    print("Saisie invalide, merci d'entrer un entier.")

# Étape 4 : réaffectation
nombre = 10
print(nombre, id(nombre))
nombre = 10 + 5          # le nom pointe vers un autre objet
print(nombre, id(nombre))

liste = [1, 2, 3]
print(liste, id(liste))
liste.append(4)          # même objet, contenu modifié
print(liste, id(liste))

# Pour aller plus loin
print(float("7.5"))
print(bool("False"))     # True : toute chaîne non vide est vraie
print(str(1234))
print(isinstance(entier, int))
