import random
cards = {
    "ace": 11, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "Jack": 10, "Queen": 10, "King": 10,
}
def random_pick():
    random_number = random.randint(0, len(cards)-1)
    card_keys = list(cards.keys())
    random_card = card_keys[random_number]
    return [random_card, cards[random_card]]
def total_calculator(hand):
    total = 0
    aces = 0
    if len(hand) == 0:
        return 0
    else:
        for card in hand:
            total+=card[1]
            if card[0] == "ace":
                aces += 1
            while total > 21 and aces >= 1:
                total -= 10
                aces -= 1
        return total
def reveal_hand(hand):
    deck = []
    for card in hand:
        deck.append(card[0])
    return " ".join(deck)
player_hand = []
dealer_hand = []
player_hand_reveal = []
dealer_hand_reveal = []
print("Welcome to BlackJack")
game_start = input("To start the game, enter '1'\n")
while not game_start == "1":
    game_start = input("Bad input! Please enter '1' to start the game.\n")
game_continue = True
player_hand.append(random_pick())
player_hand.append(random_pick())
dealer_hand.append(random_pick())
dealer_hand.append(random_pick())
player_total = total_calculator(player_hand)
dealer_total = total_calculator(dealer_hand)
print(f"Dealer's hand: {dealer_hand[0][0]}")
print(f"Your hand: {reveal_hand(player_hand)}")
while game_continue:
    player_total = total_calculator(player_hand)
    if dealer_total < 21 and player_total < 21:
        continue_request = input("Do you want to get a card or pass? type 'y' to get more card or 'n' to pass\n").lower()
        while not continue_request == "y" and not continue_request == "n":
            continue_request = input("Bad input! type 'y' to get more card or 'n' to pass\n").lower()
        if continue_request == "n":
            game_continue = False
            while dealer_total < 17:
                dealer_hand.append(random_pick())
                dealer_total = total_calculator(dealer_hand)
        else:
            player_hand.append(random_pick())
            player_total = total_calculator(player_hand)
        dealer_total = total_calculator(dealer_hand)
        print(f"Your hand: {reveal_hand(player_hand)}")
    else:
        game_continue = False
        while dealer_total < 17 and player_total == 21:
            dealer_hand.append(random_pick())
            dealer_total = total_calculator(dealer_hand)
print(f"Dealers hand: {reveal_hand(dealer_hand)}")
if player_total > 21 or dealer_total > 21:
    if player_total > 21:
        print("Bust! You lose!")
    else:
        print("Dealer's Bust! You win!")
elif player_total == 21 or dealer_total == 21:
    if player_total == 21 and dealer_total == 21:
        print("Tie!")
    elif player_total == 21:
        print("You win!")
    else:
        print("Dealer wins")
else:
    if player_total > dealer_total:
        print("You win!")
    elif player_total == dealer_total:
        print("Tie!")
    else:
        print("Dealer wins!")