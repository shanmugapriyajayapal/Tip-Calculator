print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
print("Each person should pay : $")
tip_percent=tip/100
bill_calculate=tip_percent*bill
total_percent=bill_calculate+bill
Final_price_of_each=total_percent/people
print(round(Final_price_of_each,2))


