total = 0
expenses = []
numExpenses = int(input("Enter # of expenses: "))

for i in range(numExpenses):
    expenses.append(float(input('Enter an expenses: ')))

total = sum(expenses)

print('You spent $', total, sep='')