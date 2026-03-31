import random

while True:  # 🔁 controls full game restart
    computer_number = random.randint(1, 10)

    while True:  # 🎯 guessing
        try:
            user_input = int(input('Guess the number between 1 and 10: '))
        except ValueError:
            print('invalid input')
            continue

        if user_input > computer_number:
            print("Too high")
            
        elif user_input < computer_number:
            print("Too low")
            
        else:
            print('correct answer')
            break   # exit guessing 

    # 🔁 ask to continue
    choice = input("Do you want to play again? (yes/no): ").lower()

    if choice != 'yes':
        print("Thanks for playing!")
        break   # exit outer 