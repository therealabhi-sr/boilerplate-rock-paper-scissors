import random

def player(prev_play, opponent_history=[]):
   
    if prev_play != "":
        opponent_history.append(prev_play)
    
   
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    
    last5 = opponent_history[-5:]
    patterns = {
        "R": last5.count("R"),
        "P": last5.count("P"),
        "S": last5.count("S")
    }

    
    predicted_move = max(patterns, key=patterns.get)

 
    counter_moves = {"R": "P", "P": "S", "S": "R"}
    counter = counter_moves[predicted_move]

   
    if len(opponent_history) > 10:
        recent = opponent_history[-10:]
        r, p, s = recent.count("R"), recent.count("P"), recent.count("S")

        if max(r, p, s) < 5:
            if random.random() < 0.3:
                counter = random.choice(["R", "P", "S"])

    return counter
