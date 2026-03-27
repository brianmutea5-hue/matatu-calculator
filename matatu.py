
# 1. VARIABLES & DATA TYPES

app_name = "Nairobi Matatu Fare Calculator"   # str
version = 1.0                                  # float
max_passengers = 14                            # int
is_running = True                              # bool

print(f"=== {app_name} {version} ===\n")


# 2. LISTS — storing route names

routes = [
    "CBD - Westlands",
    "CBD - Eastlands",
    "CBD - Lang'ata",
    "CBD - Rongai",
    "CBD - Kitengela"
]


# 3. DICTIONARY — base fares per route (KES)

base_fares = {
    "CBD - Westlands": 50,
    "CBD - Eastlands": 40,
    "CBD - Lang'ata": 60,
    "CBD - Rongai": 100,
    "CBD - Kitengela": 150
}


# 4. FUNCTIONS — reusable blocks of logic

def display_routes(route_list):
    """Print all available routes with numbering."""
    print("Available routes:")
    for index, route in enumerate(route_list, start=1):
        print(f"  {index}. {route}")
    print()


def get_fare_multiplier(time_of_day):
    """
    Return a fare multiplier based on time of day.
    Demonstrates: if / elif / else
    """
    if time_of_day == "peak":
        return 1.5    # 50% surge during rush hour
    elif time_of_day == "off-peak":
        return 1.0    # normal fare
    elif time_of_day == "late-night":
        return 1.8    # late night premium
    else:
        return 1.0    # default to normal


def get_discount(passenger_type):
    """
    Return a discount percentage based on passenger type.
    Demonstrates: conditionals + return values
    """
    if passenger_type == "student":
        return 0.20   # 20% discount
    elif passenger_type == "senior":
        return 0.15   # 15% discount
    elif passenger_type == "child":
        return 0.50   # 50% discount
    else:
        return 0.0    # no discount for regular passengers


def calculate_fare(base, multiplier, discount):
    """Calculate final fare after multiplier and discount."""
    surged_fare = base * multiplier
    discount_amount = surged_fare * discount
    final_fare = surged_fare - discount_amount
    return round(final_fare, 2)



# 5. MAIN PROGRAM — ties everything together
#    Demonstrates: while loop, user input, 
#    type conversion, string methods

def main():
    print("Welcome! Calculate your matatu fare.\n")

    while True:
        # --- Show routes using our function ---
        display_routes(routes)

        # --- Get route choice ---
        try:
            choice = int(input("Pick a route number (1-5): "))
            if choice < 1 or choice > len(routes):
                print("Invalid choice. Try again.\n")
                continue
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        selected_route = routes[choice - 1]
        base_fare = base_fares[selected_route]
        print(f"\nYou selected: {selected_route}")
        print(f"Base fare: KES {base_fare}")

        # Get time of day 
        print("\nTime of day options: peak, off-peak, late-night")
        time_input = input("Enter time of day: ").strip().lower()
        multiplier = get_fare_multiplier(time_input)

        # Get passenger type 
        print("\nPassenger types: regular, student, senior, child")
        passenger_input = input("Enter passenger type: ").strip().lower()
        discount = get_discount(passenger_input)

        # --- Calculate and display ---
        final = calculate_fare(base_fare, multiplier, discount)

        print("\n" + "-" * 40)
        print(f"  Route      : {selected_route}")
        print(f"  Base fare  : KES {base_fare}")
        print(f"  Time       : {time_input} (x{multiplier})")
        print(f"  Passenger  : {passenger_input} ({int(discount * 100)}% off)")
        print(f"  TOTAL FARE : KES {final}")
        print("-" * 40)

        # --- Ask to continue (while loop control) ---
        again = input("\nCalculate another fare? (yes/no): ").strip().lower()
        if again != "yes":
            print("\nSafe travels! Kwa heri. 🚌")
            break

    print()


# 6. ENTRY POINT — standard Python pattern

if __name__ == "__main__":
    main()
