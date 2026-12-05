def calculate_simple_interest(principal, annual_rate, time_years):
    """Calculate simple interest using SI = (P * R * T) / 100."""
    return (principal * annual_rate * time_years) / 100


def main():
    print("Simple Interest Calculator")

    try:
        principal = float(input("Enter the principal amount: "))
        annual_rate = float(input("Enter the annual interest rate (%): "))
        time_years = float(input("Enter the time in years: "))

        if principal < 0 or annual_rate < 0 or time_years < 0:
            print("Please enter values that are zero or greater.")
            return

        interest = calculate_simple_interest(
            principal, annual_rate, time_years
        )
        total_amount = principal + interest

        print(f"Simple interest: {interest:.2f}")
        print(f"Total amount: {total_amount:.2f}")

    except ValueError:
        print("Invalid input. Please enter numeric values.")


if __name__ == "__main__":
    main()
