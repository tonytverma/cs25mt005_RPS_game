
def welcome():
    print("*"*43)
    print("* Welcome to the rock papper scissor gmae *")
    print("*"*43)

def rules():
    print("RULES OF THE GAME")
    print("1. You are given 3 choice rock,papper and scissor")
    print("2. you will be participant with a computer")
    print("3. in this game rock beats scissor,scissor beats papper and papper beat rock")

def game_start():
    print("Available choice")
    print("1. Rock")
    print("2. Papper")
    print("3. Scissor")
    try:
        choice = int(input("choose one from 1 to 3\n"))
    except:
        print("your have choosen wrong place choose again")
        game_start()
    else:
        if choice not in [1,2,3]:
            print("your have choosen wrong place choose again")
            return game_start()
        else:
            return choice
    

def play():
    welcome()
    rules()
    game_start()
play()