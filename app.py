# Initialize accumulator variable
total_spent = 0

print("--- DecodeLabs Expense Tracker ---")
print("Instructions: Enter amount or type 'exit' to finish.")

# Main program loop
while True:
    # Get user input
    user_input = input("\nEnter expense amount: ")

    if user_input.lower() == 'exit':
        break

    # Process input with error handling
    try:
        # Convert input to integer
        expense = int(user_input)
        
        # Accumulate expense to total
        total_spent += expense
        
        # Display updated total
        print(f"Update: Total Spent is now {total_spent}")
        
    except ValueError:
        # Handle invalid input
        print("Error: Invalid Data! Please enter a number.")

# Display final results
print("\n" + "="*30)
print(f"FINAL TOTAL: {total_spent}")
print("="*30)