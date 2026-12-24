logo = r"""
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|
"""


def add(n1, n2):
    return n1 + n2

#result=add
#print(result(2,5))

def sub(n1,n2):
    return n1-n2

def mul(n1,n2):
    return n1*n2

def div(n1,n2):
    return n1/n2

#create dictionary and add these 4 functions into th dictionary as values
operations={
    "+":add,
    "-":sub,
    "*":mul,
    "/":div
}
#multiply 4*8 using the dictionary operations
#print(operations["*"](4,8))
#print(operations["/"](55,5))
#print(operations["-"](15,5))
#print(operations["+"](55,4))

def calci():
    print(logo)
    num1= int(input("Enter the 1st number :\n"))
    should_continue=True
    while should_continue:
        operator=input("Pick an operation(+,-,*,/):\n")
        num2 = int(input("Enter the 2st number :\n"))

        answer=operations[operator](num1,num2)
        print(f"{num1} {operator} {num2} = {answer}")

        choice=input(f"Type 'Y' to continue calculating with {answer}. Type 'N' to start with new calculator.").upper()

        if choice=="Y":
            num1=answer
        else:
            should_continue=False
            calci()

calci()