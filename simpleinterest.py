#simple_interest.py
# program to calculate simple interest
def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


if __name__ == "__main__":
    import sys
    print("===Simple Interest Calculator===")
    try:
        if len(sys.argv) == 4:
            p = float(sys.argv[1])
            r = float(sys.argv[2])
            t = float(sys.argv[3])
        else:
            p = float(input("Enter Principal Amount: "))
            r = float(input("Enter Rate of Interest (%): "))
            t = float(input("Enter Time (in years): "))
        print("===Program parameters===")
        print(f"Principal amount: {p}")
        print(f"Rate of Interest: {r}")
        print(f"Time: {t}")
        interest = calculate_simple_interest(p, r, t)
        print(f"\nSimple Interest = {interest:.2f}")
    except ValueError:
        print("Invalid input. Please enter numeric values.")
