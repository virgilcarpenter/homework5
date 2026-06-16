# hw5_q3.py

def calcPmt(P0, r, k, N):
    # P0 = loan amount (principal)
    # r = annual interest rate (as a decimal, like 0.05 for 5%)
    # k = number of times compounded per year (12 for monthly)
    # N = number of years
    
    # Break the big formula into smaller pieces to make it easy to code
    rate_per_period = r / k
    total_payments = N * k
    
    # Calculate the top part and bottom part of the fraction separately
    numerator = P0 * rate_per_period
    denominator = 1 - (1 + rate_per_period) ** (-total_payments)
    
    # Divide them to get the monthly payment (d)
    d = numerator / denominator
    return d

def main():
    print("Bank Loan Officer - Monthly Payment Calculator")
    print("----------------------------------------------")
    
    # Gather the inputs from the user
    loan_amount = float(input("Enter the amount to finance (P0): $"))
    annual_rate = float(input("Enter annual interest rate (e.g., 0.05 for 5%): "))
    compounds = int(input("Enter compounds per year (usually 12): "))
    years = int(input("Enter the number of years for the loan (N): "))
    
    # Call the function to calculate the payment
    monthly_payment = calcPmt(loan_amount, annual_rate, compounds, years)
    
    # Print the result rounded to 2 decimal places for dollars and cents
    print("----------------------------------------------")
    print(f"The monthly payment is: ${monthly_payment:.2f}")

if __name__ == "__main__":
    main()