import sys

while True:
    try:
        # Get input as string first
        user_input = input('Enter weight in Kgs (or "quit" to exit): ').strip()
        
        # Exit conditions
        if user_input == '' or user_input.lower() in ['quit', 'q', 'exit']:
            print("Exiting program...")
            sys.exit(0)
        
        # Convert to integer only after validation
        user_kg = int(user_input)
        
        if user_kg <= 0:
            print("Please enter a positive weight.")
            continue
            
        g_pkg = 1.2  # recommended grams per kilo
        
        result = user_kg * g_pkg
        user_kilos = str(user_kg)
        
        # Create the message
        resp = f"You need {result:.1f} grams of protein for your weight of {user_kilos} kilos."
        
        # Write to file
        with open("update_protein.txt", "w") as protein:
            protein.write(resp + "\n")
        
        # Print the result (simpler way)
        print(resp)
        
    except ValueError:
        print("Invalid input. Please enter a valid number or 'quit' to exit.")
    except Exception as err:  # Catch any other unexpected errors
        print(f"An error occurred: {err}")