print("PJrExpenseTracker~. follow where your money goes!")

def deficit(num):
    if num > budget:
        print("be careful!. you are in deficit")
    else:
        pass

c = "USD"

while True:
    budgetorno = input("do you have a budget? yes or no: ")
    if budgetorno == "yes":
        budget = int(input("enter your monthly budget(USD): "))
        print(f"total budget: {budget} {c}")
        total = 0
        while True:
            othername = input("enter expense name:")
            if othername != "exit":
                other = int(input("expense amount: "))
                if other != 0000:
                    total += other
                    print(othername, ":", other, c)
                    budbalance = budget - total
                    print("total spent:", total, c, "budget balance:", budbalance, c)
                    deficit(total)
                else:
                    print("this month total expenses:", total, c, "final budget balance for this month:", budbalance, c)
                    break
            else:
                print("this month total expenses:", total, c, "final budget balance for this month:", budbalance, c)
                break

    elif budgetorno == "no":
        total = 0
        while True:
            othername2 = input("enter expense name:")
            if othername2 != "exit":
                other2 = int(input("expense amount: "))
                if other2 != 0000:
                    total += other2
                    print(othername2, ":", other2, "total spent:", total, c)
                else:
                    print("this month total expenses:", total, c)
                    break
            else:
                print("this month total expenses:", total, c)
                break
