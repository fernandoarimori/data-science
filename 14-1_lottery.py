import random

def get_user_input():
    user_input = int(input("Type a number (frrom 1 to 15): "))
    return user_input 

def check_lotery()->bool:
    user_pick = get_user_input()
    if user_pick>15 or user_pick<1:
        print("Enter a valid input")
        return False
    random_number =random.randint(1, 2)
    if random_number>user_pick:
        print("The random number is bigger than your guess: ", random_number, "/ ", user_pick)
        return True
    elif random_number<user_pick:
        print("The random number is smaller than your guess: ", random_number, "/ ", user_pick)
        return True
    else:
        print("You won the lottery!")
        return False
    
counter = 3

while True and counter>0:
    tries = check_lotery()
    counter-=1
    if counter==0 or tries==False:
        break
    print("You still have ", counter, " tries.")
