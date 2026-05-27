# This project is for learning 
# I use ai for debug and advice in the coding
# Please give me some advice what thing should i improve more

# Data
import random
card_value = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10,10] * 4
suits = ["♠️", "♣️", "♥️", "♦️"]
ranks = ['A', '2', '3', '4', '5', 
        '6', '7', '8', '9', '10',
        'J', 'Q', 'K']
deck = []
playerhand = []
player_score = [0]

# shuffle
def deal_card():
    drawn = pair.pop(0)
    playerhand.append(drawn [0] )
    card_number = drawn[1]
    player_score[0] = player_score [0] + card_number 
    print(playerhand ,player_score)

# deck
for suit in suits:
    for rank in ranks:
       deck.append(rank + suit)
pair = list(zip(deck, card_value))
random.shuffle(pair)

# game
while True:

    choice =input("hit/stay ")
    if choice == "hit" or choice == "draw":
        deal_card()
        
    else:
        if player_score[0] == 21 :
                print("you win twin")
        elif player_score[0] > 21:
            print ("you are over", player_score[0] - 21, " you lose twin")
        else:
                print("you are under", 21 - player_score[0], " you lose twin")
        break
