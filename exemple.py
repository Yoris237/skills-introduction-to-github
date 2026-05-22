# Exemple simple : nettoyage de numéros de téléphone

def nettoyer_telephone(numero):
    """Supprime les espaces, tirets et parenthèses d'un numéro."""
    caracteres_a_supprimer = [" ", "-", "(", ")", "."]
    for c in caracteres_a_supprimer:
        numero = numero.replace(c, "")
    return numero

# Tests
numeros = [
    "06 12 34 56 78",
    "06-12-34-56-78",
    "(06) 12.34.56.78",
    "+33 6 12 34 56 78",
]

for n in numeros:
    print(f"Avant : {n}")
    print(f"Après : {nettoyer_telephone(n)}")
    print()
