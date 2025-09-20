# Blackjack Code

# Build program loop
loop = True
while loop:

    # Import time module
    import time
    import random

    # Define all cards
    cards = ["Ace", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "King", "Queen", "Jack"]
    global player_hand
    global dealer_hand
    player_hand = 0
    dealer_hand = 0

    # Helper Functions
    def choose_card(hit, operator):
        card_name = (cards[hit - 1])

        # Properly assign card value
        if card_name == "Ace":
            hit = 1
        elif ((card_name == "King") or (card_name == "Queen") or (card_name == "Jack")):
            hit = 10
        print(f"{operator} pulled {card_name}!")
        return hit

    def review_move(hit):
        # Find player_hand
        global player_hand
        # See if the hand is equal to 21
        if player_hand == 21:
            print("You win, congratulations!")
            main()
        # See if the hand is greater than 21
        elif player_hand > 21:
            print("Bust! You went over 21! Better luck next time!")
            main()
        # If the player already has a hand of 10, and if they pull an ace, make them win
        elif player_hand == 10 and hit == 1:
            print("Ace becomes 11 to win the game.")
            print("You win, congratulations!")
            main()
        # If nothing note-worthy happens, continue the game
        else:
            player_turn()

    def review_dealer_move(hit):
        time.sleep(1)
        # Find dealer_hand
        global dealer_hand
        # See if the hand is equal to 21
        if dealer_hand == 21:
            print("Dealer wins, better luck nex time!")
            main()
        # See if the hand is greater than 21
        elif dealer_hand > 21:
            print("Dealer busts! You win!")
            main()
        # If the player already has a hand of 10, and if they pull an ace, make them win
        elif player_hand == 10 and hit == 1:
            print("Ace becomes 11 to win the game.")
            print("Dealer busts! You win!")
            main()
        # If nothing note-worthy happens, continue the game
        else:
            dealer_turn()

    def dealer_turn():
        # Find dealer_hand
        global dealer_hand

        # If the dealers hand is greater than the players hand, he will call and win
        if dealer_hand > player_hand:
            print("Dealer calls.")
            print("Dealer wins, better luck next time!")
            # Restart the game
            main()
        # If the dealers hand is less than or equal to 17 OR the player has a higher score, he will hit
        elif ((dealer_hand >= 17) or (player_hand >= dealer_hand)):
            # Dealer gets a random card
            print("Dealer chooses to hit.")
            hit = random.randrange(1,14)
            hit = choose_card(hit, "Dealer")
            # Add to dealer's hand
            dealer_hand = dealer_hand + hit
            print(f"Current dealer hand = {dealer_hand}")
            print('')
            review_dealer_move(hit)

    def player_turn():
        # Find player_hand
        global player_hand
        choice = input("Will you hit (1) or call? (2): ")
        if choice == "1":
            # Player gets a random card
            hit = random.randrange(1,14)
            hit = choose_card(hit, "Player")
            # Add to the player's hand
            player_hand = player_hand + hit
            print(f"Current hand = {player_hand}")
            print("")
            review_move(hit)

        elif choice == "2":
            number = random.randrange(1,11)
            if 0 < number <= 9:
                print(f"You chose to call at {player_hand}.")
            elif number == 10:
                print("What a chicken...")

        elif choice == "3":
            loop = False


    def main():
        global player_hand
        global dealer_hand
        player_hand = 0
        dealer_hand = 0
        print("Welcome to Blackjack! Game is starting...")
        time.sleep(1)
        print("Game start!")
        print("")

        # Code for player
        player_turn()

        # Code for dealer
        print("")
        print("Dealers turn!")
        print("")
        dealer_turn()

    # Run code
    main()