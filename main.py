# we have a mult table, we input the beginning, the ending, operator


def addition(start, stop):
    for operand2 in range(1, stop+1):
        print(f"{start} + {operand2} = {start + operand2}")
        
def subtraction(start, stop):
    for operand2 in range(1, stop+1):
        print(f"{start} - {operand2} = {start - operand2}")
        
def multiplication(start, stop):
    for operand2 in range(1, stop+1):
        print(f"{start} * {operand2} = {start * operand2}")
        
def division(start, stop):
    for operand2 in range(1, stop+1):
        print(f"{start} / {operand2} = {start / operand2}")

def mult_table(start, stop, operator):
    if operator == "+":
        addition(start, stop)
    elif operator == "-":
        subtraction(start, stop)
    elif operator == "*":
        multiplication(start, stop)
    else:
        division(start,stop)

print("Hello, welcome to operator table automator")
print("Put in the number you want the table to be about (Start),\nThe number you want the table to stop at (Stop)\nThe operator you want (+,/,-,*)")
print("\n")


answer = ""
while answer != "n":
    start_num = input("Start: ")
    while not start_num.isdigit():
        print("Put in a valid number")
        start_num = input("Start: ")

    stop_num = input("Stop: ")
    while not stop_num.isdigit():
        print("Put in a valid number")
        stop_num = input("Start: ")

    operator = input("Operator: ")
    while not operator in ["*", "-", "/", "+"]:
        print("operator must be (+,/,-,*)")
        operator = input("Operator: ")
        
    
    mult_table(int(start_num), int(stop_num), operator)
    
    answer = input("Press (N) if you want to exit, or (Enter) if you want to continue: ").lower()
    print()

print("Bye!")

    
        

