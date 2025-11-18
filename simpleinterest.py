# simpleinterest.py
# program to calculate Simple interest
import sys

def calculate_simple_interest(principle,rate,time):
    """Calculated simple interest given principle, rate, and time."""
    return (principle * rate * time) / 100

if __name__=="__main__":
    print("=== Simple Interest Calculator ===")
    try:
        if len(sys.argv) == 4:
            #case 1: Arguments passed (for Jebnkins or CLI)
            p = float(sys.argv[1])
            r = float(sys.argv[2])
            t = float(sys.argv[3])
        else:
            #case 2: No arguments passed(for console use)
            p = float(input("Enter the principal amount: "))
            r = float(input("Enter the rate of interest (%): "))
            t = float(input("Enter the time (in years): "))
        print("---Program parameters---") 
        print("Principal Amount : ",p)
        print("Rate of Interest: ",r)
        print("Time in Years: ",t)
        interest = calculate_simple_interest(p,r,t)
        print(f"\n Simple Interest = {interest:.2f}")
    except ValueError:
        print("Invalid Input! Please enter numeric values.")           
            