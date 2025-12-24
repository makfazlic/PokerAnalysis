# %%
from treys import Card, Deck, Evaluator
from tqdm import tqdm
import numpy as np
import random
import itertools
import json

# %%
def deal_hands(deck, num_players=6, hand_size=2):
    hands =  []
    for player in range(num_players):
        hands.append(deck.draw(2))
    return hands

def card_pretty_no_ansi(c):
    s = Card.int_to_str(c)
    rank, suit = s[0], s[1]
    suit_map = {'s':'♠', 'h':'♥', 'd':'♦', 'c':'♣'}
    return f"[{rank}{suit_map[suit]}]"

def monte_carlo(hands, num_simulations, num_players=6, draw=5):
    evaluator = Evaluator()
    wins = [0] * num_players

    for _ in tqdm(range(num_simulations)):
        new_deck = Deck()
        for hand in hands:
            for card in hand:
                new_deck.cards.remove(card)
        board = new_deck.draw(draw)

        scores = []
        for i, hand in enumerate(hands):
            score = evaluator.evaluate(board, hand)
            scores.append((score, i))

        scores.sort()
        best_score = scores[0][0]

        winners = [i for score, i in scores if score == best_score]
        for winner in winners:
            wins[winner] += 1 / len(winners)
        

    probs = [np.round((win_count / num_simulations)*100) for win_count in wins]
    final = list(zip(hands, probs))
    final = sorted(final, key=lambda x: x[1], reverse=True)
    hands, probs = zip(*final)
    return hands, probs


# %%
deck = Deck()
hands = deal_hands(deck, 6)

# %%
hands3, probs3 = monte_carlo(hands, 10_000, num_players=6, draw=3)
hands4, probs4 = monte_carlo(hands, 10_000, num_players=6, draw=4)
hands5, probs5 = monte_carlo(hands, 10_000, num_players=6, draw=5)

# %%
print("After 3-card board:")
for i, hand in enumerate(hands3):
    hand_str = Card.print_pretty_cards(hand)
    print(f"Player {i+1} | Win Probability: {probs3[i]:.2f}%")

print("\nAfter 4-card board:")
for i, hand in enumerate(hands4):
    hand_str = Card.print_pretty_cards(hand)
    print(f"Player {i+1} | Win Probability: {probs4[i]:.2f}%")

print("\nAfter 5-card board:")
for i, hand in enumerate(hands5):
    hand_str = Card.print_pretty_cards(hand)
    print(f"Player {i+1} | Win Probability: {probs5[i]:.2f}%")