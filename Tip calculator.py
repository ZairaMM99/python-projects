print("Welcome to the tip calculator!")
total = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15?"))
people = int(input("How many people to split the bill?"))
total_tip = ((total * tip)/100)/ people 
total_person = round((total / people)  + total_tip, 2)
print("Each person should pay: $" + str(total_person))