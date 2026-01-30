import random
n=random.randint(1,8) 
def game():    
   
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 8.")


    while True:
     game_input= int(input("Enter your guess (1-8): \n or type 0 to exit:"))
     if game_input==0:  
          print("Thanks for playing! Goodbye.")
          break
     elif game_input < n:  
        print("Too low! Try again.")
     elif game_input> n:
            print("Too high! Try again.")
     else:
            print("Congratulations! You've guessed the right number.") 
            break
    

game()