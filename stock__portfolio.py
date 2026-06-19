
stock_name = {"tcs": 2200, "infosys": 1200, "wipro": 200, "bse": 3900}
print("--- Stock Portfolio Tracker Started ---")
print("(Type 'no' at any company prompt to close the program)\n")
while True: 
    stock = input("Enter your preferred first company: ").lower()
    if stock == "no":
        print("Portfolio closed..")
        break
    quantity = int(input("Enter the quantity of stocks you wanna buy: "))
    second_stock = input("Enter the other target company: ").lower()
    if second_stock == "no":
        print("Portfolio closed..")
        break
    second_quantity = int(input("Enter the quantity of stocks you wanna buy: "))
    if stock in stock_name and second_stock in stock_name: 
        price1 = stock_name[stock]
        price2 = stock_name[second_stock] 
        total = (price1 * quantity) + (price2 * second_quantity)
        print(f"Total investment value for both: {total}\n")  
        with open("portfolio.txt", "a") as file:
            file.write(f"Stocks: {stock.upper()} ({quantity} qty), {second_stock.upper()} ({second_quantity} qty) | Total: {total}\n")
            print("-> Data successfully saved to portfolio.txt\n")         
    else:     
        print("Error: One or both target companies you wanted are not available..\n")
        print("Please try again with available stocks (tcs, infosys, wipro, bse).\n")