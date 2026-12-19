room = 'cell'
keys = 0 
game_running = True 

math_done = False 
word_done = False 
trivia_done = False

print("=========================================")
print("      Escape from dooms spaceship!!      ")
print("==========================================")
print("doctor doom has captured all the avengers on his spaceship")
print("you were caught trying to help them , and now you are trapped too !! ")
print("find 3 keys to reach the escape pod and help the avengers before doom arrives!")
print("")



while game_running:
    if room == 'cell':
        print("you wake up in a cold metal cell but the door is left open")
        print("ahed of you is the giant main hall of the spaceship ")


        answer = input("enter 1 to go inside the main hall:")

        if answer == "1":
            room = "hall"

        else:
            print("invalid answer")

    elif room == "hall":
        print("")
        print("you have entered the main hall , green is all around the walls covering everything")
        print("infront of you, there are four doors-")
        print("enter 1 to go to the math room ")
        print("enter 2 to go to the word room ")
        print("enter 3 to go to the trivia room ")
        print(" and if you wish to reach the escape pod enter 4")

        answer = input("1-4: ")

        if answer == "1":
            room = "math"

        elif answer =="2":
            room = "word"
        
        elif answer == "3":
            room = "trivia"

        elif answer == "4":
            room = "pod"
        
        else:
            print("invalid answer!")
        
    elif room == "math":
        print("")
        if math_done:
            print("you have already found the key for this room !")
            room = "hall"
        
        else:
            print("a robot holds up a screen ")
            print("it says:")
            print("(70 + 70 + 70) * 10")
            print("choose your answer below:")
            print("a: 210")
            print("b: 2100")
            print("c: 1400")
            print("d: 7000")

            answer = input("a-d: ").lower()


            if answer == "b":
                print("correct answer! the robot powers down and drops a key ")
                keys += 1 
                math_done = True 
                room = "hall"

            elif answer == "a" or answer == "c" or answer == "d":
                print("sorry wrong answer!")

            else: 
                print("invalid syntax")


    elif room == "word":
        print("")
        if word_done: 
            print("you already have the key for this room ! ")
            room = "hall"

        else:
            print("letters are all scattered across a glowing screen ")
            print("unscramble the word - sravenge")
            print("hint - earths mightiest heroes ")

            answer = input("type out the word: ").lower()

            if answer == "avengers":
                print("correct answer ! a drawer slides open with another key ")
                keys += 1
                room = "hall"
                word_done = True 

            else:
                print("sorry wrong answer :( ")
    

    elif room == "trivia":
        print("")
        if trivia_done:
            print("you already have the key form this room ")
            room = "hall"

        else:
            print("dooms talks through a speaker : answer my question if you can ...")
            print(" pick a question ")
            print("enter 1 for : Zeus god of thunder , comes from which countrys myths??")
            print("enter 2 for : how many infinity stones exist ??")


            choice = input("1-2: ")

            if choice == "1":
                answer = input("type the country name: ").lower()

                if answer == "greece":
                    print("correct! a key falls from the ceiling !")
                    keys += 1
                    trivia_done = True
                    room = "hall"

                else:
                    print("wrong answer")

            elif choice == "2":
                answer = input("type the number of stones(1-7) : ")

                if answer == "6":
                    print("correct answer!")
                    keys += 1
                    trivia_done = True 
                    room = "hall"

                else:
                    print("sorry wrong answer")

            else:
                print("invalid input !!!")


    elif room == "pod":
        print("")
        if keys >= 3:
            print("you put all 3 keys into the pod")
            print("you free the avengers on the way out and blast into space")
            print("congrats ! you escaped dooms spaceship ")
            game_running = False

        else:
            print("the escape pod needs 3 keys you have" +str(keys)+"!")
            room = "hall"

