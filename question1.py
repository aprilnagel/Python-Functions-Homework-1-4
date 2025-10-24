

def calculate_budget():
    print("=======Monthly Budget Calculator=======")
    
    income = int(input("What is your monthly income? "))
    rent = int(input("What is your rent? "))
    food = int(input("What is our monthly food expenses? "))
    ent = int(input("How much do you spend on entertainment? "))
    
    total = rent + food + ent
    remaining = income - total
    
    
    print("=====BUDGET SUMMARY=====")
    print(f"Monthly income: ${income}")
    print(f"Total Expenses: ${total}")
    print(f"Remaining Money: ${remaining}")
    
    if remaining < 0:
        print("You're overspending! Cut back on expenses.")
    elif remaining >= 50 and remaining <= 100:
        print("You're budget is tight. Be careful with spending.")
    elif remaining > 100:
        print("Great job! You have money left over!")
    
    

calculate_budget()
    