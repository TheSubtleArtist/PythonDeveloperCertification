def sum(num1, num2):
    try:
        print(num1 + num2)
    except:
        print("There was some sort of error")

if __name__ == "main":
    num1 = input("enter the first number")
    num2 = input("Enter the second number")
    print(sum(num1, num2))