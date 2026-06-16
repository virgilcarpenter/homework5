# hw5_q1.py

def chaos(k, x, n):
    # k is the multiplier rate
    # x is the starting number
    # n is how many times to loop
    print("\nPrinting results:")
    
    for i in range(n):
        # The main math formula
        x = k * x * (1 - x)
        print(x)

def main():
    print("This program prints chaotic numbers.")
    
    # Ask the user for the inputs
    user_k = float(input("Enter rate (k): "))
    user_x = float(input("Enter start value between 0 and 1 (x): "))
    user_n = int(input("How many numbers to print (n): "))
    
    # Send the inputs to the chaos function
    chaos(user_k, user_x, user_n)

if __name__ == "__main__":
    main()