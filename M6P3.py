principal = float(input("Enter the CD principal: "))
years = int(input("Enter the years to maturity: "))

interest_rate = 0.02

if principal > 100000 and years == 5:
    interest_rate = 0.06
elif 50000 <= principal <= 100000:
    if years == 10:
        interest_rate = 0.05
    elif years == 5:
        interest_rate = 0.04

first_year_interest = principal * interest_rate

print(f"{'Principal':<20} $ {principal:>12,.2f}")
print(f"{'Interest rate':<20}   {interest_rate * 100:>12.2f}%")
print(f"{'First-year interest':<20} $ {first_year_interest:>12,.2f}")
