# #def sorter(entry):
# a = "rock", "paper"
# b = "paper", "scissors"
# c = "scissors", "rock"

# entry = input("Enter value: ")

# if entry == a + b:
#     return f"{a} + {b}")
# else:
#      return "Unavailable")

# return (a + b)

#     #match 




def game(player_1, player_2):
    
    archive = ["rock", "paper", "scissors"]

    player_1 = input("Enter value: ")
    player_2 = input("Enter value: ")

    if player_1 == archive[0] and player_2 == archive[1]:
        return "Player 2 wins !"
    elif player_1 == archive[1] and player_2 == archive[2]:
        return "Player 2 wins !"
    elif player_1 == archive[2] and player_2 == archive[1]:
        return "Player 1 wins !"
    elif player_1 == archive[0] and player_2 == archive[2]:
        return "Player 1 wins !"
    elif player_1 == archive[2] and player_2 == archive[0]:
        return "Player 2 wins !"
    elif player_1 == archive[1] and player_2 == archive[0]:
        return "Player 1 wins !"
    elif player_1 == player_2:
        return "Draw"
    else:
        return "Unavailable"