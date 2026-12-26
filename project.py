try:
    age=int(input("Enter your age: "))
    print("Your age is: ",age)
except ValueError:
    print("Invalid input. Please enter a valid integer for age.")
except Exception as e:
    print("An unexpected error occurred:", str(e))
if age%2==0:
    print("Your age is even.")
else:
    print("Your age is odd.")