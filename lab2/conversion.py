# Conversion de températures
print("1. Celsius vers Fahrenheit et Kelvin")
print("2. Fahrenheit vers Celsius et Kelvin")
choix = input("Ton choix (1 ou 2) : ").strip()

if choix not in ("1", "2"):
    print("Choix invalide.")
else:
    try:
        valeur = float(input("Température : "))
    except ValueError:
        print("Saisie invalide, merci d'entrer un nombre.")
    else:
        if choix == "1":
            c = valeur
            f = c * 9 / 5 + 32
        else:
            f = valeur
            c = (f - 32) * 5 / 9
        k = c + 273.15
        print(f"{c:.2f}°C = {f:.2f}°F = {k:.2f}K")
