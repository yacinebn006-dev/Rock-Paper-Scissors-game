#Rock Peper Scissors game
import random
optins = {"1": "Peper",
          "2": "Scissors",
          "3": "Rock",
          }

while True:
    
    print("\n"+"="*30)
    print("1- Peper      3- Rock") 
    print("2- Scissors   4- Exit")
    print("="*30+"\n")

    computer= random.choice(list(optins.values()))
    player_input = input("Enter your choice (1->4): ").strip()
    
    if player_input == "4":
        Exit_choice= input("Are you sure you want to exit? (1- Yes / 2- No): ").strip()
       
        if Exit_choice == "2":
            continue

        else:
            print("Thank you for playing, goodbye")
            break

    if player_input not in optins:
        print("The input is invalid, try again")
        continue
    
    player_choise= optins[player_input]
    
    print("your selected:",player_choise)
    print("the computer selected:",computer)

    if ((computer =="Peper" and player_choise =="Rock" )or
        (computer =="Rock" and player_choise =="Scissors")or
        (computer =="Scissors" and player_choise =="Peper")):
        print("Result: The computer Wins! You Lost") 

    elif computer == player_choise:
        print("Result: It's Draw!")

    else:
        print("Result:  You Win!")
   