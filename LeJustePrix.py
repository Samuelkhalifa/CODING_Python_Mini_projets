import random

secret_number = random.choice(list(range(1, 11)))
life_points = 10


def available_input():
    while True:
        try:
            input_player = int(input())
            return input_player
        except ValueError:
            print("Entrez un nombre")

while True:
    print("Devinez le juste prix, entre 1 et 10")
    input_player = available_input()
    if input_player == secret_number:
        print("Gagné !")
        print(f"Vos points sont de { life_points }")
        break
    else:
        print("Mauvaise réponse")
        life_points -= 2.5
        if life_points > 0:
            print(f"Il vous reste { life_points }")
            if input_player < secret_number:
                print("C'est PLUS !")
            else:
                print("C'est MOINS")
        elif life_points == 0:
            print("La partie est terminée, vous avez perdu ...")
            break
