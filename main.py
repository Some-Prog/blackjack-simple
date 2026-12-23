from random import choice


class CardDeck:
    types_of_cards: list[str] = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
    def __init__(self) -> None:
        self.deck: dict[str, int] = {
            'A': 4, '2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4,
            '8': 4, '9': 4, '10': 4, 'J': 4, 'Q': 4, 'K': 4
        }

    def picked_up(self) -> str:
        while True:
            card_type: str = choice(self.types_of_cards)
            if self.deck[card_type] > 0:
                self.deck[card_type] -= 1
                return card_type


class Entity:
    def __init__(self):
        self.hand: list[str] = []
        self.hand_value: int = 0
        self.ace_ele_count: int = 0
        self.has_bust: bool = False

    def draw_card(self, drawn_card: str) -> None:
        self.hand.append(drawn_card)

    def update(self, new_card: str) -> None:
        self.draw_card(new_card)
        self.add_value(new_card)
        self.update_total()
        self.check_bust()

    def add_value(self, new_card: str) -> None:
        if new_card.isdigit():
            self.hand_value += int(new_card)
        elif new_card in ['J', 'Q', 'K']:
            self.hand_value += 10
        else:
            self.hand_value += 11
            self.ace_ele_count += 1

    def update_total(self) -> None:
        while self.ace_ele_count > 0:
            if self.hand_value > 21:
                self.hand_value -= 10
                self.ace_ele_count -= 1

            else:
                return

    def check_bust(self) -> None:
        if self.hand_value > 21:
            self.has_bust = True


class GameManager:
    def __init__(self):
        pass

    def display_before(self, player: Entity, dealer: Entity) -> None:
        print('Dealer:', end='')
        print(f' {dealer.hand[0]} *')
        print(f'(Hand Value: {dealer.hand[0]}?)')

        print('Player:', end='')
        for card in player.hand:
            print(f' {card}', end='')
        print()
        print(f'(Hand Value: {player.hand_value})')

    def display_after(self, player: Entity, dealer: Entity) -> None:
            print(f'Dealer:', end='')
            for card in dealer.hand:
                print(f' {card}', end='')
            print()
            print(f'(Hand Value: {dealer.hand_value})')
    
            print(f'Player:', end='')
            for card in player.hand:
                print(f' {card}', end='')
            print()
            print(f'(Hand Value: {player.hand_value})')

    def initiilize_game(self, player: Entity, dealer: Entity, deck: CardDeck) -> None:
        for _ in range(2):
            drawn_card: str = deck.picked_up()
            player.update(drawn_card)

        for _ in range(2):
                drawn_card: str = deck.picked_up()
                dealer.update(drawn_card)

    def take_player_turn(self, player: Entity, card_deck:CardDeck) -> str:
        while True:
            player_choice: str = input("Would you like to Hit?/ (y/n):")
            if not player_choice in ['y', 'n']:
                print('That is not a valid input...')
                continue

            break

        if player_choice == 'y':
            player.update(card_deck.picked_up())

        return player_choice

    def take_dealer_turn(self, dealer: Entity, card_deck: CardDeck) -> None:
        dealer.update(card_deck.picked_up())

    def determine_winner(self, player: Entity, dealer: Entity) -> None:
        if player.hand_value == 21:
            print('You win!')
        elif player.hand_value > dealer.hand_value:
            print('You beat the dealer! You win!')
        elif dealer.has_bust:
            print('The dealer had busted! You win!')
        elif player.hand_value == dealer.hand_value:
            print('Draw...')
        else:
            print('You lose...')


def main() -> None:
    card_deck: CardDeck = CardDeck()
    player: Entity = Entity()
    dealer: Entity = Entity()
    gm: GameManager = GameManager()

    gm.initiilize_game(player, dealer, card_deck)

    player_choice: str = None
    while not player.has_bust:
        gm.display_before(player, dealer)
        player_choice = gm.take_player_turn(player, card_deck)

        if player_choice == 'n':
            break


    if player.has_bust:
        gm.display_before(player, dealer)
        print('You busted! You lose..')
        return

    while dealer.hand_value <= 16:
        gm.display_after(player, dealer)
        gm.take_dealer_turn(dealer, card_deck)
        input('The dealer will draw. (Press anthing to continue.)')

    gm.display_after(player, dealer)
    gm.determine_winner(player, dealer)

if __name__ == '__main__':
    main()