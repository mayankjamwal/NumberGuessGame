#This is a number guessing game
import random

print("""Welcome! you need to guess the number range from 1 to 10. 
      ----You will only get 5 chances to guess it right!-----""")

system_number = random.randint(1,10)
score = 5
#print(system_number)

for i in range(score):

    user_guess = int(input("Your guess: "))
    
    if user_guess == system_number:
        print(f'YAY!!!! you guessed it right!!! Congrats!!! you scored : {score} points.')
        break
    else:
        score-=1
        print(f'Oh no it\'s a wrong guess. Better luck next time! you have {score} tries left.')
