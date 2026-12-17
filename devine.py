"""Devine le nombre : un petit jeu en ligne de commande."""
import random


def jouer(minimum=1, maximum=100):
    secret = random.randint(minimum, maximum)
    essais = 0
    print(f"J'ai choisi un nombre entre {minimum} et {maximum}. À toi de le deviner !")
    while True:
        reponse = input("Ton nombre : ").strip()
        if not reponse.lstrip("-").isdigit():
            print("Ce n'est pas un nombre entier, réessaie.")
            continue
        essais += 1
        nombre = int(reponse)
        if nombre < secret:
            print("C'est plus !")
        elif nombre > secret:
            print("C'est moins !")
        else:
            print(f"Bravo, trouvé en {essais} essai{'s' if essais > 1 else ''} !")
            return essais


if __name__ == "__main__":
    jouer()
    input("Appuie sur Entrée pour quitter...")
