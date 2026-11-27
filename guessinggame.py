import random
secret_number = random.randint(1, 20)
print ('I am thinking about a number from 1 to 20.')
for guesses in range (1, 7):
    print ('Take a guess')
    guess= int (input ('>'))
    if guess < secret_number:
        print ('This number is too low')
    elif guess > secret_number:
            print ('This number is too high')
    else:
        break

if guess == secret_number:
    print ('Good job, you got it in ' +str(guesses)+ ' guesses')
else :
    print ('Nope the number was' + str(secret_number))
