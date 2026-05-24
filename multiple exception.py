try:
    num1, num2 = map(int, input("Enter two numbers separated by comma: ").split(","))

    result = num1 / num2
    print("Result =", result)

except ZeroDivisionError:
    print("Division by zero is error !!")

except SyntaxError:
    print("Comma is missing. Enter numbers separated by comma like this 1, 2")

except:
    print("Wrong input")

else:
    print("No exceptions")

finally:
    print("This will execute no matter what")

