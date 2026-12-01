import random 

def create_deck():
    shapes = ["H", "S", "C", "D"]
    cards = []
    for i in range(2, 15):
        for shape in shapes:
            if i == 11:
                card = {"rank": "J", "value":i, "kind": shape}
                cards.append(card)
            elif i == 12:
                card = {"rank": "Q", "value":i, "kind": shape}
                cards.append(card)
            elif i == 13:
                card = {"rank": "K", "value":i, "kind": shape}
                cards.append(card)
            elif i == 14:
                card = {"rank": "A", "value":i, "kind": shape}
                cards.append(card)
            else:
                card = {"rank": i, "value":i, "kind": shape}
                cards.append(card)
    random.shuffle(cards)
    return cards

# def shuffle_cards(deck):
#     random.shuffle(deck)

def deal_card(deck):
    hand = []
    for i in range(5):
        card = deck.pop()
        hand.append(card)
    return hand

def show_hand(hand):
    print(f"Your hand: [1] {hand[0]["rank"]}{hand[0]["kind"]} [2] {hand[1]["rank"]}{hand[1]["kind"]} [3] {hand[2]["rank"]}{hand[2]["kind"]} [4] {hand[3]["rank"]}{hand[3]["kind"]} [5] {hand[4]["rank"]}{hand[4]["kind"]}")

def valid_change_player():
    escape = False
    while not escape:
        change = input("Replace up to 3 cards (Enter to keep all) > ").split()
        if change == "":
            escape = True
        else:
            if len(change) > 3:
                print("Invalid choice. Enter up to 3 different positions from 1 to 5")
                is_valid = False
                continue
            if len(set(change)) != len(change):
                print("Invalid choice. Enter up to 3 different positions from 1 to 5")
                continue
            try:
                change_int = [int(i) for i in change]
                # for i in change_int:
                #     if i < 1 or i > 5:
                #         is_valid = False
                #         break
                # if not is_valid:
                #     print("Invalid choice. Enter up to 3 different positions from 1 to 5")
                #     continue
                escape = True
            except ValueError:
                print("Invalid choice. Enter up to 3 different positions from 1 to 5")   
    return change_int
    
def change_player(hand, deck):
    change = valid_change_player()
    for i in change:
        hand[i-1] = deck.pop()
    return deck, hand, len(change)

def is_flash(hand):
    first_card = hand[0]["kind"]
    for i in hand:
        if i["kind"] != first_card:
            return False
    return True

def is_count(hand):
    count = {}
    for i in hand:
        if i["value"] in count:
            count[i["value"]] += 1
        else:
            count[i["value"]] = 1
    return count

def is_single(count):
    singles = []
    for card, value in count.items():
        if value == 1:
            singles.append(card)
    return singles

def change_computer(hand, deck):
    if is_flash(hand):
        return hand, 0
    count = is_count(hand)
    singles = is_single(count)
    single_sorted = sorted(singles)
    single_low_high = single_sorted[:3]
    for i in range(5):
        if hand[i]["value"] in single_low_high:
            hand[i] = deck.pop()
    return hand, len(single_low_high)

def play_turn():
    deck = create_deck()
    hand_player = deal_card(deck)
    show_hand(hand_player)
    deck, hand_player, len_change_player = change_player(hand_player, deck)
    hand_computer = deal_card(deck)
    hand_computer, len_change = change_computer(hand_computer, deck)
    print(f"Cards replaced: you {len_change_player}, computer {len_change}.")
    print(f"Your final hand: {hand_player[0]["rank"]}{hand_player[0]["kind"]} {hand_player[1]["rank"]}{hand_player[1]["kind"]} {hand_player[2]["rank"]}{hand_player[2]["kind"]} {hand_player[3]["rank"]}{hand_player[3]["kind"]} {hand_player[4]["rank"]}{hand_player[4]["kind"]}")
    print(f"Computer hand: {hand_computer[0]["rank"]}{hand_computer[0]["kind"]} {hand_computer[1]["rank"]}{hand_computer[1]["kind"]} {hand_computer[2]["rank"]}{hand_computer[2]["kind"]} {hand_computer[3]["rank"]}{hand_computer[3]["kind"]} {hand_computer[4]["rank"]}{hand_computer[4]["kind"]}")
    check_winner_player = check_winner(hand_player)
    print(check_winner_player)
    check_winner_computer = check_winner(hand_computer)
    print(check_winner_computer)
    if check_winner_computer < check_winner_player:
        print("You win the hand!")
        return "player"
    elif check_winner_computer > check_winner_player:
        print("Computer win the hand!")
        return "computer"
    else:
        check = tie_breaker(hand_player, hand_computer, check_winner_player)
        if check == "player":
            print("You win the hand!")
            return "player"
        elif check == "computer":
            print("Computer win the hand!")
            return "computer"
        else:
            print("Draw")
            return "draw"

    
def is_quartet(hand):
    count = is_count(hand)
    for card, value in count.items():
        if value == 4:
            return True
    return False

def is_full_house(hand):
    count = is_count(hand)
    single = is_single(count)
    if len(single) == 0:
        return True
    return False

def threesome(hand):
    count = is_count(hand)
    for card, value in count.items():
        if value == 3:
            return True
    return False

def is_two_couple(hand):
    two = []
    count = is_count(hand)
    for card, value in count.items():
        if value == 2:
            two.append(value)
    if len(two) == 2:
        return True
    return False

def couple(hand):
    count = is_count(hand)
    for card, value in count.items():
        if value == 2:
            return True
    return False

def is_high_card(hand):
    max_card = 0
    count = is_count(hand)
    for card, value in count.items():
        if card > max_card:
            max_card = card
    return max_card

def check_winner(hand):
    if is_quartet(hand):
        return 7
    elif is_full_house(hand):
        return 6
    elif is_flash(hand):
        return 5
    elif threesome(hand):
        return 4
    elif is_two_couple(hand):
        return 3
    elif couple(hand):
        return 2
    elif is_high_card(hand):
        return 1

def tie_breaker(hand_player, hand_computer, rank):
    count_player = is_count(hand_player)
    count_computer = is_count(hand_computer)
    if rank == 7:
        quartet_player = get_count(count_player, 4)
        quartet_computer = get_count(count_computer, 4)
        if quartet_player > quartet_computer:
            return "player"
        elif quartet_player < quartet_computer:
            return "computer"
        else:
            single_player = get_count(count_player, 1)
            single_computer = get_count(count_computer, 1)
            if single_player > single_computer:
                return "player"
            elif single_player < single_computer:
                return "computer"
            else:
                return "draw"
    if rank == 6:
        full_house_player = get_count(count_player, 3)
        full_house_computer = get_count(count_computer, 3)
        if full_house_player > full_house_computer:
             return "player"
        elif full_house_player < full_house_computer:
            return "computer"
        else:
            full_house_player = get_count(count_player, 2)
            full_house_computer = get_count(count_computer, 2)
            if full_house_player > full_house_computer:
                return "player"
            elif full_house_player < full_house_computer:
                return "computer"
            else:
                return "draw"
    if rank == 5:
        flash_player = sorted(get_count(count_player, 1), reverse=True)
        flash_computer = sorted(get_count(count_computer, 1), reverse=True)
        if flash_player > flash_computer:
            return "player" 
        elif flash_player < flash_computer:
            return "computer"
        else:
            return "draw"
    if rank == 4:
        threesome_player = sorted(get_count(count_player, 3), reverse=True)
        threesome_computer = sorted(get_count(count_computer, 3), reverse=True)
        if threesome_player > threesome_computer:
            return "player"
        elif threesome_player < threesome_computer:
            return "computer"
        else:
            threesome_player = sorted(get_count(count_player, 1), reverse=True)
            threesome_computer = sorted(get_count(count_computer, 1), reverse=True)
            if threesome_player > threesome_computer:
                return "player"
            elif threesome_player < threesome_computer:
                return "computer"
    if rank == 3:
        pairs_player = sorted(get_count(count_player, 2), reverse=True)
        pairs_computer = sorted(get_count(count_computer, 2), reverse=True)
        if pairs_player > pairs_computer:
            return "player"
        elif pairs_player < pairs_computer:
            return "computer"
        else:
            pairs_player = sorted(get_count(count_player, 1), reverse=True)
            pairs_computer = sorted(get_count(count_computer, 1), reverse=True)
            if pairs_player > pairs_computer:
                return "player"
            elif pairs_player < pairs_computer:
                return "computer"


def get_count(count, number):
    cards = []
    for card, value in count.items():
        if value == number:
            cards.append(card)
    return cards

def main():
    rounds = 0
    player_win = 0
    computer_win = 0
    while rounds < 10:
        win = play_turn()
        rounds += 1
        if win == "player":
            player_win += 1
        elif win == "computer":
            computer_win += 1
        print(f"Score: You {player_win} - Computer {computer_win}")
        if change_player == 6 or computer_win == 6:
            break
    if computer_win < player_win:
        print("You win the game!")
    if computer_win > player_win:
        print("Computer win the game!")



main()