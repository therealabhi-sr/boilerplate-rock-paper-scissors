import random

def play(player1, player2, num_games, verbose=False):
    p1_score = 0
    p2_score = 0
    prev_play1 = ""
    prev_play2 = ""
    for game in range(num_games):
        move1 = player1(prev_play2)
        move2 = player2(prev_play1)
        prev_play1 = move1
        prev_play2 = move2

        if move1 == move2:
            winner = "Tie"
        elif beats(move1, move2):
            winner = "Player 1"
            p1_score += 1
        else:
            winner = "Player 2"
            p2_score += 1

        if verbose:
            print(f"Game {game+1}: Player 1: {move1}  Player 2: {move2}  -->  {winner}")

    p1_win_rate = p1_score / num_games
    p2_win_rate = p2_score / num_games

    print(f"\nFinal Results:")
    print(f"Player 1 win rate: {p1_win_rate:.2f}")
    print(f"Player 2 win rate: {p2_win_rate:.2f}")

    return p1_win_rate


def beats(one, two):
    return ((one == "R" and two == "S") or
            (one == "S" and two == "P") or
            (one == "P" and two == "R"))


# The four bot opponents:
def quincy(prev_play):
    options = ["R", "P", "S", "R", "P"]
    return options[random.randint(0, 4)]

def mrugesh(prev_play, opponent_history=[]):
    opponent_history.append(prev_play)
    guess = "R"
    if len(opponent_history) > 2:
        guess = opponent_history[-2]
    return guess

def abbey(prev_play, opponent_history=[]):
    opponent_history.append(prev_play)
    guess = "P"
    if len(opponent_history) > 3:
        guess = opponent_history[-3]
    return guess

def kris(prev_play, opponent_history=[]):
    opponent_history.append(prev_play)
    guess = random.choice(["R", "P", "S"])
    return guess
