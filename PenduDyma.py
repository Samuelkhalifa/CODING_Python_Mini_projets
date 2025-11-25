import random

print("---------------")
print("Le Jeu Du Pendu")
print("---------------")


words_list = ["japon", "tokyo", "osaka", "nara", "hiroshima", "nagazaki", "shibuya"]

secret_word = random.choice(words_list)
guess_word = "_" * len(secret_word)

game = {
    "secret_word" : secret_word,
    "guess_word" : guess_word,
    "life_points" : 9 
}

while True :

    current_letter = input("Entrez une lettre > ")

    if current_letter in game["secret_word"] and current_letter not in game["guess_word"]:
        guess_word_list = list(game["guess_word"])
        for index, i in enumerate(game["secret_word"]):
            if current_letter == i:
                guess_word_list[index] = current_letter
        game["guess_word"] = "".join(guess_word_list)
    elif current_letter not in game["secret_word"]:
        game["life_points"] -= 1

    print(game["guess_word"])
    print(f"Il vous reste {game['life_points']} vie(s)")

    if game["guess_word"] == game["secret_word"] and game["life_points"] > 0:
        print("Vous avez gagné !")
        break
    elif game["guess_word"] != game["secret_word"] and game["life_points"] == 0:
        print("Vous avez perdu ...")
        break