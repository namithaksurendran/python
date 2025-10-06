import random
while True:
    your_option = input("enter the number(stone,paper,scissors):").lower()
    option=["stone","paper","scissors"]
    if your_option == "exit":
        print("exit")
        break
    if your_option not in option:
        print("invalied ")
        continue
    computer_option=random.choice(option)
    print(computer_option)
    if computer_option == your_option:
        print("draw")
    elif(your_option=="stone" and computer_option=="scissors"):
        print("you win")
    elif(your_option=="stone" and computer_option=="paper"):
        print("you win")
    elif(your_option=="paper" and computer_option=="scissors"):
        print("you win")
    else:
        print("you failed")