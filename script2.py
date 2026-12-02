year1 = int(input("Enter the year for date 1: "))
month1 = int(input("Enter the month for date 1: "))
day1 = int(input("Enter the day for date 1: "))

year2 = int(input("Enter the year for date 2: "))
month2 = int(input("Enter the month for date 2: "))
day2 = int(input("Enter the day for date 2: "))

total_days1 = year1 * 12 * 30 + month1 * 30 + day1
total_days2 = year2 * 12 * 30 + month2 * 30 + day2

difference = abs(total_days1 - total_days2)

print(f"The difference between {month1}/{day1}/{year1} and {month2}/{day2}/{year2} is {difference} days!")