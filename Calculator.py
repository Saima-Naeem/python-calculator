#
#    Calculator Program
#


#-------------------------------------

def menu():
    print("1. Enter an expression(number operator number)")
    print("2. Quit the program.")
    
#--------------------------------------------
def meth1():
    expression = input("Enter the expressions: ")
    parts = expression.split()

    if len(parts) != 3:
        print("ERROR: Invalid expression.")
        return
    
    num1 = float(parts[0])
    operator = parts[1]
    num2 = float(parts[2])
    
    if operator == "+":
        answer = num1 + num2
        print("The answer is", answer)
    elif operator == "-":
        answer = num1 - num2
        print("The answer is", answer)
    elif operator == "*":
        answer = num1 * num2
        print("The answer is", answer)
    elif operator == "/":
        if num2 == 0:
            print("ERROR: Cannot divide by zero.")
        else:
            answer = num1 / num2
            print("The answer is", answer)
    else:
        print("ERROR: Invalid operator.")


#--------------------------------------------
def main():
    while (True):
        menu()
        option = str(input("Enter an option: "))
        if (option == "1"):
            meth1 ()   
        elif (option == "2"):
            break
        else:
            print("ERROR: please reenter your option.")
#---------------------------------------------
main()        # this is your fuction call



