month=int(input("Enter number of days in month:"))
if month==28 or month==29:
    print("February")
elif month==30:
    print("April, June, September, November")
elif month==31:
    print("January, March, May, July, August, October, December")
else:
    print("Invalid number of days")