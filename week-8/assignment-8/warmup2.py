numerator = float(input("Enter a numerator: "))
denominator = float(input("Enter a denominator: "))

try: 
    solution = numerator/denominator
except ZeroDivisionError:
    print("You can't divide by zero - try again! ") 
else: 
    print(f"{numerator} / {denominator} = {solution}")       