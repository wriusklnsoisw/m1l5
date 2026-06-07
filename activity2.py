expense = int(input('enter how much you payed for the oranges'))
revenue = int(input('enter how much you sold the oranges for'))

if revenue > expense:
    print('you are on a profit of',revenue - expense)
else:
    print('you are on a loss of',expense - revenue)


