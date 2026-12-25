def sum(num1, num2):
    if isinstance(num1, int) and isinstance(num2, int):
        return (num1+num2)
    else:
        print("there was an error")
        exit(1)


if __name__ == "main":
    num1 = input("enter the first number")
    num2 = input("Enter the second number")
    print(sum(num1, num2))