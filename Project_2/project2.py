'''
Project 2 - Hotel Reservation System (Part 2) - Spring 2026
Author: Maxwell Tucker - mstucker

This program created and displays hotel reservations for different room types,
applies age-based discounts and tax. It keeps a list of all reservations,
lets the user view them, and can save/load the reservations to/from a file   

I have neither given or received unauthorized assistance on this assignment.
Signed: Maxwell Tucker
'''

def determine_standard_rate(room_type):
    '''
    Returns the standard nightly rate for the room type passed as an argument.
    Uses a dictionary that maps each room type to its rate (float).
    '''

    room_rates = {"single": 100.00, "double": 125.00, "king": 150.00, "suite": 200.00}
    standard_rate = room_rates[room_type]
    return standard_rate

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

def calculate_reservation_total(room_type, nights, age):
    '''
    Calculates and returns the total cost of the reservation based on room type,
    number of nights, and age of user. The standard rate of the room type is
    discounted based on age, multiplied by number of nights, and a 6% sales
    tax is added.
    '''
    
    standard_rate = determine_standard_rate(room_type)
    nightly_rate = calculate_discounted_rate(standard_rate, age)
    subtotal = nights * nightly_rate
    total_cost = subtotal + subtotal * 0.06
    return total_cost

def create_reservation():
    '''
    Asks user for first and last name, room type, number of nights, and age of user,
    then calculates and prints the total cost of the reservation. No parameters.
    Returns a list holding the reservation.
    '''

    available_room_types = ["single", "double", "king", "suite"]

    print("--------------------------------------------------------------------")
    print()
    print("Creating new reservation...")
    first_name = input("What is the guest's first name? ")
    last_name = input("What is the guest's last name? ")
    room_type = input("What type of room (single, double, king, suite)? ")
    while room_type not in available_room_types:
        room_type = input("Invalid room type. Please reenter: ")
    number_of_nights = int(input("How many nights? "))
    guest_age = int(input("What is the age of the primary guest? "))
    print()

    total_cost = calculate_reservation_total(room_type, number_of_nights, guest_age)
    print(f"The cost of this reservation for {first_name} {last_name} is ${total_cost:.2f}.")
    print()
    print("--------------------------------------------------------------------")

    reservation = [first_name, last_name, room_type, number_of_nights, guest_age]
    return reservation

def view_reservations(all_reservations):
    '''
    Prints every reservation in the all_reservations.
    '''

    print("Current reservations:")
    print()
    for reservation in all_reservations:
        print(f"Guest: {reservation[0]} {reservation[1]} (age {reservation[4]})")
        print(f"Room type: {reservation[2]}")
        print(f"Number of nights: {reservation[3]}")
        print()

def save_reservations(all_reservations):
    '''
    Saves the reservation in the list passed as an argument to reservations.txt,
    one reservation per line with the values separated by spaces. Overwrites
    the file if it already exists.
    '''

    try:
        with open("reservations.txt", "w") as saved_reservations:
            for reservation in all_reservations:
                saved_reservations.write(reservation[0] + " " + reservation[1] + " " + reservation[2] 
                                         + " " + str(reservation[3]) + " " + str(reservation[4]) + "\n")
        print("Data is saved successfully.")                              
    except:
        print("There was an error saving the data.")

def load_reservations():
    '''
    Reads the reservations from the reservations.txt and stores each one in a
    new master list. No parameters needed. Returns the new list, or an empty
    list if there was an error reading the file.
    '''

    loaded_reservations = []
    try:
        with open("reservations.txt", "r") as saved_reservations:
            for line in saved_reservations:
                reservation_data = line.split()
                reservation = [reservation_data[0], reservation_data[1], reservation_data[2], 
                               int(reservation_data[3]), int(reservation_data[4])]
                loaded_reservations.append(reservation)
            print("Data loaded successfully")
            return loaded_reservations
    except:
        print("There was an error loading the data.")
        return []

def print_menu():
    '''
    Prints the menu option. No parameters needed and does not return value.
    '''

    print()
    print("Select an option from the following menu:")
    print("1. Create a reservation")
    print("2. View reservations")
    print("3. Save reservations")
    print("4. Load reservations")
    print("5. Exit the program")

def main():
    '''
    Prints a welcome message, then displays a menu, reads the user's selection,
    and does the selection until the user chooses to exit. Keeps all reservations
    in a list of lists. No parameters needed and does not return a value. 
    '''

    print("Welcome to the Python hotel reservation system.")
    all_reservations = []

    selection = 0

    while selection != 5:
        print_menu()
        selection = int(input("What is your selection? "))

        if selection == 1:
            reservation = create_reservation()
            all_reservations.append(reservation)
        elif selection == 2:
            view_reservations(all_reservations)
        elif selection == 3:
            save_reservations(all_reservations)
        elif selection == 4:
            all_reservations = load_reservations()
        elif selection == 5:
            print("Now exiting program. Thanks for visiting!")
        else:
            print("Invalid choice. Please try again.")

# Call main like this to keep Web-CAT happy:
if __name__ == '__main__':
    main()