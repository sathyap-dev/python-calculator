# Simple CLI Calculator - Day 1 Project
# Built by sathyap-dev 🚀

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def main():
    print("🔥 Welcome to Sathya's Python Calculator 🔥")
    print("Operations: 1.Add  2.Subtract  3.Multiply  4.Divide  5.Exit")
    
    while True:
        choice = input("\nEnter choice 1/2/3/4/5: ")
        
        if choice == '5':
            print("Thanks for using my calculator! BCA '28 💻")
            break
            
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if choice == '1':
                    print(f"Result: {num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
            except ValueError:
                print("Error: Please enter valid numbers only!")
        else:
            print("Invalid choice! Please select 1-5")

if __name__ == "__main__":
    main()