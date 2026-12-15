tickets = int(input("Enter the number of concert tickets: "))

if tickets >= 25:
    ticket_price = 50.00
elif tickets >= 10:
    ticket_price = 60.00
elif tickets >= 5:
    ticket_price = 70.00
else:
    ticket_price = 75.00

total_cost = tickets * ticket_price

print(f"{'Number of tickets':<20}   {tickets:>12,d}")
print(f"{'Price per ticket':<20} $ {ticket_price:>12,.2f}")
print(f"{'Total cost':<20} $ {total_cost:>12,.2f}")
