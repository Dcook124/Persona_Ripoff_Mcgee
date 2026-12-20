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
            print("4 working")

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
        
        elif err == True:
            print("")
        else: 
            print("Invalid input")
main()