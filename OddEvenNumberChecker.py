def number_checker(*args):
    even_numbers = [i for i in args if i % 2 == 0]
    odd_numbers = [i for i in args if i % 2 != 0]
    return even_numbers, odd_numbers
print("Even and Odd number checker",number_checker())
    