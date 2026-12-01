nume = float(input('Enter the numerator: '))
denom = float(input('Enter the demominator: '))

try:
    result = nume/denom
    print(f'{nume} ÷ {denom} = {result}')
except ZeroDivisionError:
    print('Can\'t divide by zero - please try a non-zero denominator.')