number1 = int(input('Введите число: '))
number2 = int(input('Введите еще 1 число: '))
operation = input('Введите знак: + , - , * , :')
if operation == '+':
    print(number1 + number2)
elif operation == '-':
    print(number1 - number2)
elif operation == ':':
    if number2 == 0:
        print('Нельзя делить на ноль')
    else:
        print(number1 / number2)
else:
    print(number1 * number2)