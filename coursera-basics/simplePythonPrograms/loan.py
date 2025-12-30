#Get the loan details 

moneyOwed = float(input("How much money do you owe, in dollars?\n")) # $50,000
apr = float(input('What is the annual percentage rate?\n')) # 3%
payment = float(input("what will your monthly payment be in dollars\n")) # $1000
months = int(input('How many months do you want to see results for?\n')) # 24


# Divide apr by 100 to make it a pecent, then divide by 12 to make monthly
monthlyRate = apr/100/12

for i in range(months):
    # Add in interest 
    interestPaid = moneyOwed * monthlyRate
    moneyOwed = moneyOwed + interestPaid

    if (moneyOwed - payment < 0):
        print("the last payment is", moneyOwed)
        print('You paid off the loan in', i+1, 'months')

    # Make payment
    moneyOwed = moneyOwed - payment

    # Print the results after this month
    print('Paid', payment, 'of which', interestPaid, 'was interest', end=' ')
    print('Now I owe, money', moneyOwed)