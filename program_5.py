#Week 3, Program 5 - Hot Dog
#Caiden Heinrichs
#02/06/26


subtotal = 0.0

#Ask user for hot dog choice
hotDogChoice = input("Would you like a hot dog (H), or chili dog (C)? ").lower()

#Add base hot dog price
if hotDogChoice == "h":
    subtotal += 3.5
elif hotDogChoice == "c":
    subtotal += 4.5

#Ask user if they want cheese
cheeseDesired = input("Do you want to add cheese? (Y/N) ").lower()

#Add the cost of cheese if desired
if cheeseDesired == "y":
    subtotal += 0.5

#Ask user if they want peppers
peppersDesired = input("Do you want to add peppers? (Y/N) ").lower()

#Add the cost of peppers if desired
if peppersDesired == "y":
    subtotal += 0.75

#Ask the user if they want grilled onions
grilledOnionsDesired = input("Do you want to add grilled onions? (Y/N) ").lower()

#Add the cost of grilled onions if desired
if grilledOnionsDesired == "y":
    subtotal += 1

#Calculate tax and total
tax = subtotal * 0.07
total = subtotal + tax

#Print subtotal, tax, and total
print("subtotal: $", format(subtotal, '.2f'))
print("tax: $", format(tax, '.2f'))
print("total: $", format(total, '.2f'))
