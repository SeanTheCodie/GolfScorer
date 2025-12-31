"""
Golf's Ultimate ScoreCard app, written by Sean Massey,
Built on Python 3.13.5, in Thonny
Version 0.1
Full Details in the GitHub Repo, github.com/PositivePython42/Golf-Ultimate-Score-Card
Raise issues and feature requests at https://github.com/PositivePython42/Golf-Ultimate-Score-Card/issues
"""

# Course details for Ely below, replace with API call for a searched for course
hole_name =  [ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
hole_par =   [ 4,  3,  5,  5,  4,  3,  4,  4,  4,  4,  4,  3,  5,  4,  3,  5,  4,  4]
hole_index = [ 9, 17,  5, 13,  1,  7, 15, 11,  3, 10,  6, 18, 12,  2, 14, 16,  4,  8]
gross_round_card = []
net_round_card = []
strokes_received = []

max_number_of_players = 4
number_of_players = 0 # Only works with 1 player at the moment

class Golfer:
    def __init__(self, name, playing_handicap):
        self.name = name
        self.handicap = int(playing_handicap)
        
    def __str__(self):
        return f"{self.name}{self.handicap}"
    
def get_golfer_info(player_number):
    name = input(f'Player {player_number} Name: ')
    handicap = input(f'Player {player_number} Handicap: ')
    return Golfer(name, handicap)

def strokeplay():
    # Record strokes played and build list of gross and net scores
    strokes_received_per_hole = calculate_strokes(player1.handicap)
    for hole in range(0, 18):
        hole_score = int(input(f"Hole {hole+1} score : "))
        gross_round_card.append(hole_score)
        net_round_card.append(hole_score - strokes_received_per_hole[hole])
            
    print("\nRound Summary")
    print("Hole  Par   Index Gross Nett")
    for col in zip(hole_name, hole_par, hole_index, gross_round_card, net_round_card):
        print("{:<5} {:<5} {:<5} {:<5} {:<5}".format(*col))


    print(f"\nYour gross score was {sum(gross_round_card)}, your net score was {sum(net_round_card)}.")
    played_versus_par = sum(net_round_card) - sum(hole_par)
    if played_versus_par == 0:
        print("\nWell done, you played par golf today!")
    elif played_versus_par > 0:
        print(f"\nUnlucky, you played {abs(played_versus_par)} over par today! Better head to the practice ground.")
    elif played_versus_par < 0:
        print(f"Superb, you played {abs(played_versus_par)} under par today!  The drinks are on you!")
        
def calculate_strokes(handicap): # Returns a list of strokes received on each hole
    for hole in range(0, 18):
        strokes_received.append(calculate_strokes_received(handicap, hole_index[hole]))
    return strokes_received
        
def calculate_strokes_received(player_handicap, stroke_index):
    # Step 1: Calculate base strokes per hole
    base_strokes_per_hole = player_handicap // 18

    # Step 2: Calculate remainder strokes
    remainder = player_handicap % 18

    # Step 3: Determine additional stroke for this hole
    additional_stroke = 1 if stroke_index <= remainder else 0

    # Step 4: Total strokes received

    return strokes_received



# Main Programe
print("Welcome To GUS, Golf's Ultimate Scorecard!\nYou can score all known golf game formats and even run a private golf league or run a competition!")

# Chose the number of players in the game
while number_of_players == 0:
    number_of_players = int(input("\nHow many players are in the game (max of 4)? : "))
    if number_of_players > max_number_of_players or number_of_players < 1:
        print("Between 1 and 4 players please")
        number_of_players = 0

# Create the players
if number_of_players == 1:
    player1 = get_golfer_info(1)
elif number_of_players == 2:
    player1 = get_golfer_info(1)
    player2 = get_golfer_info(2)
elif number_of_players == 3:
    player1 = get_golfer_info(1)
    player2 = get_golfer_info(2)   
    player3 = get_golfer_info(3)
else:
    player1 = get_golfer_info(1)
    player2 = get_golfer_info(2)   
    player3 = get_golfer_info(3)
    player4 = get_golfer_info(4)
    
strokeplay()


"""
for hole in range(0, 17, 1):
    print(f'Hole {hole + 1} is par {course_data[hole][0]} and index {course_data[hole][1]}.')


# Chose the format for play
print("\nChose today's game format.\n1. Medal\n2. Stableford\n\nQ. Quit")
while valid_game == False:
    game_format = input()
    if game_format == "q" or game_format == "Q":
        sys.exit("Thanks for using Golf's Ultimate Score Card App, come back soon.")
    elif int(game_format) <1 or int(game_format) >2:
        print("Please chose a number between 1 and 2")
        continue
    else:
        break 


    
# Main medal scorecard loop
for hole in range(1, course_holes+1, 1):
    for player in range(1, number_of_players+1):
        current_score = input(f"Enter {player} score on hole {hole} : ")
        record_gross(hole, player, current_score) #TRY HAVING THE VARIABLES IN THIS FILE NEXT
        #record_nett(hole, player, current_score)

print_scorecard()
"""
