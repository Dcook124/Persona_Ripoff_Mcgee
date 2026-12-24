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

        usr_choice = input("Please choose an option (Main menu): ")

        # User input handling

        try:
            usr_choice = int(usr_choice)
        except ValueError:
            print("Please input a number from the listed options")
            err = True

        if usr_choice == 1:
            print("main menu 1 working")

        elif usr_choice == 2:
            print("main menu 2 working")

        elif usr_choice == 3:
            print("The AtkDex is the wiki for this game. It explains all relevant statistics, moves and elements")

            print("Choose from the following options")
            print("1: View current existing characters")
            print("2: View current existing clans")
            print("3: View current existing moves")
            print("4: View information about player stats")
            print("5: View options again")
            print("6: Return to main menu")

            sub_menu_choice = input("Please choose an option (AtkDex menu): ")

            try:
                sub_menu_choice = int(sub_menu_choice)
            except ValueError:
                print("Please input a number from the listed options")
                sub_menu_err = True
            while True:

                if sub_menu_choice == 1:
                    print("Submenu 1 working") 
                elif sub_menu_choice == 2:
                    print("Submenu 2 working")
                elif sub_menu_choice == 3:
                    print("Submenu 3 working")
                elif sub_menu_choice == 4:
                    print("Submenu 4 working")
                elif sub_menu_choice == 5:
                    print("Submenu 5 working")
                elif sub_menu_choice == 6:
                    print("Returning to main menu")
                    break
                elif sub_menu_err:
                    print(" ")
                else: 
                    print("Please choose a valid option")

        elif usr_choice == 4:
            
            print("Current state is for testing purposes. Code manually creates a player and enemy for testing purposes")
            test_player_fighter = Player("Swordfighter", "Eren Jeager", "Scouts", 100, 15, 20, 0, 150, 0, 10, [])
            test_enemy = Enemy("Titan", "Reiner Braun", "Marleyean Warriors", 100, 15, 20, 0, 150, 0, 10, [])

            print("")
            print("Begin fight!")

            # Creating basic moves to test using moves
            Jab = Move("Jab", "The fighter throws a solid punch at their enemy", "Physical", 50, 0, 0, 0, 0, 0, 0, 10, 0, [None], [None])
            Fireball = Move("Fireball", "The fighter casts a fireball at their enemy", "Magical", 20, 0, 0, 0, 0, 0, 0, 0, 5, [], [])
            Empower = Move("Empower", "The fighter empowers themselves strengthening their physical attack, defense, and fitness", "Buff", 0, 10, 10, 0, 0, 0, 5, 0, 10, [], [])
            Wither = Move("Wither", "The fighter casts withering on their opponent draining health and decreasing defense", "Debuff", 10, 5, 0, 0, 0, 0, 0, 0, 0, [], [])

            test_player_fighter.moves.append(Jab)
            test_player_fighter.moves.append(Fireball)
            test_player_fighter.moves.append(Empower)
            test_player_fighter.moves.append(Wither)

            test_enemy.moves.append(Jab)
            test_enemy.moves.append(Fireball)
            test_enemy.moves.append(Empower)
            test_enemy.moves.append(Wither)
            """
            print("Testing physical attacks")

            test_player_fighter.use_physical_move(test_player_fighter.moves[0], test_enemy)
            """

            print("Testing magical attacks")
            test_player_fighter.use_magical_move(test_player_fighter.moves[1], test_enemy)
            # Fight loop 
            while True:
                break

        elif usr_choice == 5:
            print("main menu 5 working")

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
