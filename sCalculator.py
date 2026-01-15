def calculator():
    print('This is a simple calculator.')

    while True:
        print('Select options')
        print('1 = add')
        print('2 = subtract')
        print('3 = multiply')
        print('4 = divide')
        print('5 = exit')

        choice = input(':')

        if choice == "5":
            break


        elif choice in ('1', '2', '3', '4'):
            num1 = float(input('Enter your first number:'))
            num2 = float(input('Enter your second number:'))



            if choice == '1':
                result = num1 + num2
                print(num1, '+', num2, '=', result)
            elif choice == '2':
                result = num1 - num2
                print(num1, '-', num2, '=', result)
            elif choice == '3':
                result = num1 * num2
                print(num1, '*', num2, '=', result)
            elif choice == '4':
                if num2 != 0:
                    result = num1 / num2
                    print(num1, '/', num2, '=', result)
                else:
                    print("Error: Division by zero is not allowed.")
calculator()
