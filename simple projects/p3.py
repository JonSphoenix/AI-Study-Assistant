

# ask user to choose r/p/s
# use try and except for error handling 
# computers choice
# if look to see if the user choice is = to computer choice
#ask the user if he wants to continue or not

import random

choices = ['r','p','s']

while True:
    user_input = input('choose: rock, paper, or scissor (r/p/s): ').lower()
    if user_input not in choices:
        print('invlaid choice')
        continue

    computer_choice = random.choice(choices)


    if user_input == 'r' and computer_choice == 'p':
        print(f'you chose {user_input} computer chose {computer_choice}, You lose')
                
    elif user_input == 'p' and computer_choice == 'r':
        print(f'you chose {user_input} computer chose {computer_choice}, You win')
                
    elif user_input == 'r' and computer_choice == 's':
        print(f'you chose {user_input} computer chose {computer_choice}, You win')
                
    elif user_input == 's' and computer_choice == 'r':
            print(f'you chose {user_input} computer chose {computer_choice}, You lose')
            
    elif user_input == 'p' and computer_choice == 's':
        print(f'you chose {user_input} computer chose {computer_choice}, You lose')
                
    elif user_input == 's' and computer_choice == 'p':
        print(f'you chose {user_input} computer chose {computer_choice}, You win')
                
    else:
        print(f'you chose {user_input} and computer chose {computer_choice}, its a TIE.')
        
    cont_or_not = input('do you want to continue or not? (y/n)').lower()
    if cont_or_not == 'n':
        break
        
