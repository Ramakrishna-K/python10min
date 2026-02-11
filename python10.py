
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def divd(a,b):
    if b == 0:
        print("can't be devid by 0")
    
    return a/b

while True:
    print("\n1.Add 2.Sub 3.Mul 4.Div 5.Exit")
    choice = input("choice = ")
    
    if choice == "5":
        print("Exit here")
        breack
    a = int(input("enter the number here: "))
    b = int(input("enter the number here: "))
    
    if choice == "1":
        print("a + b = ",add(a,b))
    elif choice == "2":
        print("a - b = ",sub(a,b))   
    elif choice == "3":
        print("a * b = ",mul(a,b))
    elif choice == "4":
        print("a % b = ",divd(a,b))
        
    
    