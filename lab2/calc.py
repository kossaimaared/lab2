# Mini-calculatrice
try:
    a = float(input("Premier nombre : "))
    b = float(input("Deuxième nombre : "))
except ValueError:
    print("Erreur : il faut saisir des nombres.")
else:
    op = input("Opération (+, -, *, /) : ").strip()
    resultat = None

    if op == "+":
        resultat = a + b
    elif op == "-":
        resultat = a - b
    elif op == "*":
        resultat = a * b
    elif op == "/":
        if b == 0:
            print("Erreur : division par zéro.")
        else:
            resultat = a / b
    else:
        print("Erreur : opérateur invalide.")

    if resultat is not None:
        print(f"{a} {op} {b} = {resultat}")
