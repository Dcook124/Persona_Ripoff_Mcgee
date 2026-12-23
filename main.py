from player import Player
from enemy import Enemy
from move import Move

def main() -> None: 

    print("Welcome to Persona rip off mcgee!")
    print("Choose one of the following options")
    print("1: Create a character")
    print("2: Create an enemy fighter")
    print("3: View the AtkDex")
    print("4: Fight an enemy")
    print("5: Begin a tournament")
    print("6: View options")
    print("7: Quit")

    while True:

        usr_choice = input("Please choose an option: ")

        # User input handling

        try:
            usr_choice = int(usr_choice)
        except ValueError:
            print("Please input a number from the listed options")
            err = True

        if usr_choice == 1:
            print("1 working")

        elif usr_choice == 2:
            print("2 working")

        elif usr_choice == 3:
            print("3 working")

        elif usr_choice == 4:
            
            print("Current state is for testing purposes. Code manually creates a player and enemy for testing purposes")
            test_player_fighter = Player("Swordfighter", "Eren Jeager", "Scouts", 100, 50, 20, 0, 150, 0, 10, [])
            test_enemy = Enemy("Titan", "Reiner Braun", "Marleyean Warriors", 500, 500, 300, 0, 250, 0, 10, [])

            print("")
            print("Begin fight!")
            print("Testing fighter statistics printing")
            test_player_fighter.print_stats()
            test_enemy.print_stats()

            # Creating basic moves to test using moves
            Jab = Move("Jab", "The fighter throws a solid punch at their enemy", "Physical", 50, 0, 0, 0, 0, 0, 0, 10, 0, [None], [None])
            
            test_player_fighter.moves.append(Jab)
            print(test_player_fighter.moves[0])

            test_enemy.moves.append(Jab)
            print(test_enemy.moves[0])

            print("Testing physical attacks")

            test_player_fighter.use_physical_move(test_player_fighter.moves[0], test_enemy)
            # Fight loop 
            while True:
                break

        elif usr_choice == 5:
            print("5: working")

        elif usr_choice == 6:
            print("Choose one of the following options")
            print("1: Create a character")
            print("2: Create an enemy fighter")
            print("3: View the AtkDex")
            print("4: Fight an enemy")
            print("5: Begin a tournament")
            print("6: View options")
            print("7: Quit")

        elif usr_choice == 7:
            print("Goodbye nerd!")
            break
        
        elif err == True: # Prevents reprinting of options menu when invalid input is accepted 
            print("")
        else: 
            print("Invalid input")
main()
