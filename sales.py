sales = [4200, 3900, 5100, 4700, 6300, 7800, 6900]

total = sum(sales)
average = total / len(sales)
highest = max(sales)

print("Sales:", sales)
print("Total sales:", total)
print("Average sale:", round(average, 2))
print("Highest sale:", highest)
