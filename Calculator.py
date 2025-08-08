
oparetors = {
    "1. Addition":"(+)",
    "2. Subtraction":"(-)",
    "3. Division":"(/)",
    "4. Multiplication":"(*)",
    "5. Power":"(^)",
    "0. Exit":"",
}

# (Addition)============
def calcu__lation1(a,b):
    print(f"Your Result {round((a + b), 2)}")

# (Subtraction)=========
def calcu__lation2(a,b):
    print(f"Your Result {round((a - b), 2)}")

# (Division)============
def calcu__lation3(a,b):
    if b == 0:
        print("Error: Cannot divide by zero!")
    else:
        print(f"Your Result {round((a / b), 2)}")

# (Multiplication)======
def calcu__lation4(a,b):
    print(f"Your Result {round((a * b), 2)}")

# (Power)===============
def calcu__lation5(a,b):
    print(f"Your Result {round((a ** b), 2)}")


while True:
    print("\n============= 🐍 Python Calculator 🐍 =============")
    for name, opa in oparetors.items():
        print(f"{name: <12} {opa}")

    takeInput = input("Enter your option: ").title()
    
    if takeInput in ["+", "-", "/", "*", "^", "Exit", "1", "2", "3", "4", "5", "0"]:

        if takeInput in ["Exit", "0"]:
            print("Calculator closed. Goodbye!")
            break
        print(f"Your  Action {takeInput}")

        calcu_1 = float(input("Enter 1st num "))
        calcu_2 = float(input("Enter 2nd num "))

        if takeInput in ["+", "1"]:
            calcu__lation1(calcu_1, calcu_2)
        elif takeInput in ["-", "2"]:
            calcu__lation2(calcu_1, calcu_2)
        elif takeInput in ["/", "3"]:
            calcu__lation3(calcu_1, calcu_2)
        elif takeInput in ["*", "4"]:
            calcu__lation4(calcu_1, calcu_2)
        elif takeInput in ["^", "5"]:
            calcu__lation5(calcu_1, calcu_2)
        else:
            print(f"❌ {takeInput} Not found!")

    else:
        print(f"❌ {takeInput} Not found!")