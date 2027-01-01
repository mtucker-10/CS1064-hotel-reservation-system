'''
Project 1 - Hotel Reservation System (Part 1) - Spring 2026
Author: Maxwell Tucker - mstucker

This program creates hotel reservations, applies age-based discounts,
and calculates the total cost of the stay including tax.

I have neither given or received unauthorized assistance on this assignment.
Signed: Maxwell Tucker
'''

def calculate_discounted_rate(standard_rate, age):
    '''
    Calculates and returns the nightly rate based on the standard nightly rate and the 
    guest's age. A 10% discount is applied if age < 22 and a 15% discount is applied if
    age > 64. Otherwise, the standard rate is returned. 
    '''
   
    if age < 22:
        discounted_rate = standard_rate * 0.90
    elif age > 64:
        discounted_rate = standard_rate * 0.85
    else:
        discounted_rate = standard_rate

    return discounted_rate

def calculate_reservation_total(nights, age):
    '''
    Calculates and returns the total cost of the reservation based on the number
    of nights and the age of the guest. Standard nightly rate of $120 is discounted
    based on the age, multiplied by the number of nights, and then a 6% sales tax.
    '''

    standard_rate = 120
    nightly_rate = calculate_discounted_rate(standard_rate, age)
    subtotal = nights * nightly_rate
    total_cost = subtotal + subtotal * 0.06
    return total_cost

def create_reservation():
    '''
    Asks the user for the guest's first and last name, number of nights, and the age
    of the guest, then calculates and prints the total cost of the reservation.
    No parameters needed and does not return a value
    '''
    
    print("--------------------------------------------------------------------")
    print()
    print("Creating new reservation...")
    first_name = input("What is the guest's first name? ")
    last_name = input("What is the guest's last name? ")
    number_of_nights = int(input("How many nights? "))
    guest_age = int(input("What is the age of the primary guest? "))
    print()

    total_cost = calculate_reservation_total(number_of_nights, guest_age)
    print(f"The cost of this reservation for {first_name} {last_name} is ${total_cost:.2f}.")
    print()
    print("--------------------------------------------------------------------")

def print_menu():
    '''
    Prints the menu options. No parameters needed
    '''
    print()
    print("Select an option from the following menu:")
    print("1. Create a reservation")
    print("2. Exit the program")

def main():
    '''
    Prints a welcome message, then displays the menu, reads the user's selection,
    and does the selection until the user chooses to exit. No parameters needed and 
    does not return a value
    '''
    print("Welcome to the Python hotel reservation system!")
    selection = 0

    while selection != 2:
        print_menu()
        print()
        selection = int(input("What is your selection? "))

        if selection == 1:
            create_reservation()
        elif selection == 2:
            print("Now exiting program. Thanks for visiting!")
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()