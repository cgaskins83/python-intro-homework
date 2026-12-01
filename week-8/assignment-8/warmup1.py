while True: 
    num = input("Enter a number: ")
    try: 
        number = float(num)
    except ValueError: 
        print("You did not enter a valid number. Try again.")
    else: 
        print(f"You entered: {number}")
        break        
