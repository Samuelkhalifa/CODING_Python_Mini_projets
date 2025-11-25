import random

hand_signs = ["Pierre", "Feuille", "Ciseaux"]

def player1_action():
    player1_hand_sign = input("Choissez un signe :  ")
    print(f"Player 1 : { player1_hand_sign }")
    return player1_hand_sign

def player2_action():
    player2_hand_sign = random.choice(hand_signs)
    print(f"Player 2 : { player2_hand_sign }")
    return player2_hand_sign

def check_results(player1_hand_sign, player2_hand_sign):
    if player1_hand_sign == "Pierre" and player2_hand_sign == "Ciseaux" or \
       player1_hand_sign == "Ciseaux" and player2_hand_sign == "Feuille" or \
       player1_hand_sign == "Feuille" and player2_hand_sign == "Feuille":
        print("Vous avez gagné")
    elif player1_hand_sign == "Pierre" and player2_hand_sign == "Pierre" or \
       player1_hand_sign == "Ciseaux" and player2_hand_sign == "Ciseaux" or \
       player1_hand_sign == "Feuille" and player2_hand_sign == "Feuille":
        print("Egalité")
    else :
        print("Vous avez perdu...")
    
def start_game():
    player1_hand_sign = player1_action()
    player2_hand_sign = player2_action()
    check_results(player1_hand_sign, player2_hand_sign)
    

start_game()