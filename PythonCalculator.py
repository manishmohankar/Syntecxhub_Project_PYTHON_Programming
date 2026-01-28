
def add(num1,num2):
    return num1+num2

def subtract(num1,num2):
    return num1-num2

def multiply(num1,num2):
    return num1*num2

def divide(num1,num2):
    if num2==0:
        return "Cannot divide by Zero"
    return num1/num2

while True:
    print("MENU")
    print("1.ADD")
    print("2.SUBTRACT")
    print("3.MULTIPLY")
    print("4.DIVIDE")
    print("5.QUIT")

    user_input=int(input("Enter your Choice:"))
    if user_input==5:
        break
    if user_input not in [1,2,3,4,5]:
        print("Please enter a valid input")
        continue

    num1=float(input("Enter First Number:"))
    num2=float(input("Enter Second Number:"))
    if user_input==1:
       print("Result:",add(num1,num2))
    elif user_input==2:
       print("Result:",subtract(num1, num2))
    elif user_input==3:
       print("Result:", multiply(num1, num2))
    elif user_input==4:
       print("Result:", divide(num1, num2))



