import random

computer = random.choice([-1, 0 , 1])
user_choice = input("Enter your Choice: ")
dict = {
    "s" : 1,
    "w" : -1,
    "g" : 0
}
rev_dict = {
    1 : "Snake",
    -1 : "Water",
    0 : "Gun"
}

user = dict[user_choice]


if(computer==user_choice):
    print("Draw!")

else:
    if(computer ==-1 and user_choice == 1): 
        print("You win!")

    elif(computer ==-1 and user_choice == 0):
        print("You Lose!")

    elif(computer == 1 and user_choice == -1):
        print("You lose!")

    elif(computer ==1 and user_choice == 0):
        print("You Win!")

    elif(computer ==0 and user_choice == -1):
        print("You Win!")

    elif(computer == 0 and user_choice == 1):
        print("You Lose!")

    else:
        print("Something went wrong!")
    


