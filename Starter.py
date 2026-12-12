def start_game():
    score = 0
    print("You are in a dark room You see a 'key' and a 'door'")
    
    while True:
        system = input("What do you want to do? (type 'take key' or 'open door' or 'quit'): ").lower()

        if system == "take key":
            score += 50
            print(f"Success you found the key your score is: {score}")
        
        elif system == "open door":
            if score >= 50:
                print("Congratulations You opened the door")
                print(f"FINAL SCORE: {score}")
                break
            else:
                print("The door is locked you need the key first")
        
        elif system == "quit":
            print("Game Over.")
            break
        
        else:
            print("Invalid command try 'take key' or 'open door'.")

if __name__ == "__main__":
    start_game()

def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")

        choice = input("Choose 1, 2, or 3: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You escaped the room!")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        else:
            print()
            print("Game over!")
            print("Goodbye")
            return


def main():
    show_intro()
    play_room()


main()