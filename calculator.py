
# simple calculter
def user_numbers():
    
    while True:
        try:
            number1=float(input("enter number 1 "))
            number2=float(input("enter number 2 "))
            break
        except ValueError:
            print('plase enter a valid  number')
    return number1 ,number2

def operation():
    choices=['+','-','*','/']
    while True:
        operator=input("enter operation ")
        if operator not in choices:
            print('plase add valid opeartor')
        else:
            break
    return operator 
def calculter():
    while True:
        number1, number2 = user_numbers()
        operator=operation()
        if operator=='+':
            result=number1+number2
            print(f"{number1} {operator} {number2}")
            print(f"Result: {result}")
        elif operator=='-':
            result=number1-number2
            print(f"{number1} {operator} {number2}")
            print(f"Result: {result}")
        elif operator=='*':
            result=number1*number2
            print(f"{number1} {operator} {number2}")
            print(f"Result: {result}")
        elif operator=='/':
            if number2==0:
                print('Cannot divide by zero')
            else:
                result=number1/number2
                print(f"{number1} {operator} {number2}")
                print(f"Result: {result}")
                
        while True:
            userchice=input('you went other calcultions y/n ')
            if userchice=='y':
                break
            elif userchice=='n':
              break
            else:
                print( "enter y or n")
        if userchice=='y':
            continue
        elif userchice=='n':
            print("thnk you!!!")
            break
calculter()
