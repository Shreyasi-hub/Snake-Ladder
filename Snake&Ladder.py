import random


snakes={
    99:54,
    70:55,
    52:11,
    25:2,
    46:5
}

ladders={
    6:25,
    11:40,
    60:85,
    45:78,
    22:90
}



players=[]
player_pos={}
board=100


def roll_dice():
    return random.randint(1, 6)

def game():
    print("---- 🐍Snake & Ladder🪜 ----")

    while True:
        num=int(input("How many players? (1 to 4): "))
        if 1<=num<=4:
            break
        else:
            print("Enter a number between 1 to 4.")

    for i in range(num):
        while True:
            name=input(f"Enter the name for Player {i+1}: ")
            if name and name not in players:
                players.append(name)
                player_pos[name]=1
                break
            elif name in players:
                print("That name is already taken. Please choose another.")
            else:
                print("Name cannot be empty.")

    print("\nGame Setup Complete! First player starts at position 1.")

def special_moves(position):
    if position in ladders:
        end_pos=ladders[position]
        print(f"Huarrah! A Ladder 🪜! Climbed from {position} to {end_pos}")
        return end_pos

    if position in snakes:
        end_pos=snakes[position]
        print(f"Bad Luck, a Snake 🐍! Slid from {position} to {end_pos}")
        return end_pos

    return position

def display():
    print("\n--- Current Board State ---")
    for name, pos in player_pos.items():
        print(f"{name}: Position {pos}")
    print("---------------------------\n")

def play(player_name):
    current_pos=player_pos[player_name]
    print(f"\n{player_name}'s turn (They are currently at position {current_pos})")

    roll=roll_dice()
    print(f"The number that comes upon rolling the dice 🎲: {roll}")

    new_pos=current_pos+roll

    if new_pos==board:
        player_pos[player_name]=board
        print(f"Moved to position {board}")
        return True

    if new_pos>board:
        print(f"Too far 😕! Needed [board-current_pos], but rolled {roll}. Staying put at {current_pos}")
        return False

    final_pos=special_moves(new_pos)

    player_pos[player_name]=final_pos
    if final_pos==new_pos:
        print(f"Moved to position {final_pos}")

    return False

def start():
    game()
    display()

    game_over=False
    turn_index=0

    while not game_over:
        player=players[turn_index % len(players)]

        input(f"\n<<< Press ENTER for {player}'s turn >>> ")

        has_won=play(player)

        display()

        if has_won:
            print(f"\nCongartulations, {player} 🥳! You have reached position {board} and won the game 🏆!")
            game_over=True

        if not game_over:
            turn_index+=1

if __name__=="__main__":
    start()