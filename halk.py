print("Welcome to the Bill Splitter App!")

again = "y"

while again.lower() == "y":

    bill_amount = float(input("\nEnter total bill amount: "))
    number_of_people = int(input("Enter number of people: "))
    tip_percentage = int(input("Enter tip percentage (0/5/10/15/20): "))

    if number_of_people <= 0:
        print("\nError: Number of people must be greater than 0.")

    elif bill_amount < 0:
        print("\nError: Bill amount cannot be negative.")

    elif tip_percentage < 0:
        print("\nError: Tip percentage cannot be negative.")

    else:
        tip_amount = bill_amount * tip_percentage / 100

        final_bill = bill_amount + tip_amount

        each_person_pay = final_bill / number_of_people

        print("\nTip Amount: ₹", tip_amount)
        print("Final Bill (with Tip): ₹", final_bill)
        print("Each person should pay: ₹", each_person_pay)

    again = input("\nWould you like to calculate another bill? (y/n): ")

print("\nThank you for using the Bill Splitter App!")