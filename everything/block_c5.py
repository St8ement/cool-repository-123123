p1 = input('rock/paper/scissors: ')
p2 = input('rock/paper/scissors: ')
v = ['rock', 'paper', 'scissors']

if p1 not in v or p2 not in v:
    print('invalid move')
elif p1==p2:
    print('draw')
elif (p1 == "rock" and p2 == "scissors") or (p1 == "scissors" and p2 == "paper") or (p1 == "paper" and p2 == "rock"):
    print('player 1 wins')
else:
    print('player 2 wins')