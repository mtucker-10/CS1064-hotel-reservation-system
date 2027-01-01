'''
Project 3 - Hotel Reservation System (Part 3) - Spring 2026
Author: Maxwell Tucker - mstucker

This program creates, displays, edits, and deletes hotel reservations.
Reservations are stored in a dictionary using unique reservation IDs. It 
calculates costs with age discounts and tax, and saves and loads a file.

I have neither given or received unauthorized assistance on this assignment.
Signed: Maxwell Tucker
'''

import random

def determine_standard_rate(room_type):
    '''
    Returns the standard nightly rate for the room type passed as an argument.
    Uses a dictionary that maps each room type to its rate (float).
    '''

    room_rates = {"single": 100.00, "double": 125.00, "king": 150.00, "suite": 200.0}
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

def get_new_reservation_id(all_reservations):
    '''
    Returns a random reservation ID that is not already a key in the
    all_reservations dictionary.
    '''

    reservation_id = "PHS-734-" + str(random.randint(100, 999))
    while reservation_id in all_reservations:
        reservation_id = "PHS-734-" + str(random.randint(100, 999))
    return reservation_id

def create_reservation(all_reservations):
    '''
    Asks user for first and last name, room type, number of nights, and age of user,
    then prints the total cost and a new reservation ID. Adds the reservation
    to the all_reservations dictionary and returns that dictionary.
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

    reservation_id = get_new_reservation_id(all_reservations)
    reservation = [first_name, last_name, room_type, number_of_nights, guest_age]
    all_reservations[reservation_id] = reservation

    total_cost = calculate_reservation_total(room_type, number_of_nights, guest_age)
    print(f"The cost of this reservation for {first_name} {last_name} is ${total_cost:.2f}.")
    print(f"The reservation ID is {reservation_id}")
    print()
    print("--------------------------------------------------------------------")

    return all_reservations

def view_reservations(all_reservations):
    '''
    Prints the ID and details of every reservation in the all_reservations
    dictionary. Does not return a value.
    '''

    print("Current reservations:")
    print()
    for reservation_id in all_reservations:
        reservation = all_reservations[reservation_id]
        print(f"Reservation ID: {reservation_id}")
        print(f"Guest: {reservation[0]} {reservation[1]} (age {reservation[4]})")
        print(f"Room type: {reservation[2]}")
        print(f"Number of nights: {reservation[3]}")
        print()

def edit_reservation(all_reservations):
    '''
    Prompts for a reservation ID and changes to that room type and number of nights
    in the all_reservations dictionary. Prints the updated cost. Returns the 
    dictionary unchanged if the ID is missing or updated as normal. 
    '''

    available_room_types = ["single", "double", "king", "suite"]

    reservation_id = input("Enter the reservation ID you wish to edit: ")
    if reservation_id not in all_reservations:
        print("That reservation ID does not exist.")
        return all_reservations

    print("Modifying reservation:")
    room_type = input("What type of room (single, double, king, suite)? ")
    while room_type not in available_room_types:
        room_type = input("Invalid room type. Please reenter: ")
    number_of_nights = int(input("How many nights? "))
    print()

    reservation = all_reservations[reservation_id]
    reservation[2] = room_type
    reservation[3] = number_of_nights
    all_reservations[reservation_id] = reservation

    total_cost = calculate_reservation_total(room_type, number_of_nights, reservation[4])
    print(f"The updated cost of this reservation is ${total_cost:.2f}.")

    return all_reservations

def delete_reservation(all_reservations):
    '''
    Prompts for an ID and deletes that reservation from the all_reservations
    dictionary. Returns the updated dictionary or the unchanged
    dictionary if the ID is missing. Prints a success or error message.
    '''

    reservation_id = input("Enter the reservation ID you wish to delete: ")
    if reservation_id not in all_reservations:
        print("That reservation ID does not exist.")
        return all_reservations

    all_reservations.pop(reservation_id)
    print("That reservation has been deleted.")
    return all_reservations

def save_reservations(all_reservations):
    '''
    Saves the all_reservations dictionary passed in to reservations.txt,
    one reservation per line with its ID first and values separated by spaces.
    Overwrites the file, prints a success or error message, and returns nothing.
    '''
    
    try:
        with open("reservations.txt", "w") as saved_reservations:
            for reservation_id in all_reservations:
                reservation = all_reservations[reservation_id]
                saved_reservations.write(reservation_id + " " + reservation[0] + " " + reservation[1] 
                                         + " " + reservation[2] + " " + str(reservation[3]) + " " 
                                         + str(reservation[4]) + "\n")
        print("Data is saved successfully.")
    except:
        print("There was an error saving the data.")

def load_reservations():
    '''
    Reads reservations.txt into a new dictionary mapping IDs to reservation
    lists, with nights and ages stored as integers. Takes no parameters.
    Prints a success or error message and returns the new dictionary
    or an empty dictionary if there was an error reading the file.
    '''

    loaded_reservations = {}
    try:
        with open("reservations.txt", "r") as saved_reservations:
            for line in saved_reservations:
                reservation_data = line.split()
                reservation_id = reservation_data[0]
                reservation = [reservation_data[1], reservation_data[2], reservation_data[3],
                               int(reservation_data[4]), int(reservation_data[5])]
                loaded_reservations[reservation_id] = reservation
        print("Data loaded successfully")
        return loaded_reservations
    except:
        print("There was an error loading the data.")
        return {}

def print_menu():
    '''
    Prints the menu options. No parameters and no return value. 
    '''

    print()
    print("Select an option from the following menu: ")
    print("1. Create a reservation")
    print("2. View reservations")
    print("3. Edit reservation")
    print("4. Delete reservation")
    print("5. Save reservations")
    print("6. Load reservations")
    print("7. Exit the program")

def main():
    '''
    Prints a welcome message, then displays a menu, reads the user's selection,
    and does the selection until the user chooses to exit. Keeps all reservations
    in a dictionary with reservation IDs as keys. Takes no parameters and
    does not return a value.
    '''
    print("Welcome to the Python hotel reservation system.")
    all_reservations = {}

    selection = 0

    while selection != 7:
        print_menu()
        selection = int(input("What is your selection? "))

        if selection == 1:
            all_reservations = create_reservation(all_reservations)
        elif selection == 2:
            view_reservations(all_reservations)
        elif selection == 3:
            all_reservations = edit_reservation(all_reservations)
        elif selection == 4:
            all_reservations = delete_reservation(all_reservations)
        elif selection == 5:
            save_reservations(all_reservations)
        elif selection == 6:
            all_reservations = load_reservations()
        elif selection == 7:
            print("Now exiting program. Thanks for visiting.")
        else:
            print("Invalid choice. Please try again.")

        
# Call main like this to keep Web-CAT happy:
if __name__ == '__main__':
    main()  