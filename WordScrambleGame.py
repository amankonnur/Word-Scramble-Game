import random

words  = ['programming','compiler','habitat','microsoft','algorithm','structure']

w = random.choice(words)

word = list(w)

random.shuffle(word)

print(f"Guess the Given Scrambled Word : {''.join(word)}")
guess = input()
if guess.isalpha():
    guesses = 1
    while guesses<=3:
        if  guess.isalpha():
            if guess == w:
                print(f'You Guessed Correct')
                break
            else:
                print('Wrong answer guess again')
                guess = input()
                guesses += 1
        else:
            print('Enter only in Characters')
            guess = input()
            guesses += 1
    if guesses >= 3:
        print(f"You Guessed Wrong , The right answer is {w}")
else:
    print('Enter only in Characters')
    guess = input()
    if guess.isalpha():
        guesses = 1
        while guesses <= 2:
            if guess.isalpha():
                if guess == w:
                    print(f'You Guessed Correct')
                    break
                else:
                    print('Wrong answer guess again')
                    guess = input()
                    guesses += 1
            else:
                print('Enter only in Characters')
                guess = input()
                guesses += 1
        if guesses > 3:
            print(f"You Guessed Wrong , The right answer is {w}")