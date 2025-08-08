budgetlist = {}

def budgettracker(a, b):
    budgetlist[a] = b
    return

while True:
    hours_input = input("Number of hours worked this month: ")
    if hours_input.isdigit():
        hours = int(hours_input)
        break
    else:
        print("Enter a valid number.")

while True:
    income_input = input("Pay per hour: ")
    if income_input.isdigit():
        income = int(income_input)
        break
    else:
        print("Enter a valid number.")

while True:
    tax_input = input("Total amount taxed this month: ")
    if tax_input.isdigit():
        tax = int(tax_input)
        break
    else:
        print("Enter a valid number.")

totalpay = (hours * income) - tax

print(f"Your total pay out for the month is, £{totalpay:.2f}.")
while True:
    if 0 >= totalpay:
        break
    else:
        print(f"~~ £{totalpay:.2f} left ~~")
        budget = input("What do you want to budget \n(type 'done' when your finished): ")
        if budget == "done":
            break
        else:
            while True:
                budgetprice = float(input(f"How much do you want to budget into {budget}? "))
                totalpay = totalpay - budgetprice
                if -1 > totalpay:
                    totalpay = totalpay + budgetprice
                    print("You dont have enough money for that")
                else:
                    break
            budgettracker(budget,budgetprice)

print("~~ Budget List ~~")
for budget, price in budgetlist.items():
    print(f"   {budget.title()} £{price:.2f}")

