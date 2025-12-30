import random

computerChoice =  (random.choice(['paper','rock', 'scissors'])).upper()
userChoice  = (input('Do you want - rock, paper, or scissors?\n')).upper()

#Converts all lowercase characters in a string into uppercase characters 
choice1 = ('rock').upper()
choice2 = ('paper').upper()
choice3 = ('scissors').upper()

if computerChoice == userChoice:
    print("IT'S A TIE!!!\n"+ 'Player chooses: ' + userChoice  + '\nComputer chooses: ' + computerChoice)
elif userChoice == choice1 and computerChoice == choice3:
    print('You WIN!!!\n' + 'Player chooses: ' + userChoice  + '\nComputer chooses: ' + computerChoice)
elif userChoice == choice2 and computerChoice == choice1:
    print('You WIN!!!\n' + 'Player chooses: ' + userChoice  + '\nComputer chooses: ' + computerChoice)
elif userChoice == choice3 and computerChoice == choice2:
    print('You WIN!!!\n' + 'Player chooses: ' + userChoice  + '\nComputer: ' + computerChoice)
else:
    print('You lose :(, Computer wins :D\n' + 'Player chooses: ' + userChoice  + '\nComputer chooses: ' + computerChoice)