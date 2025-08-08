
oparetors = {
    "1. Addition":"(+)",
    "2. Subtraction":"(-)",
    "3. Division":"(/)",
    "4. Multiplication":"(*)",
    "5. Power":"(^)",
    "0. Exit":"",
}

# (Addition)============
def Addition(a,b):
    print(f"Your Result {round((a + b), 2)}")

# (Subtraction)=========
def Subtraction(a,b):
    print(f"Your Result {round((a - b), 2)}")

# (Division)============
def Division(a,b):
    if b == 0:
        print("Error: Cannot divide by zero!")
    else:
        print(f"Your Result {round((a / b), 2)}")

# (Multiplication)======
def Multiplication(a,b):
    print(f"Your Result {round((a * b), 2)}")

# (Power)===============
def to_Power(a,b):
    print(f"Your Result {round((a ** b), 2)}")


while True:
    print("\n============= 🐍 Python Calculator 🐍 =============")
    for name, opa in oparetors.items():
        print(f"{name: <12} {opa}")

    takeInput = input("Enter your option: ").title()
    
    if takeInput in ["+", "-", "/", "*", "^", "Exit", "1", "2", "3", "4", "5", "0"]:

        if takeInput in ["Exit", "0"]: # For Exit
            print("Calculator closed. Goodbye!")
            break # Exit
        print(f"Your  Action {takeInput}")

        calcu_1 = float(input("Enter 1st num "))
        calcu_2 = float(input("Enter 2nd num "))

        if takeInput in ["+", "1"]:
            Addition(calcu_1, calcu_2)
        elif takeInput in ["-", "2"]:
            Subtraction(calcu_1, calcu_2)
        elif takeInput in ["/", "3"]:
            Division(calcu_1, calcu_2)
        elif takeInput in ["*", "4"]:
            Multiplication(calcu_1, calcu_2)
        elif takeInput in ["^", "5"]:
            to_Power(calcu_1, calcu_2)
        else:
            print(f"❌ {takeInput} Not found!")

    else:
        print(f"❌ {takeInput} Not found!")

