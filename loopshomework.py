#define muffins and cupcakes in stock    
m = 10
c = 10

while m > 0 or c > 0:
#these print the current stock (makes it easier for the customer to see how many muffins/cupcakes are in stock). also ms/cs = muffins sold/cupcakes sold.
    print(f'There are {m} muffins in stock.')
    print(f'There are {c} cupcakes in stock.')

    ms = int(input('How many muffins would you like to buy? '))
    cs = int(input('How many cupcakes would you like to buy? '))

#when the store is done selling input '0' and the loop will break, but only if the input for BOTH muffins and cupcakes are zero
    if ms == 0 and cs == 0:
        break

#if the user inputs more muffins/cupcakes than there are in stock the program will clarify that there is only x amount of muffins/cupcakes in stock, if muffins or cupcakes are out of stock then it will state out of stock
    if ms <= m:
        m = m - ms
    else:
        if m == 0:
            print('Muffins are out of stock!')
        else:
            print(f'There are only {m} muffins in stock!')
    if cs <= c:
        c = c - cs
    else:
        if c == 0:
            print('Cupcakes are out of stock!')
        else:
            print(f'There are only {c} cupcakes in stock!')

#once the loop is broken it will tell us how many muffins/cupcakes are left.
print('The store is closed!')
print(f'muffins: {m} cupcakes: {c}')
